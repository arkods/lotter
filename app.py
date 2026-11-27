import json
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from lottery_engine import (
    DB_PATH,
    build_initial_db,
    fetch_latest_draws,
    get_sendkey,
    mask_sendkey,
    refit_all_formulas,
    send_serverchan_push,
    set_sendkey,
)

BASE_DIR = Path(__file__).resolve().parent


class LotterHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(BASE_DIR), **kwargs)

    def _send_json(self, obj, status=200):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _read_json(self):
        length = int(self.headers.get("Content-Length", "0") or 0)
        if not length:
            return {}
        return json.loads(self.rfile.read(length).decode("utf-8"))

    def _normalize_path(self):
        path = urlparse(self.path).path
        if path.startswith("/lotter/"):
            path = path[len("/lotter"):]
        elif path == "/lotter":
            path = "/"
        return path

    def do_GET(self):
        path = self._normalize_path()
        if path == "/api/data":
            data = build_initial_db() if not DB_PATH.exists() else json.loads(DB_PATH.read_text(encoding="utf-8"))
            sk = get_sendkey()
            data["serverchan_configured"] = bool(sk)
            data["serverchan_masked"] = mask_sendkey(sk)
            return self._send_json(data)
        if path == "/api/health":
            return self._send_json({"ok": True})
        self.path = path
        return super().do_GET()

    def do_POST(self):
        path = self._normalize_path()
        if path == "/api/refresh":
            return self._send_json(fetch_latest_draws(auto_push=True))
        if path == "/api/refit":
            return self._send_json(refit_all_formulas())
        if path == "/api/push":
            return self._send_json(send_serverchan_push())
        if path == "/api/config":
            body = self._read_json()
            sendkey = str(body.get("sendkey", "")).strip()
            set_sendkey(sendkey)
            return self._send_json({
                "ok": True,
                "serverchan_configured": bool(sendkey),
                "serverchan_masked": mask_sendkey(sendkey),
            })
        return self._send_json({"error": "Not found"}, status=404)


def main():
    if not DB_PATH.exists():
        build_initial_db()
    port = int(os.environ.get("PORT", "8090"))
    server = ThreadingHTTPServer(("127.0.0.1", port), LotterHandler)
    print(f"Lottery Dashboard running on http://127.0.0.1:{port}/lotter/")
    server.serve_forever()


if __name__ == "__main__":
    main()
