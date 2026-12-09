#!/usr/bin/env python3
"""第十五次扩充：广西、云南、内蒙古名食（每条附出处）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "手把肉", "cat": "肉食与水产", "era": "元明", "year": 1594, "when": "游牧传统，明代《夷俗记》已有记载", "origin": "本土",
  "place": "内蒙古锡林郭勒", "lng": 116.05, "lat": 43.93,
  "text": "蒙古族把羊按关节带骨分块，白水下锅，几乎不放佐料，肉刚变色就捞出，一手把肉、一手持刀割着吃，故名。明代萧大亨《夷俗记》说蒙古人吃肉多半熟，因为半熟耐饿养人。吃时讲究刀刃朝内，羊胸叉、后腿等好部位先敬尊长贵客。蒙古族饮食分“红食”（肉）和“白食”（奶食），手把肉是红食的代表。",
  "src": [S("网易：手把肉与《夷俗记》", "https://c.m.163.com/news/a/G8S4QRUS0543II0G.html"),
          S("澎湃新闻：内蒙古十大美食", "https://m.thepaper.cn/baijiahao_4457187"),
          S("中时新闻网：蒙古族的白食与红食", "https://www.chinatimes.com/opinion/20230317000004-262106")]},
 {"name": "汽锅鸡", "cat": "名菜与小吃", "era": "清", "year": 1880, "when": "云南传统，用建水紫陶汽锅", "origin": "本土",
  "place": "云南建水、昆明", "lng": 102.83, "lat": 23.62,
  "text": "汽锅是建水紫陶做的扁圆陶锅，锅底中央有一根空心汽嘴。鸡块和姜、葱、草果放进汽锅，架在开水锅上，蒸汽从汽嘴进入、在锅里凝成汤，蒸三四个小时，汤是一滴滴蒸汽聚成的，原汁原味。建水紫陶烧制技艺2008年列入国家级非遗；很多建水人对紫陶的最初记忆就是奶奶火上炖的汽锅鸡。",
  "note": "汽锅鸡的起源年代缺少可靠文献，年份只用于在时间轴上排序。",
  "src": [S("人民政协报：建水紫陶与汽锅鸡", "https://www.rmzxw.com.cn/c/2023-07-10/3375156.shtml"),
          S("买购网：汽锅鸡做法", "https://m.maigoo.com/citiao/158770.html")]},
 {"name": "云南鲜花饼", "cat": "名菜与小吃", "era": "改革开放以来", "year": 1988, "when": "清代已有玫瑰饼，1980年代起成为云南名点", "origin": "本土",
  "place": "云南昆明、安宁", "lng": 102.71, "lat": 25.04,
  "text": "层层起酥的饼皮里包着用糖腌过的食用重瓣玫瑰花瓣，每年4月底到5月初玫瑰盛开时最新鲜。清代已有应时的玫瑰饼，《燕京岁时记》记北京四月以玫瑰花做饼；云南则把它做成了地方名点，1988年创立的嘉华等烘焙企业建起玫瑰园，让鲜花饼成为最常见的云南伴手礼。",
  "note": "“清代云南饼师创制、乾隆喜爱”的说法流传很广，但没有找到原始文献；《燕京岁时记》所记是北京的玫瑰饼。",
  "src": [S("昆明日报（人民日报客户端）：滇派甜点与鲜花饼", "https://www.peopleapp.com/rmharticle/30026668975"),
          S("China Daily：Yunnan flower cake", "https://govt.chinadaily.com.cn/a/201906/26/WS5d12d506498e12256565e8f3.html")]},
 {"name": "桂林米粉", "cat": "主食", "era": "改革开放以来", "year": 2021, "when": "传统久远，2021年列入国家级非遗", "origin": "本土",
  "place": "广西桂林", "lng": 110.29, "lat": 25.27,
  "text": "早籼米、晚籼米和两年陈米按比例混合，泡后磨浆、发酵、在石臼里舂打再压成圆粉条。吃时鲜粉在热水里烫几秒，配卤牛肉、脆皮锅烧，淋用八角、茴香、桂皮和罗汉果等几十种香料熬的卤水，撒酥黄豆，再自己加酸豆角、辣椒。桂林全市有米粉店5000多家，从业者超过10万人；2021年桂林米粉制作技艺列入国家级非遗。",
  "note": "“秦始皇修灵渠时北方士兵思念面食而创米粉”是常见传说，缺乏史料证据。",
  "src": [S("中国非物质文化遗产网：米粉制作技艺（桂林米粉制作技艺）", "https://www.ihchina.cn/project_details/23596.html"),
          S("关键评论网：桂林米粉的卤水与锅烧", "https://www.thenewslens.com/article/94054")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
