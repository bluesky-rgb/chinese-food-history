#!/usr/bin/env python3
"""第七十九次复查：核对第111—117次扩充的14个条目；红曲条补“丹曲”出处。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
for f in foods:
    if f["name"] == "红曲：古田红曲与永春老醋":
        u = "https://www.sciengine.com/doi/pdfView/455E44A05A6B413AA933FA3EB957D693"
        if u not in {s.get("url") for s in f["src"]}:
            f["src"].append({"title": "食品科学（2008）：红曲古称丹曲，是我国允许使用的食用色素之一", "url": u})
        u2 = "https://en.wikipedia.org/wiki/Red_yeast_rice"
        if u2 not in {s.get("url") for s in f["src"]}:
            f["src"].append({"title": "Wikipedia：Red yeast rice（红曲米呈红紫色）", "url": u2})
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("ok")
