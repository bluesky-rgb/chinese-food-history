#!/usr/bin/env python3
"""第六十七次扩充（明清食书）：《救荒本草》、李渔《闲情偶寄·饮馔部》。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "《救荒本草》", "cat": "蔬菜", "era": "元明", "year": 1406, "when": "明永乐四年（1406）首刻", "origin": "本土",
  "place": "河南开封（周王封地）", "lng": 114.31, "lat": 34.80,
  "text": "《救荒本草》是明太祖第五子、周王朱橚主持编写的“荒年代食植物图谱”，永乐四年（1406）首刻，被认为是第一部专讲荒年可食野生植物的图谱。朱橚的封地在开封，书序说他读《孟子》“五谷不熟，不如荑稗”，想到旱涝之年百姓能拿来充饥的恐怕不止荑稗，于是向农夫野老收购了四百多种野生植物，种在一个园子里亲自观察，等长成后请画工绘图，再写明花、实、根、干、皮、叶哪些部分可吃。全书收录当时主要分布在河南的野生植物414种，其中只有138种见于前代本草；每种都配了逼真的插图，说明产地、名称、性状、性味、可食部分和吃法，比如赤小豆，荒年时叶和豆都可以吃，绞股蓝的名字也是在这本书里第一次出现，写法是“救饥采叶，熟水，浸去邪味，淘洗净，油盐调食”。此前的本草书多讲治病，很少讲哪些草木可以吃来填饱肚子；这本书把关注点转向灾民的口粮，嘉靖四年（1525）再刻，明末徐光启《农政全书》也予以转载。",
  "src": [S("Wikipedia：Jiuhuang bencao（1406年刊行，第一部救荒植物图谱）", "https://en.wikipedia.org/wiki/Jiuhuang_bencao"), S("Simplelits：救荒本草（414种、138种见于前代本草、1406首刻与1525再刻、《农政全书》转载）", "https://simplelits.com/books/classical/classical-05567-救荒本草"), S("Famine Foods Database（HackMD）：《救荒本草》序原文", "https://hackmd.io/@faminefoods/JHBC-preface"), S("Wellcome Collection：《救荒本草》赤小豆图（414种食用植物均有插图）", "https://wellcomecollection.org/works/tyzx3cth"), S("新湖南（湖南日报）：绞股蓝之名首见于《救荒本草》", "https://m.voc.com.cn/xhn/news/202211/14698913.html")]},
 {"name": "李渔《闲情偶寄·饮馔部》", "cat": "器具与习惯", "era": "清", "year": 1670, "when": "清初（李渔1610—1680年晚年著作）", "origin": "本土",
  "place": "金陵（南京，李渔客居之地）", "lng": 118.78, "lat": 32.04,
  "text": "李渔是明末清初的戏曲家、出版商，客居杭州、南京，靠卖文、刻书和带家班演戏为生，又会造园叠山。他的杂著《闲情偶寄》分词曲、演习、声容、居室、器玩、饮馔、种植、颐养八部，共234个小题，把日常生活写成了一门艺术，“饮馔部”就是其中谈吃的部分。李渔的饮食观很特别：他抱怨造物主给人造了“口腹二物”，“口腹具而生计繁矣，生计繁而诈伪奸险之事出矣”，所以反对奢靡饮食；同时又主张不必拿养生教条折磨自己，“爱食者多食”，“生平爱食之物，即可养身，不必再查《本草》”。他的饮馔部只谈饮食之道，不收果食茶酒。学者常把它和一百年后袁枚的《随园食单》对照：李渔重“道”、反对奢靡，袁枚重“技”、肯定追求美食，还把茶酒一并写入。",
  "src": [S("爱思想：王学泰《文人美食家李渔》（生平、《闲情偶寄》八部234题、“爱食者多食”）", "https://www.aisixiang.com/data/86491.html"), S("扬州大学学报（烹饪）：刘玉梅《李渔与袁枚饮食思想差异及其原因》", "https://lyxy.yzu.edu.cn/__local/F/EA/2C/4B32677F4DACB7540ECD0707DC3_C7423B7F_2F09A.pdf?e=.pdf")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
