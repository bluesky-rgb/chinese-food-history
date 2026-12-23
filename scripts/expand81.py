#!/usr/bin/env python3
"""第八十一次扩充（西南与江城的米食早点）：腾冲饵块与大救驾、武汉三鲜豆皮。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "饵块与腾冲大救驾", "cat": "主食", "era": "清", "year": 1659, "when": "腾冲饵丝据现存资料明代已有；“大救驾”之名传说起于1659年永历帝入腾冲；2005、2012年先后列入保山市级非遗", "origin": "本土",
  "place": "云南腾冲", "lng": 98.49, "lat": 25.02,
  "text": "古人把麦面做的食物统称“饼”，米做的叫“饵”。云南人把好米泡透蒸熟，放进碓里舂成泥状，再揉成长方或扁圆的块，就是饵块；切成丝就是饵丝。腾冲饵丝据现存文字资料明代已有，城郊胡家湾做得最好，传统上选本地老品种籼稻“浆米”，经淘米、醒米、蒸生米、蒸熟米、碓舂、赶压、成形等工序制成，从脚碓舂粑粑到今天的机械制作已有五百多年。饵块可烤、炸、煮、炒，昆明有小锅饵丝、卤饵丝，腾冲人则一日三餐离不开饵丝。腾冲最有名的是炒饵块“大救驾”：把饵块切成小薄片，加鸡蛋或火腿片、腌菜、番茄、葱蒜等同炒，配一碗用当地干腌菜煮的酸汤“青龙过海汤”。2018年首届“中国菜”发布活动中，大救驾名列云南十大经典名菜榜首。2005年《腾冲“大救驾”的传说》、2012年腾越镇饵丝制作工艺先后列入保山市级非遗。",
  "note": "“大救驾”得名相传与南明永历帝有关：1659年永历帝被清军追击逃至腾冲，农家仓促炒了一盘饵块，永历帝食后说“真乃救吾驾也”。此为民间传说。",
  "src": [S("澎湃新闻（腾冲纪）：离不开“饵”的腾冲人（饵丝与大救驾、永历帝传说）", "https://m.thepaper.cn/newsDetail_forward_16454522"), S("携程攻略：腾冲饵丝的历史与工序（明代已有、胡家湾、保山市级非遗）", "https://gs.ctrip.com/html5/you/travels/696/4113281.html"), S("澎湃新闻：腾冲大救驾登云南十大名菜榜首（2018）", "https://www.thepaper.cn/newsDetail_forward_2436290"), S("买购网：饵块得名（“饼”与“饵”、舂米成饵）", "https://m.maigoo.com/citiao/164366.html"), S("搜狐：云南饵块烤炸煮炒四种吃法", "https://m.sohu.com/a/996509824_122492341"), S("网易：云南饵块的吃法（大救驾、昆明卤饵丝与小锅饵丝）", "https://c.m.163.com/news/a/C79JVP960525BLLB.html")]},
 {"name": "三鲜豆皮", "cat": "名菜与小吃", "era": "民国", "year": 1931, "when": "1931年武汉厨师改良传统豆皮，后以老通城闻名", "origin": "本土",
  "place": "湖北武汉", "lng": 114.28, "lat": 30.59,
  "text": "武汉人把吃早饭叫“过早”，三鲜豆皮是街头出现频率仅次于热干面的过早小吃，也是用料最丰富、做法最繁的一种。武汉豆皮不是凉拌用的那种豆腐皮，而是“一张皮、一层糯米饭、一份臊子”的组合：把黄豆、大米、绿豆泡一夜后磨成糊，在大煎盘上摊成薄皮，半熟时淋上蛋液，蛋液凝固后翻面，铺上蒸好的糯米饭，再浇上用五花肉、香干、冬笋、香菇等炒成的臊子，折好后煎到外皮焦脆，再切块分售。所谓“三鲜”就是指这些馅料。豆皮原本是武汉人逢年过节才做的家常吃食，1931年一位本地厨师改良了传统做法，后来这家店发展成以豆皮闻名的老通城，有“豆皮大王”之称。如今武汉街头巷尾的早点摊大多都卖豆皮。",
  "src": [S("Wikipedia：Doupi（1931年本地厨师改良，后开设老通城）", "https://en.wikipedia.org/wiki/Doupi"), S("关键评论网：鄂菜之兵法——武汉三鲜豆皮的做法与地位", "https://www.thenewslens.com/article/153996"), S("武汉本地宝：老通城豆皮“豆皮大王”", "https://m.bendibao.com/show575821_3.html")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
