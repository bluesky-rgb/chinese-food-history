#!/usr/bin/env python3
"""第七十七次扩充（马背与雨林）：马奶酒（其格、克么孜）、黎族山兰稻与山兰酒。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "马奶酒（其格、克么孜）", "cat": "饮品", "era": "元明", "year": 1280, "when": "《史记·匈奴列传》已有游牧民饮马奶的记载；元代宫廷宴饮常用；今仍流行于内蒙古、新疆牧区", "origin": "本土",
  "place": "内蒙古草原与新疆伊犁、阿勒泰牧区", "lng": 116.0, "lat": 44.0,
  "text": "马奶酒是把鲜马奶发酵而成的低度饮料，蒙古语叫“其格”，哈萨克语叫“克么孜”，是蒙古族、哈萨克族、柯尔克孜族等游牧民族最喜爱的饮品。有关它的最早记载见于《史记·匈奴列传》。传统做法是“撞击发酵”：据说起源于牧民远行时把鲜奶装在皮囊里随身带着，一路颠簸撞击，奶就发热发酵了。后来人们把刚挤的马奶盛在皮囊或木桶里，用特制木棒反复搅动，奶在撞击中升温、发酵、分离，渣滓下沉，上面清亮的乳清就是马奶酒。每年七八月牛肥马壮，是酿马奶酒的季节。马奶酒酸甜微醺，酒精度只有1.5%—3%左右。据马可·波罗记载，忽必烈在宫廷宴会上用马奶酒犒赏功臣；元代宫廷饮食书《饮膳正要》也把它看作滋补之品，蒙古人称之为“蒙古八珍”中的“白玉浆”。牧民至今用马奶酒招待客人、举行宴会；在新疆，市场上的马奶多做成酸马奶出售，因为鲜马奶难以保存。哈萨克饮食中，秋冬宰牲时会把碎肉、脂肪、血、大蒜等灌进肠衣做成香肠，马肉肠“卡孜”也是传统名食。",
  "src": [S("澎湃新闻（线上展览）：哈萨克族奶制品——马奶酒（克么孜）的制作", "https://m.thepaper.cn/baijiahao_22986863"), S("新浪体育：马奶酒的历史（《史记·匈奴列传》、撞击发酵、忽必烈、《饮膳正要》、白玉浆）", "https://sports.sina.cn/others/mashu/horsefashion/2020-01-16/detail-iihnzahk4490360.d.html?vt=4"), S("中国日报内蒙古：Kumiss 马奶酒（酒精度1.5%—3%、忽必烈赏赐）", "https://innermongolia.chinadaily.com.cn/baotou/2020-08/17/c_97312.htm"), S("中华网：新疆特色奶（国内马奶多为酸马奶、多民族有喝马奶的传统）", "https://m.tech.china.com/tech/article/20220119/20220119990172.html"), S("Wikipedia：Kazakh cuisine（秋冬宰牲制肠、马肉肠 qazy）", "https://en.wikipedia.org/wiki/Kazakh_cuisine")]},
 {"name": "黎族山兰稻与山兰酒", "cat": "主食", "era": "改革开放以来", "year": 2015, "when": "黎族传统旱稻；2015年起中国热带农业科学院驻村帮扶，选育高产山兰稻", "origin": "本土",
  "place": "海南白沙黎族自治县", "lng": 109.45, "lat": 19.22,
  "text": "山兰稻是海南黎族在山坡上种的旱稻，不用水田。白沙一带的润方言黎族过去就靠山兰旱稻为生，农闲时结伴进山打猎。山兰米软糯清香，黎家把它和野味、黑豆等装进竹筒，用芭蕉叶封口烤熟，就是有名的竹筒饭；山兰米酿的山兰酒是黎家待客必备，鱼茶、肉茶和酸鱼酸肉也是黎家特色。每年11月山兰稻成熟，村里德高望重的老人“奥雅”择吉日“请稻神”，摘下第一束稻穗悬挂祈福，外出的村民、外嫁的女儿都赶回来舂糍粑、备山兰酒，过“啦奥门”——黎语意为“吃新米、庆丰收”。山兰稻产量很低，2015年起中国热带农业科学院向白沙拥处村派驻第一书记，引种“黑山兰糯”并选育优质种子，帮当地提高产量，把山兰稻和啦奥门丰收节做成了文旅特色。",
  "src": [S("新京报：润方言黎族（靠山兰旱稻为生、山兰酒竹筒饭酸鱼酸肉、啦奥门与奥雅请稻神）", "https://www.bjnews.com.cn/detail/1795322076129799.html"), S("新民晚报：黎家竹筒饭与山兰米、山兰酒", "https://xmwb.xinmin.cn/resfile/2014-05-22/B04/B04.pdf"), S("中国热带农业科学院：拥处村帮扶与“黑山兰糯”选育", "https://www.catas.cn/contents/8/248392.html"), S("中国新闻网：海南白沙“啦奥门”山兰丰收文化活动（2025）", "https://www.chinanews.com.cn/tp/2025/11-29/10523498.shtml"), S("澎湃新闻（海南日报）：山兰酒等海南传统酒", "https://m.thepaper.cn/baijiahao_7134230")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
