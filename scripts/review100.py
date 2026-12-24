#!/usr/bin/env python3
"""第一百次复查：来源偏弱条目“潮汕卤鹅”补充财经媒体来源与当代产业信息。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
OLD = "80年代开始兴盛。"
NEW = "80年代开始兴盛。如今澄海已形成从种鹅繁育、鹅苗孵化、肉鹅饲养、卤制加工到羽绒利用、电商销售的完整产业链，卤鹅肝、鹅肉丸等预制菜也不断出现，《汕头市澄海区狮头鹅产业高质量发展规划（2024—2030年）》提出打造百亿产业链。"
SRC = {"title": "21世纪经济报道（南方财经，2026）：澄海狮头鹅产业链与2024—2030年发展规划", "url": "https://www.sfccn.com/2026/1-18/5MMDE1MTNfMjA5NzU5Mg.html"}
for f in foods:
    if f["name"] == "潮汕卤鹅":
        if NEW not in f["text"]:
            f["text"] = f["text"].replace(OLD, NEW, 1)
        if SRC["url"] not in [s.get("url") for s in f["src"]]:
            f["src"].append(SRC)
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("ok")
