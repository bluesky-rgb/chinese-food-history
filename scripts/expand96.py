#!/usr/bin/env python3
"""第九十六次扩充（宫廷与外交宴）：千叟宴、明代款待朝贡使臣的宴与沿途廪给。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "千叟宴", "cat": "名菜与小吃", "era": "清", "year": 1785, "when": "康熙五十二年（1713）、六十一年（1722）；乾隆五十年（1785）；嘉庆元年初（乾隆为太上皇）", "origin": "本土",
  "place": "北京（畅春园、乾清宫）", "lng": 116.39, "lat": 39.92,
  "text": "千叟宴是清代皇帝宴请全国老人的大宴，规模最大、举办次数最少。康熙五十二年（1713年）康熙六十大寿时首次举行，宴请各地老人；康熙六十一年（1722年）又在乾清宫办了一次，到场的70岁以上老人有2417人。乾隆也办过两次，最后一次时他已八十多岁，于是把赴宴年龄从60岁提高到70岁以上，即便如此仍有三千多位老人到场，饭菜酒水的供应本身就是难题。宴席在正月举行，天寒地冻，乾隆五十年那次以火锅为主角，老人们不用再吃被风吹冷的菜。乾隆本人就爱吃火锅：据记载，乾隆四十四年八月十六日到九月十六日这一个月的御膳，共上了23种火锅、66次，有鸡鸭、全羊、黄羊片、鹿肉、豆腐和各种菜蔬火锅。康熙六十大寿时，沿途还给迎驾的老人赐食，称“克什”（满语“赏赐”）。",
  "note": "相传千叟宴吃火锅出自和珅的主意，并有鹿肉、飞龙等12种野味，属传说，未见可靠出处。有资料把最后一次千叟宴写作1795年，按嘉庆元年应为1796年初。",
  "src": [S("关键评论网：千叟宴的举办次数与人数", "https://www.thenewslens.com/article/91309"), S("新民周刊（2024）：乾隆五十年千叟宴以火锅为主角、乾隆四十四年御膳火锅23种66次", "https://img1.xinmin.cn/xmzk/2024-01-29/730129.pdf"), S("中国新闻网：清代皇家火锅与故宫藏火锅", "https://www.chinanews.com.cn/gn/2023/01-06/9928679.shtml"), S("网易（故宫寿展）：《康熙万寿图卷》中的千叟宴与“克什”赐食", "https://www.163.com/dy/article/C0P9CM5K05169572.html"), S("食力foodNEXT：千叟宴野味火锅的传说", "https://www.foodnext.net/life/culture/paper/5357444098")]},
 {"name": "明代款待朝贡使臣：宴赏与沿途廪给", "cat": "器具与习惯", "era": "元明", "year": 1507, "when": "洪武以来的朝贡制度；正统十四年（1449）、正德元年（1507）实录记载", "origin": "本土",
  "place": "北京与广东等入贡口岸", "lng": 116.40, "lat": 39.90,
  "text": "明太祖即位后恢复朝贡制度，从洪武元年（1368年）起遣使到安南、占城、爪哇、日本、高丽、暹罗等国招谕，各国各有贡期、贡船和使团人数的规定，洪武十六年（1383年）又向暹罗等五十九国颁发“勘合”。朝廷以“宾礼”对待来朝使臣，宴请和沿途供给是其中的重要一环。据《明实录》，原先暹罗、爪哇、占城等国贡使回国时，朝廷要专门派官员到广东设宴、安排沿途口粮；正统十四年（1449年）有官员奏请改由广东当地的镇守、巡按和三司官员设宴，不必再从京城派人远道而来，获准。正德元年（1507年），皇帝又命礼部、兵部：此后四方使臣进京朝贡，宴会饮食要丰盛洁净，来往路上由驿站按规定供给粮食，以示怀柔远人。",
  "src": [S("香港中文大学《中国文化研究所学报》（陈学霖）：明代朝贡制度、贡期与勘合", "https://www.cuhk.edu.hk/ics/journal/articles/v54p029.pdf"), S("Southeast Asia in the Ming Shi-lu：正统十四年十一月初九（广东设宴）", "https://epress.nus.edu.sg/msl/reign/zheng-tong/year-14-month-11-day-9"), S("Southeast Asia in the Ming Shi-lu：正德元年十二月二十三日（宴会丰洁、驿站给粮）", "https://epress.nus.edu.sg/msl/reign/zheng-de/year-1-month-12-day-23"), S("法源（期刊摘要）：明代宾礼与朝贡礼仪秩序", "https://lawdata.com.tw/tw/detail.aspx?no=334801")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
