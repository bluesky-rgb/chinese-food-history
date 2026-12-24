#!/usr/bin/env python3
"""第八十三次复查：《养小录》补充学术来源与成书渊源。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
U = "https://cjournal.hep.com.cn/1673-0437/CN/PDF/10.2018103488893"
N = "据《生活世界》2018年刊文，《养小录》是顾仲取杨子建《食宪》（康熙三十七年，1698）中有关饮食的内容，结合自己的经验编成，因此可追溯到康熙年间。"
for f in foods:
    if f["name"] == "顾仲《养小录》":
        if U not in {s.get("url") for s in f["src"]}:
            f["src"].append({"title": "生活世界（高等教育出版社，2018）：南瓜的食用史（《养小录》取材于杨子建《食宪》）", "url": U})
        if N not in f.get("note", ""):
            f["note"] = (f.get("note", "") + N) if f.get("note") else N
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("ok")
