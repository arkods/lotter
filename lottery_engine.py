import json
import os
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = DATA_DIR / "lotteries.json"
CONFIG_PATH = DATA_DIR / "config.json"
FORMULAS_PATH = DATA_DIR / "formulas.json"
PUSH_STATE_PATH = DATA_DIR / "push_state.json"

INITIAL_RAW = {
    "fc3d": [
        {"issue": "2026285", "date": "2026-10-26", "nums": [9, 3, 2], "extra": []},
        {"issue": "2026286", "date": "2026-10-27", "nums": [1, 9, 2], "extra": []},
        {"issue": "2026287", "date": "2026-10-28", "nums": [1, 2, 1], "extra": []},
        {"issue": "2026288", "date": "2026-10-29", "nums": [6, 1, 2], "extra": []},
        {"issue": "2026289", "date": "2026-10-30", "nums": [8, 4, 3], "extra": []},
        {"issue": "2026290", "date": "2026-10-31", "nums": [7, 3, 5], "extra": []},
        {"issue": "2026291", "date": "2026-11-01", "nums": [0, 8, 6], "extra": []},
        {"issue": "2026292", "date": "2026-11-02", "nums": [9, 9, 3], "extra": []},
        {"issue": "2026293", "date": "2026-11-03", "nums": [1, 8, 5], "extra": []},
        {"issue": "2026294", "date": "2026-11-04", "nums": [2, 6, 1], "extra": []},
        {"issue": "2026295", "date": "2026-11-05", "nums": [7, 4, 1], "extra": []},
        {"issue": "2026296", "date": "2026-11-06", "nums": [9, 0, 7], "extra": []},
        {"issue": "2026297", "date": "2026-11-07", "nums": [1, 2, 3], "extra": []},
        {"issue": "2026298", "date": "2026-11-08", "nums": [0, 8, 5], "extra": []},
        {"issue": "2026299", "date": "2026-11-09", "nums": [3, 8, 2], "extra": []},
        {"issue": "2026300", "date": "2026-11-10", "nums": [1, 9, 0], "extra": []},
        {"issue": "2026301", "date": "2026-11-11", "nums": [8, 4, 9], "extra": []},
        {"issue": "2026302", "date": "2026-11-12", "nums": [4, 2, 8], "extra": []},
        {"issue": "2026303", "date": "2026-11-13", "nums": [0, 6, 9], "extra": []},
        {"issue": "2026304", "date": "2026-11-14", "nums": [8, 2, 3], "extra": []},
        {"issue": "2026305", "date": "2026-11-15", "nums": [2, 0, 0], "extra": []},
        {"issue": "2026306", "date": "2026-11-16", "nums": [4, 3, 2], "extra": []},
        {"issue": "2026307", "date": "2026-11-17", "nums": [6, 0, 1], "extra": []},
        {"issue": "2026308", "date": "2026-11-18", "nums": [0, 4, 1], "extra": []},
        {"issue": "2026309", "date": "2026-11-19", "nums": [1, 5, 6], "extra": []},
        {"issue": "2026310", "date": "2026-11-20", "nums": [3, 1, 8], "extra": []},
        {"issue": "2026311", "date": "2026-11-21", "nums": [8, 1, 5], "extra": []},
        {"issue": "2026312", "date": "2026-11-22", "nums": [4, 0, 8], "extra": []},
        {"issue": "2026313", "date": "2026-11-23", "nums": [3, 4, 6], "extra": []},
        {"issue": "2026314", "date": "2026-11-24", "nums": [5, 8, 4], "extra": []},
    ],
    "pl3": [
        {"issue": "2026285", "date": "2026-10-26", "nums": [6, 1, 3], "extra": []},
        {"issue": "2026286", "date": "2026-10-27", "nums": [2, 1, 8], "extra": []},
        {"issue": "2026287", "date": "2026-10-28", "nums": [1, 5, 4], "extra": []},
        {"issue": "2026288", "date": "2026-10-29", "nums": [4, 1, 5], "extra": []},
        {"issue": "2026289", "date": "2026-10-30", "nums": [2, 9, 9], "extra": []},
        {"issue": "2026290", "date": "2026-10-31", "nums": [0, 3, 9], "extra": []},
        {"issue": "2026291", "date": "2026-11-01", "nums": [2, 7, 6], "extra": []},
        {"issue": "2026292", "date": "2026-11-02", "nums": [7, 6, 3], "extra": []},
        {"issue": "2026293", "date": "2026-11-03", "nums": [1, 5, 6], "extra": []},
        {"issue": "2026294", "date": "2026-11-04", "nums": [5, 6, 9], "extra": []},
        {"issue": "2026295", "date": "2026-11-05", "nums": [9, 7, 1], "extra": []},
        {"issue": "2026296", "date": "2026-11-06", "nums": [3, 2, 0], "extra": []},
        {"issue": "2026297", "date": "2026-11-07", "nums": [7, 7, 7], "extra": []},
        {"issue": "2026298", "date": "2026-11-08", "nums": [5, 9, 7], "extra": []},
        {"issue": "2026299", "date": "2026-11-09", "nums": [1, 7, 0], "extra": []},
        {"issue": "2026300", "date": "2026-11-10", "nums": [3, 9, 8], "extra": []},
        {"issue": "2026301", "date": "2026-11-11", "nums": [5, 4, 4], "extra": []},
        {"issue": "2026302", "date": "2026-11-12", "nums": [9, 8, 2], "extra": []},
        {"issue": "2026303", "date": "2026-11-13", "nums": [2, 8, 6], "extra": []},
        {"issue": "2026304", "date": "2026-11-14", "nums": [2, 9, 0], "extra": []},
        {"issue": "2026305", "date": "2026-11-15", "nums": [2, 6, 0], "extra": []},
        {"issue": "2026306", "date": "2026-11-16", "nums": [0, 3, 2], "extra": []},
        {"issue": "2026307", "date": "2026-11-17", "nums": [0, 6, 7], "extra": []},
        {"issue": "2026308", "date": "2026-11-18", "nums": [3, 6, 2], "extra": []},
        {"issue": "2026309", "date": "2026-11-19", "nums": [0, 3, 3], "extra": []},
        {"issue": "2026310", "date": "2026-11-20", "nums": [1, 6, 2], "extra": []},
        {"issue": "2026311", "date": "2026-11-21", "nums": [8, 4, 0], "extra": []},
        {"issue": "2026312", "date": "2026-11-22", "nums": [7, 7, 1], "extra": []},
        {"issue": "2026313", "date": "2026-11-23", "nums": [0, 3, 6], "extra": []},
        {"issue": "2026314", "date": "2026-11-24", "nums": [8, 4, 3], "extra": []},
    ],
    "dlt": [
        {"issue": "26105", "date": "2026-09-14", "nums": [10, 14, 30, 33, 34], "extra": [9, 12]},
        {"issue": "26106", "date": "2026-09-16", "nums": [14, 17, 21, 25, 28], "extra": [4, 6]},
        {"issue": "26107", "date": "2026-09-19", "nums": [2, 5, 7, 14, 22], "extra": [4, 10]},
        {"issue": "26108", "date": "2026-09-21", "nums": [1, 5, 7, 21, 35], "extra": [1, 4]},
        {"issue": "26109", "date": "2026-09-23", "nums": [12, 14, 16, 27, 34], "extra": [4, 8]},
        {"issue": "26110", "date": "2026-09-26", "nums": [3, 24, 25, 26, 35], "extra": [7, 9]},
        {"issue": "26111", "date": "2026-09-28", "nums": [10, 11, 17, 26, 29], "extra": [1, 3]},
        {"issue": "26112", "date": "2026-09-30", "nums": [1, 3, 5, 10, 22], "extra": [3, 9]},
        {"issue": "26113", "date": "2026-10-05", "nums": [2, 4, 6, 10, 11], "extra": [1, 10]},
        {"issue": "26114", "date": "2026-10-07", "nums": [8, 12, 15, 29, 30], "extra": [9, 12]},
        {"issue": "26115", "date": "2026-10-10", "nums": [12, 20, 32, 33, 35], "extra": [6, 7]},
        {"issue": "26116", "date": "2026-10-12", "nums": [9, 18, 22, 25, 35], "extra": [1, 10]},
        {"issue": "26117", "date": "2026-10-14", "nums": [4, 13, 19, 29, 31], "extra": [2, 12]},
        {"issue": "26118", "date": "2026-10-17", "nums": [2, 9, 21, 26, 32], "extra": [6, 12]},
        {"issue": "26119", "date": "2026-10-19", "nums": [3, 6, 20, 24, 32], "extra": [4, 7]},
        {"issue": "26120", "date": "2026-10-21", "nums": [1, 6, 10, 15, 32], "extra": [3, 4]},
        {"issue": "26121", "date": "2026-10-24", "nums": [6, 8, 19, 24, 25], "extra": [1, 8]},
        {"issue": "26122", "date": "2026-10-26", "nums": [2, 14, 21, 22, 24], "extra": [2, 12]},
        {"issue": "26123", "date": "2026-10-28", "nums": [13, 18, 19, 20, 28], "extra": [9, 11]},
        {"issue": "26124", "date": "2026-10-31", "nums": [12, 14, 18, 22, 27], "extra": [1, 9]},
        {"issue": "26125", "date": "2026-11-02", "nums": [12, 13, 23, 25, 29], "extra": [7, 10]},
        {"issue": "26126", "date": "2026-11-04", "nums": [5, 11, 17, 25, 34], "extra": [4, 6]},
        {"issue": "26127", "date": "2026-11-07", "nums": [5, 6, 17, 18, 27], "extra": [3, 12]},
        {"issue": "26128", "date": "2026-11-09", "nums": [3, 13, 20, 25, 34], "extra": [9, 12]},
        {"issue": "26129", "date": "2026-11-11", "nums": [2, 12, 14, 17, 33], "extra": [7, 8]},
        {"issue": "26130", "date": "2026-11-14", "nums": [1, 7, 11, 27, 29], "extra": [2, 6]},
        {"issue": "26131", "date": "2026-11-16", "nums": [2, 11, 18, 19, 29], "extra": [4, 7]},
        {"issue": "26132", "date": "2026-11-18", "nums": [2, 9, 16, 26, 35], "extra": [6, 11]},
        {"issue": "26133", "date": "2026-11-21", "nums": [10, 11, 25, 30, 32], "extra": [9, 10]},
        {"issue": "26134", "date": "2026-11-23", "nums": [4, 15, 17, 24, 31], "extra": [6, 9]},
    ],
    "ssq": [
        {"issue": "2026106", "date": "2026-09-13", "nums": [6, 11, 13, 14, 22, 30], "extra": [14]},
        {"issue": "2026107", "date": "2026-09-15", "nums": [1, 5, 9, 17, 24, 33], "extra": [4]},
        {"issue": "2026108", "date": "2026-09-17", "nums": [6, 11, 13, 14, 20, 28], "extra": [16]},
        {"issue": "2026109", "date": "2026-09-20", "nums": [9, 12, 15, 26, 30, 33], "extra": [6]},
        {"issue": "2026110", "date": "2026-09-22", "nums": [2, 5, 16, 19, 26, 32], "extra": [14]},
        {"issue": "2026111", "date": "2026-09-24", "nums": [6, 7, 14, 22, 31, 32], "extra": [5]},
        {"issue": "2026112", "date": "2026-09-27", "nums": [1, 4, 11, 12, 17, 29], "extra": [11]},
        {"issue": "2026113", "date": "2026-09-29", "nums": [3, 4, 20, 24, 29, 30], "extra": [11]},
        {"issue": "2026114", "date": "2026-10-06", "nums": [7, 18, 23, 24, 29, 31], "extra": [10]},
        {"issue": "2026115", "date": "2026-10-08", "nums": [4, 13, 14, 18, 22, 24], "extra": [3]},
        {"issue": "2026116", "date": "2026-10-11", "nums": [10, 19, 24, 27, 28, 33], "extra": [12]},
        {"issue": "2026117", "date": "2026-10-13", "nums": [4, 11, 14, 22, 26, 27], "extra": [4]},
        {"issue": "2026118", "date": "2026-10-15", "nums": [5, 21, 22, 23, 28, 31], "extra": [14]},
        {"issue": "2026119", "date": "2026-10-18", "nums": [12, 22, 23, 25, 27, 30], "extra": [4]},
        {"issue": "2026120", "date": "2026-10-20", "nums": [13, 14, 16, 18, 20, 31], "extra": [3]},
        {"issue": "2026121", "date": "2026-10-22", "nums": [2, 7, 20, 24, 26, 30], "extra": [2]},
        {"issue": "2026122", "date": "2026-10-25", "nums": [1, 2, 4, 17, 19, 30], "extra": [9]},
        {"issue": "2026123", "date": "2026-10-27", "nums": [4, 5, 20, 21, 26, 30], "extra": [12]},
        {"issue": "2026124", "date": "2026-10-29", "nums": [3, 11, 17, 22, 23, 29], "extra": [9]},
        {"issue": "2026125", "date": "2026-11-01", "nums": [4, 6, 10, 15, 26, 27], "extra": [11]},
        {"issue": "2026126", "date": "2026-11-03", "nums": [9, 10, 13, 22, 29, 32], "extra": [12]},
        {"issue": "2026127", "date": "2026-11-05", "nums": [13, 14, 19, 25, 29, 32], "extra": [12]},
        {"issue": "2026128", "date": "2026-11-08", "nums": [5, 6, 10, 25, 27, 30], "extra": [11]},
        {"issue": "2026129", "date": "2026-11-10", "nums": [3, 9, 16, 20, 25, 30], "extra": [5]},
        {"issue": "2026130", "date": "2026-11-12", "nums": [1, 2, 6, 16, 20, 28], "extra": [2]},
        {"issue": "2026131", "date": "2026-11-15", "nums": [1, 10, 19, 26, 31, 33], "extra": [15]},
        {"issue": "2026132", "date": "2026-11-17", "nums": [5, 9, 13, 17, 18, 21], "extra": [11]},
        {"issue": "2026133", "date": "2026-11-19", "nums": [7, 10, 11, 14, 21, 26], "extra": [13]},
        {"issue": "2026134", "date": "2026-11-22", "nums": [4, 5, 10, 17, 21, 32], "extra": [8]},
        {"issue": "2026135", "date": "2026-11-24", "nums": [2, 10, 16, 22, 26, 30], "extra": [8]},
    ],
    "kl8": [
        {"issue": "2026285", "date": "2026-10-26", "nums": [3,9,10,12,14,18,25,27,29,31,37,41,44,47,54,56,61,63,74,78], "extra": []},
        {"issue": "2026286", "date": "2026-10-27", "nums": [2,4,6,8,10,13,15,16,23,26,29,35,44,48,53,54,59,64,70,74], "extra": []},
        {"issue": "2026287", "date": "2026-10-28", "nums": [1,2,6,8,10,12,15,21,24,35,38,42,46,48,57,60,65,66,71,78], "extra": []},
        {"issue": "2026288", "date": "2026-10-29", "nums": [2,4,7,8,11,12,15,16,18,20,22,28,33,38,46,51,57,65,72,74], "extra": []},
        {"issue": "2026289", "date": "2026-10-30", "nums": [2,4,5,6,7,11,16,17,18,33,34,36,47,56,58,62,68,73,76,78], "extra": []},
        {"issue": "2026290", "date": "2026-10-31", "nums": [3,4,12,19,24,25,27,28,31,32,33,40,43,49,51,52,63,69,71,72], "extra": []},
        {"issue": "2026291", "date": "2026-11-01", "nums": [6,7,9,11,13,23,24,25,31,34,36,37,43,45,53,65,67,70,75,79], "extra": []},
        {"issue": "2026292", "date": "2026-11-02", "nums": [3,8,17,19,22,25,30,32,34,38,40,45,49,50,51,52,59,66,76,77], "extra": []},
        {"issue": "2026293", "date": "2026-11-03", "nums": [2,11,25,26,27,34,42,46,49,50,52,53,58,61,62,67,71,74,77,79], "extra": []},
        {"issue": "2026294", "date": "2026-11-04", "nums": [3,7,10,16,21,25,29,33,35,43,45,52,58,60,64,68,69,72,76,80], "extra": []},
        {"issue": "2026295", "date": "2026-11-05", "nums": [5,6,7,11,12,16,18,21,24,32,33,36,38,44,47,56,57,61,75,77], "extra": []},
        {"issue": "2026296", "date": "2026-11-06", "nums": [1,2,4,7,13,15,19,30,34,42,44,45,48,50,54,63,67,71,73,74], "extra": []},
        {"issue": "2026297", "date": "2026-11-07", "nums": [2,5,11,13,17,23,25,36,41,42,43,45,48,49,50,58,66,72,76,79], "extra": []},
        {"issue": "2026298", "date": "2026-11-08", "nums": [2,5,8,12,16,20,25,27,28,29,31,35,36,42,43,49,57,58,72,75], "extra": []},
        {"issue": "2026299", "date": "2026-11-09", "nums": [1,7,10,13,23,25,26,28,45,46,47,49,61,63,64,72,73,77,78,79], "extra": []},
        {"issue": "2026300", "date": "2026-11-10", "nums": [8,12,17,23,28,30,31,33,35,39,43,45,47,51,52,58,63,66,69,75], "extra": []},
        {"issue": "2026301", "date": "2026-11-11", "nums": [8,13,14,17,22,23,33,34,35,36,47,49,51,54,60,63,68,69,75,79], "extra": []},
        {"issue": "2026302", "date": "2026-11-12", "nums": [3,11,16,26,27,29,35,37,44,47,48,52,53,56,58,61,67,69,70,75], "extra": []},
        {"issue": "2026303", "date": "2026-11-13", "nums": [1,2,5,14,18,28,38,48,50,53,58,59,61,67,68,69,73,75,79,80], "extra": []},
        {"issue": "2026304", "date": "2026-11-14", "nums": [4,14,16,23,29,35,38,40,42,45,48,53,58,61,63,68,70,72,74,78], "extra": []},
        {"issue": "2026305", "date": "2026-11-15", "nums": [1,7,8,9,15,18,26,30,43,45,48,52,58,59,62,65,76,77,78,80], "extra": []},
        {"issue": "2026306", "date": "2026-11-16", "nums": [10,17,18,24,25,28,31,34,37,39,48,49,52,54,57,62,63,69,71,78], "extra": []},
        {"issue": "2026307", "date": "2026-11-17", "nums": [4,5,11,14,18,19,24,25,27,28,41,44,46,53,57,63,66,73,77,78], "extra": []},
        {"issue": "2026308", "date": "2026-11-18", "nums": [3,8,9,12,15,18,25,31,35,36,48,51,56,57,58,59,70,71,77,80], "extra": []},
        {"issue": "2026309", "date": "2026-11-19", "nums": [2,5,9,12,13,17,20,21,23,26,35,39,44,47,49,50,53,57,64,74], "extra": []},
        {"issue": "2026310", "date": "2026-11-20", "nums": [6,9,16,17,18,19,21,25,28,31,35,37,41,49,52,54,62,64,75,77], "extra": []},
        {"issue": "2026311", "date": "2026-11-21", "nums": [1,5,9,10,14,16,17,25,29,33,35,40,54,57,58,59,62,64,66,67], "extra": []},
        {"issue": "2026312", "date": "2026-11-22", "nums": [6,7,9,11,15,17,19,28,30,31,33,36,42,43,44,51,59,62,63,79], "extra": []},
        {"issue": "2026313", "date": "2026-11-23", "nums": [3,19,20,22,25,27,28,35,36,40,50,52,53,56,57,64,67,69,75,77], "extra": []},
        {"issue": "2026314", "date": "2026-11-24", "nums": [9,12,14,15,16,17,25,30,37,49,55,56,61,63,65,69,71,72,74,79], "extra": []},
    ],
}


def dedup_range(vals, low, high):
    span = high - low + 1
    res = []
    for v in vals:
        v = ((int(v) - low) % span) + low
        while v in res:
            v = ((v - low + 1) % span) + low
        res.append(v)
    return sorted(res)


def predict_fc3d(draw):
    a, b, c = draw["nums"]
    return {"main": dedup_range([(a + c) % 10, abs(a - c), (a + 2) % 10, (2 * a + b) % 10, (a + 2 * b) % 10], 0, 9), "extra": []}


def predict_pl3(draw):
    a, b, c = draw["nums"]
    return {"main": dedup_range([b, (b + c) % 10, abs(a - b), abs(b - c), (b + 4) % 10], 0, 9), "extra": []}


def predict_dlt(draw):
    f, b = draw["nums"], draw["extra"]
    front = dedup_range([f[0] + b[1], f[2] + f[3] - f[0], f[0] + f[1] + f[2], f[2] + 7, f[3] - 3], 1, 35)
    back = dedup_range([abs(b[1] - b[0]) + 1, b[1] + 4, (f[4] % 12) + 1], 1, 12)
    return {"main": front, "extra": back}


def predict_ssq(draw):
    r, b = draw["nums"], draw["extra"]
    red = dedup_range([r[1] + r[4], r[5] - r[0], r[4] - r[1], r[2] + b[0], r[5] - b[0], r[0] + r[1] + r[2], r[3] + r[4] - r[5]], 1, 33)
    blue = dedup_range([b[0] + 7, r[0] + b[0]], 1, 16)
    return {"main": red, "extra": blue}


def predict_kl8(draw):
    k = draw["nums"]
    picks = dedup_range(
        [
            k[0] + k[19],
            k[9] + k[10],
            k[17] - k[2],
            k[1] + k[7] + k[13],
            k[3] + 13,
            k[11] - 7,
            2 * k[6],
            (sum(k) % 80) + 1,
            k[0] + k[9],
            k[14] - k[4],
        ],
        1,
        80,
    )
    return {"main": picks, "extra": []}


LOTTERY_CONFIG = {
    "fc3d": {"name": "福彩3D", "bet_desc": "五码组选", "cost_yuan": 10, "baseline": 0.50, "formula_text": "[(A+C)%10, |A-C|, (A+2)%10, (2A+B)%10, (A+2B)%10]", "predict_fn": predict_fc3d, "pad": 1},
    "pl3": {"name": "体彩排列3", "bet_desc": "五码组选", "cost_yuan": 10, "baseline": 0.50, "formula_text": "[B, (B+C)%10, |A-B|, |B-C|, (B+4)%10]", "predict_fn": predict_pl3, "pad": 1},
    "dlt": {"name": "体彩大乐透", "bet_desc": "5+3 复式（3注 · 6元）", "cost_yuan": 6, "baseline": 0.351, "formula_text": "前区: [F1+B2, F3+F4-F1, F1+F2+F3, F3+7, F4-3] (mod 35) | 后区: [|B2-B1|+1, B2+4, F5%12+1] (mod 12)", "predict_fn": predict_dlt, "pad": 2},
    "ssq": {"name": "福彩双色球", "bet_desc": "7+2 复式（14注 · 28元）", "cost_yuan": 28, "baseline": 0.48, "formula_text": "红球: [R2+R5, R6-R1, R5-R2, R3+B, R6-B, R1+R2+R3, R4+R5-R6] (mod 33) | 蓝球: [B+7, R1+B] (mod 16)", "predict_fn": predict_ssq, "pad": 2},
    "kl8": {"name": "福彩快乐8", "bet_desc": "选十单式（2元） / 选九10码复式", "cost_yuan": 2, "baseline": 0.40, "formula_text": "[K1+K20, K10+K11, K18-K3, K2+K8+K14, K4+13, K12-7, 2*K7, sum%80+1, K1+K10, K15-K5] (mod 80)", "predict_fn": predict_kl8, "pad": 2},
}

DIGIT3_TERM_CANDS = {
    "A": lambda a, b, c: a,
    "B": lambda a, b, c: b,
    "C": lambda a, b, c: c,
    "A+B": lambda a, b, c: (a + b) % 10,
    "A+C": lambda a, b, c: (a + c) % 10,
    "B+C": lambda a, b, c: (b + c) % 10,
    "A+B+C": lambda a, b, c: (a + b + c) % 10,
    "|A-B|": lambda a, b, c: abs(a - b),
    "|A-C|": lambda a, b, c: abs(a - c),
    "|B-C|": lambda a, b, c: abs(b - c),
    "A+2": lambda a, b, c: (a + 2) % 10,
    "B+4": lambda a, b, c: (b + 4) % 10,
    "C+7": lambda a, b, c: (c + 7) % 10,
    "2A+B": lambda a, b, c: (2 * a + b) % 10,
    "A+2B": lambda a, b, c: (a + 2 * b) % 10,
    "B+2C": lambda a, b, c: (b + 2 * c) % 10,
}

DLT_FRONT_CANDS = {
    "F1+F5": lambda f, b: f[0] + f[4], "F2+F4": lambda f, b: f[1] + f[3],
    "F3+B1": lambda f, b: f[2] + b[0], "F5-F1": lambda f, b: f[4] - f[0],
    "F4-F2": lambda f, b: f[3] - f[1], "F1+B2": lambda f, b: f[0] + b[1],
    "F2+B1": lambda f, b: f[1] + b[0], "F3+F4-F1": lambda f, b: f[2] + f[3] - f[0],
    "F1+F2+F3": lambda f, b: f[0] + f[1] + f[2], "F3+7": lambda f, b: f[2] + 7,
    "F4-3": lambda f, b: f[3] - 3, "F5-B1": lambda f, b: f[4] - b[0],
    "B1+B2+5": lambda f, b: b[0] + b[1] + 5, "2F2-F1": lambda f, b: 2 * f[1] - f[0],
}
DLT_BACK_CANDS = {
    "B1+B2": lambda f, b: b[0] + b[1], "|B2-B1|+1": lambda f, b: abs(b[1] - b[0]) + 1,
    "B1+3": lambda f, b: b[0] + 3, "B2+4": lambda f, b: b[1] + 4,
    "F1%12+1": lambda f, b: f[0] % 12 + 1, "F5%12+1": lambda f, b: f[4] % 12 + 1,
    "(F1+F5)%12+1": lambda f, b: (f[0] + f[4]) % 12 + 1, "B1+B2+2": lambda f, b: b[0] + b[1] + 2,
}
SSQ_RED_CANDS = {
    "R1+R6": lambda r, b: r[0] + r[5], "R2+R5": lambda r, b: r[1] + r[4],
    "R3+R4": lambda r, b: r[2] + r[3], "R6-R1": lambda r, b: r[5] - r[0],
    "R5-R2": lambda r, b: r[4] - r[1], "R1+B": lambda r, b: r[0] + b[0],
    "R3+B": lambda r, b: r[2] + b[0], "R6-B": lambda r, b: r[5] - b[0],
    "R2+7": lambda r, b: r[1] + 7, "R4-4": lambda r, b: r[3] - 4,
    "R1+R2+R3": lambda r, b: r[0] + r[1] + r[2], "R4+R5-R6": lambda r, b: r[3] + r[4] - r[5],
    "2B+1": lambda r, b: b[0] * 2 + 1,
}
SSQ_BLUE_CANDS = {
    "B+3": lambda r, b: b[0] + 3, "B+7": lambda r, b: b[0] + 7,
    "R1+B": lambda r, b: r[0] + b[0], "R6-R1": lambda r, b: r[5] - r[0],
    "R2+R3": lambda r, b: r[1] + r[2], "17-B": lambda r, b: 17 - b[0],
    "R4%16+1": lambda r, b: r[3] % 16 + 1, "(R1+R6)%16+1": lambda r, b: (r[0] + r[5]) % 16 + 1,
    "2B": lambda r, b: b[0] * 2,
}
KL8_CANDS = {
    "K1+K20": lambda k: k[0] + k[19], "K5+K15": lambda k: k[4] + k[14],
    "K10+K11": lambda k: k[9] + k[10], "K20-K1": lambda k: k[19] - k[0],
    "K18-K3": lambda k: k[17] - k[2], "K2+K8+K14": lambda k: k[1] + k[7] + k[13],
    "K4+13": lambda k: k[3] + 13, "K12-7": lambda k: k[11] - 7,
    "2*K7": lambda k: k[6] * 2, "sum%80+1": lambda k: sum(k) % 80 + 1,
    "K1+K10": lambda k: k[0] + k[9], "K15-K5": lambda k: k[14] - k[4],
}


def load_custom_formulas():
    if FORMULAS_PATH.exists():
        try:
            return json.loads(FORMULAS_PATH.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def get_predict_fn_and_text(key):
    custom = load_custom_formulas()
    if key in ("fc3d", "pl3") and key in custom and "terms" in custom[key]:
        terms = custom[key]["terms"]
        fn = lambda d, t=terms: {"main": dedup_range([DIGIT3_TERM_CANDS[k](*d["nums"]) for k in t], 0, 9), "extra": []}
        return fn, "[" + ", ".join(terms) + "] (mod 10 · 独立重算)"
    if key == "dlt" and key in custom and "front" in custom[key]:
        ft, bt = custom[key]["front"], custom[key]["back"]
        fn = lambda d, f=ft, b=bt: {
            "main": dedup_range([DLT_FRONT_CANDS[k](d["nums"], d["extra"]) for k in f], 1, 35),
            "extra": dedup_range([DLT_BACK_CANDS[k](d["nums"], d["extra"]) for k in b], 1, 12),
        }
        return fn, f"前区: [{', '.join(ft)}] (mod 35) | 后区: [{', '.join(bt)}] (mod 12) · 独立重算"
    if key == "ssq" and key in custom and "red" in custom[key]:
        rt, bt = custom[key]["red"], custom[key]["blue"]
        fn = lambda d, r=rt, b=bt: {
            "main": dedup_range([SSQ_RED_CANDS[k](d["nums"], d["extra"]) for k in r], 1, 33),
            "extra": dedup_range([SSQ_BLUE_CANDS[k](d["nums"], d["extra"]) for k in b], 1, 16),
        }
        return fn, f"红球: [{', '.join(rt)}] (mod 33) | 蓝球: [{', '.join(bt)}] (mod 16) · 独立重算"
    if key == "kl8" and key in custom and "terms" in custom[key]:
        terms = custom[key]["terms"]
        fn = lambda d, t=terms: {"main": dedup_range([KL8_CANDS[k](d["nums"]) for k in t], 1, 80), "extra": []}
        return fn, "[" + ", ".join(terms) + "] (mod 80 · 独立重算)"
    return LOTTERY_CONFIG[key]["predict_fn"], LOTTERY_CONFIG[key]["formula_text"]


def evaluate_hit(lottery_key, pred, actual):
    if lottery_key in ("fc3d", "pl3"):
        nums = actual["nums"]
        uniq_actual = set(nums)
        uniq_hits = sorted(uniq_actual & set(pred["main"]))
        uniq_cnt = len(uniq_hits)
        all_in = all(d in pred["main"] for d in nums)
        ratio = uniq_cnt / len(uniq_actual)
        passed = ratio >= 0.60
        if len(uniq_actual) == 3:
            label = f"中 {uniq_cnt} 码" if uniq_cnt else "未中"
            is_full = uniq_cnt == 3
        elif len(uniq_actual) == 2:
            label = "组3全落(中2胆)" if all_in else (f"组3中 {uniq_cnt} 胆" if uniq_cnt else "组3未中")
            is_full = False
        else:
            label = "豹子全落(中1胆)" if all_in else "豹子未中"
            is_full = False
        return {
            "main_hits": uniq_hits,
            "main_hit_count": uniq_cnt,
            "extra_hits": [],
            "extra_hit_count": 0,
            "hit_ratio": round(ratio * 100, 1),
            "label": label,
            "is_good": passed,
            "is_full": is_full,
        }
    elif lottery_key == "dlt":
        m_hits = [d for d in actual["nums"] if d in pred["main"]]
        e_hits = [d for d in actual["extra"] if d in pred["extra"]]
        tot = len(m_hits) + len(e_hits)
        ratio = tot / 7.0
        passed = ratio >= 0.60
        return {"main_hits": m_hits, "main_hit_count": len(m_hits), "extra_hits": e_hits, "extra_hit_count": len(e_hits), "hit_ratio": round(ratio * 100, 1), "label": f"前{len(m_hits)}+后{len(e_hits)}", "is_good": passed, "is_full": passed}
    elif lottery_key == "ssq":
        m_hits = [d for d in actual["nums"] if d in pred["main"]]
        e_hits = [d for d in actual["extra"] if d in pred["extra"]]
        tot = len(m_hits) + len(e_hits)
        ratio = tot / 7.0
        passed = ratio >= 0.60
        return {"main_hits": m_hits, "main_hit_count": len(m_hits), "extra_hits": e_hits, "extra_hit_count": len(e_hits), "hit_ratio": round(ratio * 100, 1), "label": f"红{len(m_hits)}+蓝{len(e_hits)}", "is_good": passed, "is_full": passed}
    elif lottery_key == "kl8":
        m_hits = [d for d in pred["main"] if d in actual["nums"]]
        ratio = len(m_hits) / max(1, len(pred["main"]))
        passed = ratio >= 0.60
        return {"main_hits": m_hits, "main_hit_count": len(m_hits), "extra_hits": [], "extra_hit_count": 0, "hit_ratio": round(ratio * 100, 1), "label": f"10中{len(m_hits)}" if m_hits else "10中0", "is_good": passed, "is_full": passed}


def predict_digit3_extras(key, draw):
    a, b, c = draw["nums"]
    span = max(a, b, c) - min(a, b, c)
    s = a + b + c
    if key == "fc3d":
        return {
            "dan2": dedup_range([a, (b + c) % 10], 0, 9),
            "kill1": (2 * a + b) % 10,
            "span2": dedup_range([(span + 1) % 10, 6], 0, 9),
            "sum_tail3": dedup_range([s % 10, (s + 1) % 10, (a + b) % 10], 0, 9),
            "zbl2": dedup_range([(a - 1) % 10, (c - 1) % 10], 0, 9),
        }
    return {
        "dan2": dedup_range([c, (2 * a + b) % 10], 0, 9),
        "kill1": (a + c) % 10,
        "span2": dedup_range([((a + b) % 8) + 1, 4], 0, 9),
        "sum_tail3": dedup_range([s % 10, (s + 1) % 10, (a + b) % 10], 0, 9),
        "zbl2": dedup_range([b, (b + 1) % 10], 0, 9),
    }


def evaluate_digit3_extras(ex_pred, actual_nums):
    a, b, c = actual_nums
    act_span = max(a, b, c) - min(a, b, c)
    act_sum = a + b + c
    return {
        "actual_span": act_span,
        "actual_sum": act_sum,
        "actual_sum_tail": act_sum % 10,
        "dan2_hit": any(d in actual_nums for d in ex_pred["dan2"]),
        "kill1_hit": ex_pred["kill1"] not in actual_nums,
        "span2_hit": act_span in ex_pred["span2"],
        "sum_tail3_hit": (act_sum % 10) in ex_pred["sum_tail3"],
        "zbl2_hit": any(d in actual_nums for d in ex_pred["zbl2"]),
    }


DIGIT3_EXTRAS_FORMULAS = {
    "fc3d": {
        "dan2": "[A, (B+C)%10]",
        "kill1": "(2A+B)%10",
        "span2": "[(跨度+1)%10, 6]",
        "sum_tail3": "[和值尾, 和值尾+1, (A+B)%10]",
        "zbl2": "[(A-1)%10, (C-1)%10]",
    },
    "pl3": {
        "dan2": "[C, (2A+B)%10]",
        "kill1": "(A+C)%10",
        "span2": "[(A+B)%8+1, 4]",
        "sum_tail3": "[和值尾, 和值尾+1, (A+B)%10]",
        "zbl2": "[B, (B+1)%10]",
    },
}


def compute_lottery_report(key, draws):
    cfg = LOTTERY_CONFIG[key]
    fn, formula_text = get_predict_fn_and_text(key)
    history = []
    stats = {"total": max(0, len(draws) - 1), "full_hits": 0, "good_hits": 0, "any_hits": 0, "zero_hits": 0}
    extras_stats = {"dan2": 0, "kill1": 0, "span2": 0, "sum_tail3": 0, "zbl2": 0} if key in ("fc3d", "pl3") else None
    for i in range(len(draws) - 1):
        prev_d, curr_d = draws[i], draws[i + 1]
        pred = fn(prev_d)
        hit = evaluate_hit(key, pred, curr_d)
        if hit["is_full"]:
            stats["full_hits"] += 1
        if hit["is_good"]:
            stats["good_hits"] += 1
        if (hit["main_hit_count"] + hit["extra_hit_count"]) > 0:
            stats["any_hits"] += 1
        else:
            stats["zero_hits"] += 1
        row = {"based_on_issue": prev_d["issue"], "issue": curr_d["issue"], "date": curr_d["date"], "pred": pred, "actual": {"nums": curr_d["nums"], "extra": curr_d.get("extra", [])}, "hit": hit}
        if key in ("fc3d", "pl3"):
            ex_pred = predict_digit3_extras(key, prev_d)
            ex_hit = evaluate_digit3_extras(ex_pred, curr_d["nums"])
            row["extras_pred"] = ex_pred
            row["extras_hit"] = ex_hit
            for ek in extras_stats:
                if ex_hit[f"{ek}_hit"]:
                    extras_stats[ek] += 1
        history.append(row)
    latest_draw = draws[-1]
    rev_hist = list(reversed(history))
    miss_streak = 0
    for r in rev_hist:
        if r["hit"]["is_full"] or "全落" in r["hit"]["label"]:
            break
        miss_streak += 1
    recent10 = rev_hist[:10]
    r10_good = sum(1 for r in recent10 if r["hit"]["is_good"])
    r10_total = len(recent10)
    r10_rate = (r10_good / r10_total) if r10_total else 0.0
    pass_rate = (stats["good_hits"] / stats["total"]) if stats["total"] else 0.0
    in_reset_queue = (pass_rate < 0.60) or (miss_streak >= 7)
    report = {
        "key": key,
        "name": cfg["name"],
        "bet_desc": cfg["bet_desc"],
        "cost_yuan": cfg["cost_yuan"],
        "pad": cfg["pad"],
        "formula_text": formula_text,
        "latest_draw": latest_draw,
        "next_issue": str(int(latest_draw["issue"]) + 1),
        "next_pred": fn(latest_draw),
        "latest_verification": history[-1] if history else None,
        "stats": stats,
        "decay": {
            "recent10_good": r10_good,
            "recent10_total": r10_total,
            "recent10_rate": round(r10_rate * 100, 1),
            "pass_rate": round(pass_rate * 100, 1),
            "baseline_pct": 60.0,
            "miss_streak": miss_streak,
            "threshold": 7,
            "in_reset_queue": in_reset_queue,
            "warning": in_reset_queue,
        },
        "history": rev_hist,
    }
    if key in ("fc3d", "pl3"):
        report["next_extras"] = predict_digit3_extras(key, latest_draw)
        report["extras_stats"] = extras_stats
        report["extras_formulas"] = DIGIT3_EXTRAS_FORMULAS[key]
    return report


def get_sendkeys():
    env_key = os.environ.get("SERVERCHAN_SENDKEY", "").strip()
    if env_key:
        return [k.strip() for k in env_key.split(",") if k.strip()]
    if CONFIG_PATH.exists():
        try:
            cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
            keys = cfg.get("serverchan_keys") or []
            if isinstance(keys, list) and keys:
                return [str(k).strip() for k in keys if str(k).strip()]
            single = str(cfg.get("serverchan_sendkey", "")).strip()
            return [single] if single else []
        except Exception:
            return []
    return []


def get_sendkey():
    keys = get_sendkeys()
    return keys[0] if keys else ""


def set_sendkey(sendkey):
    cfg = {}
    if CONFIG_PATH.exists():
        try:
            cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
        except Exception:
            cfg = {}
    keys = [k.strip() for k in str(sendkey).replace("，", ",").split(",") if k.strip()]
    cfg["serverchan_keys"] = keys
    cfg["serverchan_sendkey"] = keys[0] if keys else ""
    CONFIG_PATH.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")


def mask_sendkey(k):
    if not k:
        return ""
    if len(k) <= 8:
        return k[:2] + "***"
    return k[:4] + "***" + k[-4:]


def send_serverchan_push(payload=None, sendkey=None):
    keys = [k.strip() for k in str(sendkey).split(",") if k.strip()] if sendkey else get_sendkeys()
    if not keys:
        return {"ok": False, "error": "未配置方糖 SendKey"}
    if payload is None:
        if not DB_PATH.exists():
            payload = build_initial_db()
        else:
            payload = json.loads(DB_PATH.read_text(encoding="utf-8"))

    fc = payload["lotteries"]["fc3d"]
    pl = payload["lotteries"]["pl3"]
    today_str = datetime.now().strftime("%m-%d")

    lines = [
        f"> 更新：{payload.get('updated_at', '')} ｜ [打开看板](https://rokkiy.cn/lotter/)",
        "",
        "### 主推五码（3D / 排列3）",
        "| 彩种 | 下期出号 | 小玩法（胆/杀/跨/尾/沾） | 上期验证 |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for item in (fc, pl):
        np_str = "".join(str(x) for x in item["next_pred"]["main"])
        ne = item["next_extras"]
        ex_str = (
            f"胆{''.join(map(str, ne['dan2']))} 杀{ne['kill1']} "
            f"跨{ne['span2'][0]}/{ne['span2'][1]} 尾{''.join(map(str, ne['sum_tail3']))} 沾{''.join(map(str, ne['zbl2']))}"
        )
        lv = item["latest_verification"]
        act_str = "".join(str(x) for x in lv["actual"]["nums"])
        lines.append(
            f"| **{item['name']}** | `{np_str}` ({item['next_issue'][-3:]}期) | {ex_str} | `{act_str}` **{lv['hit']['label']}** |"
        )

    lines.extend(["", "### 附带研究（大乐透 / 双色球 / 快乐8）"])
    for k in ("dlt", "ssq", "kl8"):
        item = payload["lotteries"][k]
        np = item["next_pred"]
        pred_str = " ".join(str(x).zfill(2) for x in np["main"]) + (
            " + " + " ".join(str(x).zfill(2) for x in np["extra"]) if np["extra"] else ""
        )
        lv = item["latest_verification"]
        lines.append(
            f"- **{item['name']}**（{item['next_issue'][-3:]}期）：`{pred_str}` ｜ 上期({lv['issue'][-3:]}) **{lv['hit']['label']}**"
        )

    title = f"五码战报({today_str})：3D {fc['latest_verification']['hit']['label']} · 排3 {pl['latest_verification']['hit']['label']}"
    desp = "\n".join(lines)
    data = urllib.parse.urlencode({"title": title, "desp": desp}).encode("utf-8")
    results = []
    any_ok = False
    for key in keys:
        req = urllib.request.Request(f"https://sctapi.ftqq.com/{key}.send", data=data, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                res = json.loads(resp.read().decode("utf-8"))
                ok = res.get("code") == 0
                if ok:
                    any_ok = True
                results.append({"key": mask_sendkey(key), "ok": ok, "code": res.get("code")})
        except Exception as exc:
            results.append({"key": mask_sendkey(key), "ok": False, "error": str(exc)})
    return {"ok": any_ok, "results": results}


def _normalize_issue(key, issue):
    s = str(issue).strip()
    if key == "pl3" and len(s) == 7 and s.startswith("20"):
        return s[2:]
    return s


def rebuild_from_raw(raw_map):
    cleaned = {}
    for k, draws in raw_map.items():
        dedup = {}
        for d in draws:
            iss = _normalize_issue(k, d["issue"])
            dedup[iss] = {**d, "issue": iss}
        cleaned[k] = sorted(dedup.values(), key=lambda x: (x["date"], int(x["issue"])))[-30:]
    raw_map = cleaned
    lotteries = {k: compute_lottery_report(k, draws) for k, draws in raw_map.items()}
    reset_queue = [k for k in ("fc3d", "pl3", "dlt", "ssq", "kl8") if lotteries[k]["decay"]["in_reset_queue"]]
    sk = get_sendkey()
    payload = {
        "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "serverchan_configured": bool(sk),
        "serverchan_masked": mask_sendkey(sk),
        "reset_queue": reset_queue,
        "raw": raw_map,
        "lotteries": lotteries,
    }
    DB_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return payload


def build_initial_db():
    return rebuild_from_raw(INITIAL_RAW)


def _http_get_json(url, headers=None):
    req = urllib.request.Request(url, headers=headers or {"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=8) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_latest_draws(auto_push=True):
    if not DB_PATH.exists():
        data = build_initial_db()
    else:
        data = json.loads(DB_PATH.read_text(encoding="utf-8"))

    raw_map = data["raw"]
    updated_notes = []
    any_new = False

    for key, game_no in {"pl3": "35", "dlt": "85"}.items():
        try:
            url = f"https://webapi.sporttery.cn/gateway/lottery/getHistoryPageListV1.qry?gameNo={game_no}&provinceId=0&pageSize=10&isVerify=1&pageNo=1"
            res = _http_get_json(
                url,
                headers={
                    "User-Agent": "Mozilla/5.0",
                    "Referer": "https://www.lottery.gov.cn/",
                    "Origin": "https://www.lottery.gov.cn",
                    "Accept": "application/json",
                },
            )
            items = res.get("value", {}).get("list", [])
            existing_issues = {d["issue"] for d in raw_map[key]}
            added = 0
            for item in reversed(items):
                issue = str(item.get("lotteryDrawNum", "")).strip()
                if not issue or issue in existing_issues:
                    continue
                parts = [int(x) for x in item.get("lotteryDrawResult", "").split()]
                date_str = str(item.get("lotteryDrawTime", ""))[:10]
                if key == "pl3" and len(parts) == 3:
                    raw_map[key].append({"issue": issue, "date": date_str, "nums": parts, "extra": []})
                    added += 1
                elif key == "dlt" and len(parts) == 7:
                    raw_map[key].append({"issue": issue, "date": date_str, "nums": parts[:5], "extra": parts[5:]})
                    added += 1
            if added:
                any_new = True
                raw_map[key] = sorted(raw_map[key], key=lambda x: x["issue"])[-30:]
                updated_notes.append(f"{key}:+{added}")
        except Exception as exc:
            updated_notes.append(f"{key}:skip({type(exc).__name__})")

    for key, name in {"fc3d": "3d", "ssq": "ssq", "kl8": "kl8"}.items():
        try:
            url = f"https://www.cwl.gov.cn/cwl_admin/front/cwlkj/search/kjxx/findDrawNotice?name={name}&pageNo=1&pageSize=10&systemType=PC"
            res = _http_get_json(url, headers={"User-Agent": "Mozilla/5.0", "Referer": "https://www.cwl.gov.cn/", "Accept": "application/json"})
            items = res.get("result", [])
            existing_issues = {d["issue"] for d in raw_map[key]}
            added = 0
            for item in reversed(items):
                issue = str(item.get("code", "")).strip()
                if not issue or issue in existing_issues:
                    continue
                date_str = str(item.get("date", ""))[:10]
                reds = [int(x) for x in str(item.get("red", "")).replace(" ", ",").split(",") if x]
                blue_raw = str(item.get("blue", "")).strip()
                blues = [int(x) for x in blue_raw.split(",") if x] if blue_raw else []
                if reds:
                    raw_map[key].append({"issue": issue, "date": date_str, "nums": reds, "extra": blues})
                    added += 1
            if added:
                any_new = True
                raw_map[key] = sorted(raw_map[key], key=lambda x: x["issue"])[-30:]
                updated_notes.append(f"{key}:+{added}")
        except Exception as exc:
            updated_notes.append(f"{key}:skip({type(exc).__name__})")

    payload = rebuild_from_raw(raw_map)
    triggered = payload.get("reset_queue", [])
    if triggered:
        summary = refit_keys(triggered, raw_map)
        payload = rebuild_from_raw(raw_map)
        payload["auto_refit"] = summary
        updated_notes.append("reset_queue_refit:" + ",".join(triggered))
    payload["sync_notes"] = updated_notes
    if auto_push and any_new and get_sendkey():
        today_date = datetime.now().strftime("%Y-%m-%d")
        last_date = ""
        if PUSH_STATE_PATH.exists():
            try:
                last_date = json.loads(PUSH_STATE_PATH.read_text(encoding="utf-8")).get("last_date", "")
            except Exception:
                last_date = ""
        if today_date != last_date:
            res = send_serverchan_push(payload)
            payload["push_result"] = res
            if res.get("ok"):
                PUSH_STATE_PATH.write_text(json.dumps({"last_date": today_date, "at": payload["updated_at"]}), encoding="utf-8")
    return payload


def refit_keys(keys, raw_map):
    import itertools

    custom = load_custom_formulas()
    summary = {}
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    for key in keys:
        draws = raw_map[key]
        n = len(draws) - 1
        if key in ("fc3d", "pl3"):
            best = None
            for comb in itertools.combinations(DIGIT3_TERM_CANDS.keys(), 5):
                z6 = z3 = ge2 = z0 = r10 = 0
                for i in range(n):
                    a, b, c = draws[i]["nums"]
                    pred = dedup_range([DIGIT3_TERM_CANDS[t](a, b, c) for t in comb], 0, 9)
                    hit = evaluate_hit(key, {"main": pred, "extra": []}, draws[i + 1])
                    if hit["is_full"]:
                        z6 += 1
                        if i >= n - 10: r10 += 1
                    elif "全落" in hit["label"]:
                        z3 += 1
                        if i >= n - 10: r10 += 1
                    if hit["is_good"]: ge2 += 1
                    if hit["main_hit_count"] == 0: z0 += 1
                score = z6 * 120 + z3 * 80 + r10 * 60 + ge2 * 10 - z0 * 20
                if best is None or score > best[0]:
                    best = (score, z6 + z3, ge2, list(comb))
            custom[key] = {"terms": best[3], "updated_at": now_str}
            summary[key] = {"terms": best[3], "full": best[1], "good": best[2]}
        elif key == "dlt":
            bf = max(
                ((sum(sum(1 for d in draws[i+1]["nums"] if d in dedup_range([DLT_FRONT_CANDS[t](draws[i]["nums"], draws[i]["extra"]) for t in comb], 1, 35)) for i in range(n)), list(comb))
                 for comb in itertools.combinations(DLT_FRONT_CANDS.keys(), 5)),
                key=lambda x: x[0],
            )
            bb = max(
                ((sum(sum(1 for d in draws[i+1]["extra"] if d in dedup_range([DLT_BACK_CANDS[t](draws[i]["nums"], draws[i]["extra"]) for t in comb], 1, 12)) for i in range(n)), list(comb))
                 for comb in itertools.combinations(DLT_BACK_CANDS.keys(), 3)),
                key=lambda x: x[0],
            )
            custom[key] = {"front": bf[1], "back": bb[1], "updated_at": now_str}
            summary[key] = {"front": bf[1], "back": bb[1]}
        elif key == "ssq":
            br = max(
                ((sum(sum(1 for d in draws[i+1]["nums"] if d in dedup_range([SSQ_RED_CANDS[t](draws[i]["nums"], draws[i]["extra"]) for t in comb], 1, 33)) for i in range(n)), list(comb))
                 for comb in itertools.combinations(SSQ_RED_CANDS.keys(), 7)),
                key=lambda x: x[0],
            )
            bb = max(
                ((sum(1 for i in range(n) if draws[i+1]["extra"][0] in dedup_range([SSQ_BLUE_CANDS[t](draws[i]["nums"], draws[i]["extra"]) for t in comb], 1, 16)), list(comb))
                 for comb in itertools.combinations(SSQ_BLUE_CANDS.keys(), 2)),
                key=lambda x: x[0],
            )
            custom[key] = {"red": br[1], "blue": bb[1], "updated_at": now_str}
            summary[key] = {"red": br[1], "blue": bb[1]}
        elif key == "kl8":
            bk = max(
                ((sum(sum(1 for d in dedup_range([KL8_CANDS[t](draws[i]["nums"]) for t in comb], 1, 80) if d in draws[i+1]["nums"]) for i in range(n)), list(comb))
                 for comb in itertools.combinations(KL8_CANDS.keys(), 10)),
                key=lambda x: x[0],
            )
            custom[key] = {"terms": bk[1], "updated_at": now_str}
            summary[key] = {"terms": bk[1]}
    FORMULAS_PATH.write_text(json.dumps(custom, ensure_ascii=False, indent=2), encoding="utf-8")
    return summary


def refit_all_formulas():
    if not DB_PATH.exists():
        data = build_initial_db()
    else:
        data = json.loads(DB_PATH.read_text(encoding="utf-8"))
    raw_map = data["raw"]
    summary = refit_keys(("fc3d", "pl3", "dlt", "ssq", "kl8"), raw_map)
    payload = rebuild_from_raw(raw_map)
    payload["refit_summary"] = summary
    return payload


if __name__ == "__main__":
    build_initial_db()
