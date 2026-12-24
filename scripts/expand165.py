#!/usr/bin/env python3
"""第一百六十五次扩充：夫妻肺片、龟苓膏。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "夫妻肺片", "cat": "名菜与小吃", "era": "民国", "year": 1933, "when": "清末成都已有凉拌牛杂“废片”；1930年代郭朝华、张田政夫妇摆摊成名，1933年开店；2010年列入四川省级非遗", "origin": "本土",
  "place": "四川成都（长顺街、半边桥街一带）", "lng": 104.06, "lat": 30.67,
  "text": "夫妻肺片是成都名凉菜，用牛头皮、牛心、牛舌、牛肚和牛肉卤煮后切成薄片，拌红油、花椒、芝麻等，红亮麻辣——菜里其实没有肺，也不是夫妻。早在清末，成都街头就有许多挑担提篮的小贩卖凉拌牛杂，用便宜的边角料卤煮切片，价廉物美，很受黄包车夫、脚夫和穷学生欢迎，俗称“废片”。1930年代，郭朝华、张田政夫妇在长顺街、金河街一带摆摊，选料精、洗得干净、卤得到家，辣椒花椒现炒现拌，附近中小学生放学后常围着摊子吃，有孩子起哄喊“吃夫妻肺片”，名字就这样叫开了。据说因为“废”字不好听，取四川话里同音的“肺”字。1933年，夫妇俩在成都半边桥街开店，店名正式定为“夫妻肺片”。改名的时间另有一说：公私合营后小店并入成都市饮食公司，公司嫌“废片”不雅，改“废”为“肺”并注册了商标。夫妻肺片1995年获“中华老字号”称号，2010年列入四川省级非遗；在美国它常被译作“Mr. and Mrs. Smith”，2017年休斯敦一家川菜馆的夫妻肺片还被美国《GQ》评为“年度开胃菜”（参见“地方菜系”“回锅肉”）。",
  "note": "“废”改“肺”的时间有1933年开店时与公私合营后两说，并列存疑。",
  "src": [S("川报观察：夫妻肺片——既没有夫妻，也没有肺片", "https://cbgc.scol.com.cn/culture/139337"), S("食力foodNEXT（陈华胜）：夫妻肺片名称的由来与公私合营后改名", "https://www.foodnext.net/life/culture/paper/5975593932"), S("澎湃新闻（方志四川）：成都长顺街——夫妻肺片发源地", "https://m.thepaper.cn/baijiahao_15311938"), S("科学出版社期刊：郭朝华、张田政夫妇与“夫妻肺片”得名", "https://www.sciengine.com/doi/pdf/1679C21FA20F4F9DAA25095DB697D6F0"), S("Language Log：Let's have Mr. and Mrs. Smith for lunch", "https://languagelog.ldc.upenn.edu/nll/?p=42301")]},
 {"name": "龟苓膏", "cat": "名菜与小吃", "era": "元明", "year": 1640, "when": "明末清初梧州已十分流行；当代梧州龟苓膏配制技艺列入国家级非遗", "origin": "本土",
  "place": "广西梧州", "lng": 111.28, "lat": 23.48,
  "text": "龟苓膏是岭南的传统药膳，透明黑褐色，略带中草药的苦味，常加蜂蜜、糖水或椰浆吃，两广和东南亚人用它清热祛湿。它和广西梧州关系最深。民间有不少传说：一说源于秦始皇求长生的药方，一说三国时诸葛亮南征到苍梧郡，北方士兵水土不服，当地人献上以乌龟和土茯苓熬制的土方。据梧州市志记载，梧州地处亚热带，气温高、雨量多，人们容易受“热毒”“湿毒”，当地素有用龟苓膏调理的习惯，明末清初已十分流行，苍梧（今梧州）制龟苓膏的店铺已成规模。传统配制技艺可概括为“七步制膏法”——一选、二去、三萃、四炼、五滤、六煮、七定，以龟和茯苓为主，配甘草、白芷、金银花、槐花、栀子、罗汉果、蒲公英和凉粉草。梧州龟苓膏配制技艺已列入国家级非遗。现代工业化方面，梧州双钱公司开创了易拉罐装和塑料碗装龟苓膏，让它从药膳变成随处可买的消暑小食。（参见“凉茶”“六堡茶”）。",
  "note": "秦始皇、诸葛亮等起源说均属传说；年份按“明末清初已流行”示意。",
  "src": [S("环球网（2023）：龟苓膏与梧州龟苓膏配制技艺（梧州市志、七步制膏法）", "https://china.huanqiu.com/article/4NZSpSzSjer"), S("澎湃新闻：百城百艺·舌尖上的非遗——龟苓膏", "https://m.thepaper.cn/newsDetail_forward_14326060"), S("中国报告大厅：双钱龟苓膏品牌介绍（易拉罐装、碗装龟苓膏）", "https://m.chinabgao.com/brand/detail/85b9af43d2cd4641b225f4254e834aa1.html"), S("携程游记：梧州龟苓膏老店与诸葛亮传说", "https://gs.ctrip.com/html5/you/travels/142/3989690.html")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
