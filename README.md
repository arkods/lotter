# 智算彩研 · 五大彩种每日出号与验证看板 (`rokkiy.cn/lotter`)

> **English summary:** `lotter` is a small open-source lottery data analysis tool, built and maintained by a single developer and running in production for personal research. It collects public draw results for five Chinese lottery games, computes statistical indicators from the most recent 30 draws, back-tests its own picks against actual results on a rolling basis, and serves a lightweight web dashboard. A scheduled job refreshes the data twice every evening (22:05 / 22:25 CST), verifies the previous picks, and pushes a compact report. It is a statistics and data-pipeline exercise — past draws do not predict future ones, and nothing here is betting advice.

基于近 30 期历史开奖数据拟合与滚动验证的多彩种每日出号与开奖验证仪表盘：
- **核心主推**：福彩3D（五码 + 双胆/绝杀/跨度/和值尾/沾边赖）、体彩排列3（五码 + 五大小玩法）
- **附带研究**：体彩大乐透（`5+3` 复式）、福彩双色球（`7+2` 复式）、福彩快乐8（10码）
- **自动化能力**：每日 `22:05` / `22:25` 自动抓取官方开奖、验证上期命中、计算下期号码，并通过方糖微信推送紧凑战报（含自然日去重锁）。
- **衰退预警与滚动重算**：监控近 10 期达标命中率，支持一键按最新 30 期滚动重算 3D/排列3 公式。

## 快速启动
```bash
python3 lottery_engine.py   # 初始化 data/lotteries.json
python3 app.py              # 启动 Web 服务（默认 127.0.0.1:8090）
```

## 线上配置说明
- 方糖 SendKey 请配置在 `data/config.json`（已加入 `.gitignore`，不会提交到仓库）：
  ```json
  {
    "serverchan_keys": ["SCT..."]
  }
  ```
- 每日自动同步与推送（`crontab`）：
  ```cron
  5,25 22 * * * curl -s -X POST http://127.0.0.1:8090/lotter/api/refresh > /dev/null 2>&1
  ```
  
