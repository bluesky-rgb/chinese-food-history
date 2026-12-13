#!/usr/bin/env python3
"""在 meta.json 中写入“按城市浏览”用的城市表（名称、中心坐标、半径/度）。可重复运行。
条目按坐标归入城市，只表示地图上标在该城市一带，不代表一定起源于此。"""
import json
from pathlib import Path
M = Path(__file__).resolve().parent.parent / "data" / "meta.json"
meta = json.loads(M.read_text(encoding="utf-8"))
meta["cities"] = [
 {"name": "西安（长安）", "lng": 108.94, "lat": 34.26, "r": 0.4},
 {"name": "洛阳", "lng": 112.45, "lat": 34.62, "r": 0.4},
 {"name": "开封（汴京）", "lng": 114.31, "lat": 34.80, "r": 0.4},
 {"name": "北京", "lng": 116.40, "lat": 39.90, "r": 0.4},
 {"name": "南京", "lng": 118.80, "lat": 32.05, "r": 0.4},
 {"name": "杭州（临安）", "lng": 120.16, "lat": 30.27, "r": 0.4},
 {"name": "上海", "lng": 121.47, "lat": 31.23, "r": 0.4},
 {"name": "广州", "lng": 113.26, "lat": 23.13, "r": 0.25},
 {"name": "成都", "lng": 104.07, "lat": 30.67, "r": 0.4},
 {"name": "河西走廊（敦煌）", "lng": 94.66, "lat": 40.14, "r": 0.6},
]
M.write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("cities", len(meta["cities"]))
