#!/usr/bin/env python3
"""第九十五次复查：第156次扩充新增的“醪糟（酒酿）”与已有的“醪糟（甜酒酿）”重复，合并为一条。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
NEW_SRC = [{"title": "新华社（环球网转载）：大竹月华镇醪糟走向世界", "url": "https://china.huanqiu.com/article/4LXI001UbzF"},
           {"title": "湖北日报（2025）：孝感麻糖米酒的地方标准与保护条例", "url": "https://epaper.hubeidaily.net/pc/attachment/202511/14/a19072ed-15e4-4a3d-874b-bc7c152ec047.pdf"},
           {"title": "Wikipedia：Jiuniang（醪糟、江米酒、甜白酒等名称）", "url": "https://www.wikipedia.org/wiki/Jiuniang"}]
ADD_TEXT = "四川达州大竹县月华镇以“东柳醪糟”著称，当地县志说它“始于汉朝，盛于清朝”，“甜酒亦以糯米酿成，和糟食用，故名醪糟”；过去镇上人挑着担子走街串巷叫卖，改革开放后发展成机械化生产，如今据称全球每10瓶醪糟就有4瓶出自大竹。湖北孝感米酒与孝感麻糖并称，20世纪90年代曾因减料、低价竞争导致市场混乱，2004年起陆续出台地方标准整顿，《孝感麻糖米酒保护和发展条例》于2026年1月1日起施行。"
ANCHOR = "醪糟既能直接吃"
NOTE_ADD = "大竹“始于汉朝”出自地方县志的说法。"
foods = [f for f in foods if f["name"] != "醪糟（酒酿）"]
for f in foods:
    if f["name"] == "醪糟（甜酒酿）":
        have = {s.get("url") for s in f["src"]}
        for s in NEW_SRC:
            if s["url"] not in have:
                f["src"].append(s)
        if ADD_TEXT not in f["text"] and ANCHOR in f["text"]:
            f["text"] = f["text"].replace(ANCHOR, ADD_TEXT + ANCHOR)
        if NOTE_ADD not in f.get("note", ""):
            f["note"] = f.get("note", "") + NOTE_ADD
    f["text"] = f["text"].replace("“醪糟（酒酿）”", "“醪糟（甜酒酿）”")
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("ok", len(foods))
