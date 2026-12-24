#!/usr/bin/env python3
"""第八十二次复查：为可靠来源偏少的条目补充来源，并记录炸牛奶诞生年代分歧。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
def S(t, u): return {"title": t, "url": u}
ADD = {
 "炸牛奶": [S("Wikipedia: Fried milk（起源于顺德的粤式甜品）", "https://en.wikipedia.org/wiki/Fried_milk"),
          S("米其林指南（2021）：顺德菜牛乳入馔的精彩变奏", "https://guide.michelin.com/hk/zh_HK/article/features/shun-de-milk-cantonese-cuisine")],
 "普洱茶与普洱贡茶": [S("爱思想（陈维新）：鄂尔泰与雍正对云南改土归流的“君臣对话”", "https://www.aisixiang.com/data/115901.html")],
}
NOTE = {
 "炸牛奶": "关于炸牛奶的诞生时间和发明人，说法不一：有的说是20世纪80年代前后一位精通面点的顺德厨师所创；今日头条“激活非遗”报道则称诞生于20世纪70年代中后期，由乐从名厨刘伟从炒牛奶和脆皮马蹄糕得到启发而创。",
}
for f in foods:
    have = {x.get("url") for x in f["src"]}
    for s in ADD.get(f["name"], []):
        if s["url"] not in have:
            f["src"].append(s)
    n = NOTE.get(f["name"])
    if n and n not in f.get("note", ""):
        f["note"] = (f.get("note", "") + n) if f.get("note") else n
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("ok")
