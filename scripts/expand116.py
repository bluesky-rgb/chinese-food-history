#!/usr/bin/env python3
"""第一百一十六次扩充（醋）：镇江香醋与恒顺、阆中保宁醋。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "镇江香醋与恒顺", "cat": "调味", "era": "清", "year": 1840, "when": "道光二十年（1840）朱恒顺糟坊开设；1909年开始少量出口；1915年获巴拿马万国博览会金奖", "origin": "本土",
  "place": "江苏镇江", "lng": 119.45, "lat": 32.20,
  "text": "镇江香醋是以米为原料的黑醋（乌醋），“香”字说明它比别处的醋多一种独特的香气，讲究“酸而不涩、香而微甜、色浓味鲜、愈存愈醇”，而且存放越久越香，有“香醋摆不坏”之说。镇江香醋的产业基础来自恒顺：1840年，丹徒西彪村人朱兆怀在镇江西门外开设朱恒顺糟坊（糟淋坊），成为镇江第一家知名醋坊；1909年镇江香醋开始少量出口；1915年恒顺产品在巴拿马万国博览会获金奖，一举成名，年产醋110吨，稳坐镇江酱醋业头把交椅。新中国成立后，恒顺酱醋厂是镇江第一个完成公私合营的企业；1979年商业部拨款建设年产2000吨的香醋生产大楼，1981年投产后缓解了多年供不应求。镇江香醋酿制有制酒、制醅、淋醋等40多道工序，恒顺的“固态分层发酵技艺”被列入首批国家级非物质文化遗产名录。镇江人吃肴肉、汤包、蒸饺、锅盖面都要蘸醋，吃大闸蟹也用加姜丝的香醋。今天恒顺年产食醋30多万吨，是世界最大的谷物酿造食醋企业之一（参见“醋”“山西老陈醋”）。",
  "note": "镇江醋“已有1400多年历史”等说法多出自宣传；黑塔造醋属传说。",
  "src": [S("人民网《民生周刊》（2019）：恒顺——1840年朱兆怀开设朱恒顺糟坊、公私合营、1981年生产大楼", "https://paper.people.com.cn/mszk/html/2019-01/21/content_1907042.htm"), S("界面新闻：1915年巴拿马博览会金奖与年产110吨", "https://www.jiemian.com/article/10887767.html"), S("买购网：镇江香醋——1909年开始出口、“香醋摆不坏”、配肴肉汤包与蟹", "https://m.maigoo.com/citiao/49845.html"), S("国家税务总局江苏省税务局（金山网）：恒顺年产30多万吨", "https://jiangsu.chinatax.gov.cn/art/2019/9/30/art_8955_269601.html"), S("扬子晚报（2025）：恒顺固态分层发酵技艺入选首批国家级非遗", "https://www.yzwb.net/news/jiangsu/202511/t20251130_295199.html"), S("Wikiwand：Zhenjiang vinegar（黑塔传说）", "https://extension.wikiwand.com/en/Zhenjiang_Vinegar")]},
 {"name": "阆中保宁醋", "cat": "调味", "era": "民国", "year": 1915, "when": "相传始于五代；1915年获巴拿马太平洋万国博览会奖；1954年建保宁醋厂；2021年传统酿造工艺入选国家级非遗扩展项目", "origin": "本土",
  "place": "四川阆中（古称保宁）", "lng": 106.00, "lat": 31.56,
  "text": "保宁醋因产于四川阆中（古称保宁府）而得名，与山西老陈醋、镇江香醋、福建永春老醋并称“四大名醋”，四家各据华北、华东、华南、西南。它是四川麸醋的代表：以当地盛产的优质麸皮为主料，加入砂仁、山楂、当归、乌梅等约20味食药同源的中药材制曲，经制曲、发酵、淋醋、调配、熬制、过滤、陈酿等42道工序酿成，色泽红棕、酸味柔和、醇香回甜，被称为“四大名醋中唯一的药醋”。阆中地下水丰富，传统上取城内观音寺“松华井”的井水酿醋。当地民众多以酿醋为生，技艺在家族中世代相传；1915年保宁醋在巴拿马太平洋万国博览会上获奖；1954年建立保宁醋厂，改为师徒和群体传承。2021年，“保宁醋传统酿造工艺”作为扩展项目入选第五批国家级非物质文化遗产代表性项目名录。",
  "note": "保宁醋起源年代说法不一：企业宣传称始于五代后唐长兴年间（宣传材料写作936年），国家级非遗名录介绍则称其传统工艺“已有百年历史”。",
  "src": [S("中国非物质文化遗产网：保宁醋传统酿造工艺（2021年第五批扩展项目）", "https://www.ihchina.cn/Article/Index/detail?id=23748"), S("川观新闻：保宁醋——四大名醋中唯一的药醋、四川麸醋的鼻祖", "https://cbgc.scol.com.cn/news/414696"), S("买购网：保宁醋——中药制曲、松华井水、1915年巴拿马博览会获奖", "https://m.maigoo.com/citiao/237966.html"), S("界面新闻：“四大名醋”与各自的主要市场", "https://www.jiemian.com/article/7081993.html"), S("现代食品科技（2018）：保宁醋醋曲中的乳酸菌研究", "https://xdspkj.ijournals.cn/xdspkj/article/pdf/20180327")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
