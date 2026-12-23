#!/usr/bin/env python3
"""第九十八次扩充（抗战大后方）：西南联大的“八宝饭”；爱国卫生运动与“除四害”。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "西南联大的“八宝饭”", "cat": "主食", "era": "民国", "year": 1940, "when": "西南联大在昆明办学8年间；1940年11月教授联名呼吁改善待遇", "origin": "本土",
  "place": "云南昆明", "lng": 102.70, "lat": 25.06,
  "text": "全面抗战爆发后，北大、清华、南开南迁，最终在昆明组成西南联合大学。师生住的是土墙泥地茅草顶的房子，吃的是混着稗子、麸皮、石子甚至老鼠屎的糙米饭，被戏称为“八宝饭”，学生常常饿肚子。昆明本不富庶，外来人口又多，米价一直居高不下，所谓“公米”有价无米。1940年11月，联大54位教授联名呼吁改善待遇，说教师先用积蓄贴补，再靠典当度日，如今典当已尽，物价还在涨。到1943年下半年，昆明物价涨到抗战初期的404倍，联大教职员薪金却只是原来的10.6倍。教授们各想办法：闻一多刻图章挣钱，梅贻琦、潘光旦、袁复礼三位教授的夫人自制上海点心“定胜糕”上街去卖，许多师生到中学兼课；有学生回忆，在中学兼职挣了工资、自己买饭，才算能吃饱一点。",
  "src": [S("中国日报网（光明日报）：西南联大师生吃混杂稗子、麸皮、石子的“八宝饭”", "https://cn.chinadaily.com.cn/a/202307/09/WS64aa4026a310ba94c5615790.html"), S("清华大学新闻网：西南联大建校70周年——公米有价无米、54位教授呼吁、物价404倍、定胜糕", "https://www.tsinghua.edu.cn/info/1905/75365.htm"), S("爱思想：联大学生到中学兼课才能吃饱", "https://www.aisixiang.com/data/100014.html")]},
 {"name": "爱国卫生运动与“除四害”", "cat": "器具与习惯", "era": "计划经济时期", "year": 1952, "when": "1952年发起；1958年2月中共中央、国务院发出《关于除四害讲卫生的指示》", "origin": "本土",
  "place": "全国（上海等地）", "lng": 121.47, "lat": 31.23,
  "text": "1952年朝鲜战争期间，中国政府指控美军在朝鲜和中国东北等地投放带菌昆虫，3月成立中央防疫委员会，发动群众灭蝇、灭蚊、灭鼠、清理环境，并在年底改称中央爱国卫生运动委员会，这场群众性卫生运动从此叫“爱国卫生运动”。它深入到吃饭这件日常小事：志愿军的个人卫生条约里就有“我保证饭前烫碗、筷和洗手”。1958年2月，中共中央、国务院发出《关于除四害讲卫生的指示》，要求在10年或更短时间内消灭苍蝇、蚊子、老鼠、麻雀；运动起初为了减少疾病、提高粮食产量，后来成了必须完成的政治任务，各地层层加码，上海一度提出一年内消灭“七害”，变成室内外洁、厨房洁、厕所洁的“三洁”城市。后来麻雀被臭虫代替，臭虫又换成蟑螂。自1989年起每年4月为“爱国卫生月”，此后又陆续开展卫生城镇创建、厕所革命等工作。",
  "note": "关于美军在朝鲜战争中使用细菌武器的指控，美国政府当时一再否认；研究者莱滕伯格（Leitenberg）等依据1998年公开的苏联档案认为指控系捏造，也有学者（如Endicott、Hagerman）持相反看法。",
  "src": [S("中国共产党新闻网（解放日报）：爱国卫生运动的起源与“饭前烫碗筷”条约", "https://cpc.people.com.cn/n1/2022/1005/c443712-32539626.html"), S("澎湃新闻：10张老画报看爱国卫生运动（1952年更名、1958年除四害指示、四害的变化）", "https://m.thepaper.cn/newsDetail_forward_26966390"), S("澎湃新闻：说说60年前的“除四害”运动", "https://m.thepaper.cn/newsDetail_forward_7914407"), S("网易新闻：上海“七无”“三洁”城市目标与层层加码", "https://c.m.163.com/news/a/L2ME7B4605567CQC.html"), S("人民政协网：自1989年起每年4月为爱国卫生月", "https://www.rmzxw.com.cn/c/2020-04-08/2552034.shtml"), S("chineseposters.net：Patriotic Health Campaign (1952)", "https://chineseposters.net/themes/patriotic-health-campaign"), S("威尔逊中心数字档案：朝鲜战争细菌战指控（美方否认、苏联档案）", "https://digitalarchive.wilsoncenter.org/topics/korean-war-biological-warfare-allegations"), S("约克大学（Endicott、Hagerman）：United States Biological Warfare during the Korean War", "https://www.yorku.ca/sendicot/ReplytoColCrane.htm")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
