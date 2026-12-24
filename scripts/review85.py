#!/usr/bin/env python3
"""第八十五次复查：为“正德禁猪”补充史料性质的说明与学术来源。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
SRC = {"title": "明代研究（2023）：孙岩《明武宗亲征应州史事考——兼论〈明武宗实录〉的书写特征》", "url": "https://ming.cnhis.ncnu.edu.tw/wp-content/uploads/2024/01/ming41_02Sun_full.pdf"}
EXTRA = "需要注意的是，《明武宗实录》修于嘉靖元年至四年（1522—1525），有研究指出其修纂者以揭露武宗负面形象为主要倾向，使用其中记载时宜与其他材料对读。"
for f in foods:
    if f["name"] == "正德禁猪":
        if SRC["url"] not in {s.get("url") for s in f["src"]}:
            f["src"].append(SRC)
        if EXTRA not in f.get("note", ""):
            f["note"] = f.get("note", "") + EXTRA
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("ok")
