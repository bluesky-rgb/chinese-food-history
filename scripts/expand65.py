#!/usr/bin/env python3
"""第六十五次扩充（宋元食书）：蟹酿橙、《吴氏中馈录》。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "蟹酿橙", "cat": "名菜与小吃", "era": "宋", "year": 1250, "when": "南宋林洪《山家清供》记载；1984年杭州厨师据书仿制", "origin": "本土",
  "place": "南宋临安（今浙江杭州）", "lng": 120.15, "lat": 30.24,
  "text": "南宋林洪的《山家清供》分上下两卷、一百零四节，记录以山野蔬果、禽鱼为料的“山家”饮食，夹着掌故和诗文，是宋代文人饮食趣味的代表作。其中“蟹酿橙”的做法是：挑黄熟的大橙子切下顶盖，挖去瓤，留一点橙汁，把蟹膏、蟹肉填进去，再盖上带枝的顶盖，放进小甑里用酒、醋、水蒸熟，蘸醋、盐吃，“香而鲜，使人有新酒菊花、香橙螃蟹之兴”。同书“持螯供”也说吃蟹只要“橙醋”就足以把它的风味发挥出来，用葱、芹去配反而坏了原味。宋人吃蟹配橙，不像今天多配姜醋。1984年，杭州厨师根据《山家清供》的记载研究仿制，用甜橙、蟹粉、香雪酒、醋和菊花蒸制，这道菜后来在全国烹饪大赛中获金牌，2000年被杭州市政府认定为48道杭州名菜之一，成了“仿宋菜”的代表。",
  "src": [S("镜周刊：宋代螃蟹料理（《山家清供》“蟹酿橙”“持螯供”原文）", "https://www.mirrormedia.mg/story/20220214food001"), S("全国团体标准信息平台：杭帮菜经典名菜标准（蟹酿橙1984年仿制、2000年48道杭州名菜）", "https://www.ttbz.org.cn/upload/file/20241020/6386501450045322267816411.pdf"), S("豆瓣读书：《山家清供》（中华书局整理本，二卷104节）", "https://book.douban.com/subject/25797851/")]},
 {"name": "《吴氏中馈录》", "cat": "器具与习惯", "era": "元明", "year": 1290, "when": "旧题“宋浦江吴氏”；成书年代有宋末元初、元末明初等说法", "origin": "本土",
  "place": "浙江浦江", "lng": 119.89, "lat": 29.45,
  "text": "《吴氏中馈录》全名题作“宋浦江吴氏中馈录”，“中馈”指家中的饮食之事。作者只知是浦江一位姓吴的女性，常被看作已知最早由中国女性撰写（或托名女性）的食谱。全书分三部分：“脯鲊”以肉、鱼等荤菜为主，“制蔬”是素菜，“甜食”是面点和小吃，共七十多个品种，对选料、加工、调味、火候都写得具体通俗，书中用到的原料和调料约一百一十五种，烹调和加工方法一百二十多种，炙、腌、炒、煮、焙、蒸、酱、糟、醉、晒都有，不少做法和名称至今仍在江南民间沿用。书里大量是腌、糟、酱、醉的保存食品，可以直接吃，也可以当做菜的配料，反映的是江南普通人家的日常厨房，而不是宫廷或文人的筵席。",
  "note": "成书年代有争议：一般据题名定为宋代或宋末元初；也有学者从菜名和时空信息考察，认为成书于元末明初，作者可能是吴直方。此处取宋末元初。",
  "src": [S("Wikipedia：Wushi Zhongkuilu（晚13世纪，已知最早署名女性的中国烹饪著作）", "https://en.wikipedia.org/wiki/Wushi_Zhongkuilu"), S("Simplelits：吴氏中馈录（三类七十多品、原料115种、方法120多种）", "https://simplelits.com/books/classical/classical-04783-吴氏中馈录"), S("南宁职业技术学院学报：浦江吴氏《中馈录》的菜谱学识读（成书于元末明初、作者或为吴直方）", "https://nnzd.cbpt.cnki.net/portal/journal/portal/client/paper/75a38ff4f1cabd8c0d91ad92da68bd80"), S("工商时报（刘海永《大宋饕客》摘录）：《吴氏中馈录》的十几种烹调方法", "https://www.ctee.com.tw/news/20191208700275-431001")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
