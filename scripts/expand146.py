#!/usr/bin/env python3
"""第一百四十六次扩充：九转大肠。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "九转大肠", "cat": "名菜与小吃", "era": "清", "year": 1880, "when": "清光绪年间，济南后宰门街九华楼", "origin": "本土",
  "place": "山东济南（后宰门街九华楼）", "lng": 117.02, "lat": 36.67,
  "text": "九转大肠是济南的传统名菜，原名“红烧大肠”。它出自老城后宰门街的九华楼饭庄，这家店由济南富商杜氏等人开办，杜氏偏爱“九”字，名下商号都冠以“九”字。九华楼规模不大，但厨师擅长烹制猪下水，红烧大肠很出名。相传光绪年间杜氏宴客，席上的红烧大肠赢得满座称赞，一位文士为迎合店主“尚九”的癖好，又借道家炼“九转仙丹”的说法称赞这道菜工序繁复、滋味绝妙，于是改名“九转大肠”。做法是先把大肠煮熟，再油炸，后加糖、醋、酱油和清汤烧㸆，反复出勺入锅直到入味，调料里还有砂仁、肉桂、豆蔻等中药香料，以及葱、姜、蒜，出锅撒香菜末，酸甜香辣咸五味兼备，色泽红润。济南用的是大肠头，北京的京鲁菜则用套肠的方法。这道菜让过去宴席上不登大雅之堂的“杂碎”成了鲁菜大席上的名菜，至今被看作检验鲁菜厨师功夫的试金石；九华楼旧址在2003年旧城改造时拆除，后来异地重建。",
  "note": "“九转”得名于文士取名之说属传说，也有人解释为㸆制时要反复晃锅。杜氏的名字，有报道称杜九龄，未见可靠史料。",
  "src": [S("凤凰网：九转大肠的来历与做法（九华楼杜氏、套肠）", "https://news.ifeng.com/c/8N9zeWiiItg"), S("大众新闻（2026）：巷说济南——后宰门街与九转大肠", "https://m.dzplus.dzng.com/share/general/0/NEWS3821029FHGBETUPVILIP"), S("Wikipedia：Braised intestines in brown sauce", "https://en.wikipedia.org/wiki/Braised_intestines_in_brown_sauce")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
