#!/usr/bin/env python3
"""第七十七次复查：核对第91—101次扩充条目的地名与坐标。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
fix = {
 "“地沟油”整治": ("全国（山东济南等地大案）", 117.00, 36.67),
 "“瘦肉精”与“健美猪”": ("河南孟州、温县、济源", 112.79, 34.91),
 "贝丘：海边先民的贝壳堆": ("东南沿海（浙江余姚井头山）", 121.37, 30.06),
}
for f in foods:
    if f["name"] in fix:
        f["place"], f["lng"], f["lat"] = fix[f["name"]]
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("ok")
