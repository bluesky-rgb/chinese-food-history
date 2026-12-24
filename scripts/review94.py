#!/usr/bin/env python3
"""第九十四次复查：第154次扩充新增的“萨其马”与已有的“萨其马与满族饽饽”重复，合并为一条。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
NEW_SRC = [{"title": "中国故事网：满族春节美食——《燕京岁时记》“萨其马乃满洲饽饽”", "url": "https://www.ourchinastory.com/cn/amp/7466"},
           {"title": "北京旅游网英文版：Beijing Saqima（清代用于祭祀）", "url": "https://english.visitbeijing.com.cn/article/4As32FVDC9u"}]
ADD_TEXT = "清代萨其马常用作祭祀供品，富察敦崇《燕京岁时记》也说“萨其马乃满洲饽饽”。旧时北京的点心铺分“满洲饽饽铺”（多在内城）和“南果铺”（多在南城），招牌上写“满汉饽饽”，都卖萨其马。"
ANCHOR = "今天萨其马在南方也叫“马仔”"
foods = [f for f in foods if f["name"] != "萨其马"]
for f in foods:
    if f["name"] == "萨其马与满族饽饽":
        have = {s.get("url") for s in f["src"]}
        for s in NEW_SRC:
            if s["url"] not in have:
                f["src"].append(s)
        if ADD_TEXT not in f["text"] and ANCHOR in f["text"]:
            f["text"] = f["text"].replace(ANCHOR, ADD_TEXT + ANCHOR)
    for k in ("“萨其马”",):
        f["text"] = f["text"].replace("（参见“萨其马”“", "（参见“萨其马与满族饽饽”“")
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("ok", len(foods))
