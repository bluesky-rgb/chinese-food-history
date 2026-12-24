#!/usr/bin/env python3
"""第一百六十三次扩充：烤乳猪（炙豚）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "烤乳猪（炙豚）", "cat": "名菜与小吃", "era": "魏晋南北朝", "year": 544, "when": "周代“炮豚”列入八珍；北魏《齐民要术》记“炙豚”；今为广东祭祖、婚嫁的重头菜", "origin": "本土",
  "place": "从中原到岭南（图上标广州）", "lng": 113.26, "lat": 23.13,
  "text": "烤乳猪的历史可以追到周代：《礼记》所记“八珍”中的“炮豚”就是烤小猪，做法极繁复——挖空乳猪腹腔填进枣子，用芦苇包裹再涂泥烤，泥干剥开后裹上米粉糊下油锅炸，再切块放进小鼎里隔水炖三天三夜，蘸醋和酱吃。到北魏，贾思勰在《齐民要术》里把“炙豚”当作重要的烹饪成果记下来，形容它“色同琥珀，又类真金，入口则消”。北京人原本也爱吃烤小猪，唐鲁孙回忆，北平在实行屠宰税、猪只要盖印戳之后，烤小猪就很难吃到了。烤乳猪真正“独领风骚”是在广东：传入岭南后，粤菜厨师改用木炭，创出腌制“三板斧”——香料涂腔、糖水淋身，再用柱侯酱、南乳等调成浓汁刷皮，分几步烤成，皮又分光滑红亮的“光皮”和起满小泡的“麻皮”。在珠江三角洲，婚嫁、祭祖、开张都要用乳猪，清明前酒家门口摆满烧猪，名气大的一家能卖出几百只。烤乳猪属于广式烧腊中的“烧味”，与叉烧、烧鹅同列（参见“周代‘八珍’”“《齐民要术》”“叉烧”“家猪”）。",
  "note": "“炮豚即烤乳猪”与传入岭南的过程出自今人概述；清代宫廷与“满汉全席”中的位置和“火帝烧猪圈”传说均未收入。",
  "src": [S("京报网（2022）：“烤”字考与周代“炮”的做法", "https://news.bjd.com.cn/2022/08/17/10135571.shtml"), S("关键评论网：粤菜兵法——烤乳猪为何在广东独领风骚（唐鲁孙、《礼记》《齐民要术》）", "https://www.thenewslens.com/article/80181"), S("凤凰网：烤乳猪，开天辟地的美味（广式“三板斧”）", "https://news.ifeng.com/c/7faNsEyRQ8L"), S("网易：烤乳猪与广东清明祭祖、婚嫁", "https://c.m.163.com/news/a/IATDRFSI05562QFN.html"), S("工商时报：烤乳猪的历史（《齐民要术》炙豚）", "https://ctee.com.tw/lohas/food/343612.html"), S("珠江时报：广式烧腊分烧味、卤味、腊味", "https://szb.nanhaitoday.com/epaper/zjsb/html/2020-09/05/content_15286.htm")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
