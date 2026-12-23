#!/usr/bin/env python3
"""第一百零二次扩充（东北）：闯关东与东北“大粮仓”、粘豆包与满族粘饽饽。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "闯关东与东北“大粮仓”", "cat": "主食", "era": "清", "year": 1860, "when": "清前期封禁；咸丰十年（1860）开禁放垦；民国初年移民达到高峰", "origin": "本土",
  "place": "东北（辽宁、吉林、黑龙江）", "lng": 123.43, "lat": 41.80,
  "text": "清初定都北京后，在东北实行了23年（顺治元年至康熙七年）鼓励移民的政策，此后转为封禁，不许关内百姓出关垦荒，但流民仍不断涌入。1860年清廷开禁放垦，关内山东、河北等地农民大规模“闯关东”，东北从人烟稀少之地迅速变成农耕区。1876—1878年的“丁戊奇荒”中，到1877年4月底逃出山东的人已有约300万。进入民国，“闯关东”的规模、数量和集中程度超过其他流民潮，1927年起人数猛增。移民大多来自华北，尤以山东人最多：1929年山东移入东北的人约占当年移民总数的71%，此外是河北、河南人。大规模移民开垦改变了东北的种植结构，为东北成为全国著名的“大粮仓”打下基础。",
  "src": [S("南开大学（白宏钟）：移民与东北近代社会文明的建构（1860—1911），清初鼓励移民23年后转为封禁", "https://www.sinoss.net/uploadfile/2010/1130/6771.pdf"), S("社会科学战线（2026）：东北经济的移民红利——1860年开禁放垦以来的闯关东", "https://ims.sdu.edu.cn/__local/9/8E/26/A07BA9526195F9BE17B6F277F43_E4D24D43_59371.pdf"), S("近代东北移民来源与分布研究：1929年山东移民占71%", "https://ims.sdu.edu.cn/__local/8/0D/8E/7FCEB3478D6D6BD95E0D532E342_FA2B1D5B_6A6B5.pdf?e=.pdf"), S("民国时期东北地区移民研究：移民与东北“大粮仓”", "https://ims.sdu.edu.cn/__local/1/A1/84/CB995C0B63FE615CE44D4FF57F5_4112C225_1AE66F.pdf"), S("民国时期“闯关东”流民潮的特征（1912—1929年流入人数）", "https://ims.sdu.edu.cn/__local/8/8A/1B/E0534541B725B753EF83705C5E6_08245F19_318AA.pdf?e=.pdf"), S("网易：丁戊奇荒中的山东与闯关东（1877年4月底逃出山东者约300万）", "https://c.m.163.com/news/a/L5U3CTGA0552OWBV.html")]},
 {"name": "粘豆包与满族“粘饽饽”", "cat": "主食", "era": "清", "year": 1700, "when": "满族及其先人的传统粘食，起源年代无确切记载", "origin": "本土",
  "place": "东北（黑龙江阿城亚沟等地）", "lng": 127.0, "lat": 45.55,
  "text": "满族人大多爱吃“粘”食，用大黄米、小黄米这类黏米磨面做成的豆包、凉糕、切糕等统称“粘饽饽”。粘豆包用黄米面包上红豆或芸豆馅，垫上玉米叶或苏子叶上屉蒸。东北传统上在初冬一次包好过冬的豆包，蒸熟后放到屋外冻一夜，冻硬后不散，吃时再在锅里热透，所以过去只在冬天能吃到，“腊月到，蒸豆包”也成了年味的一部分。黄米（糜子）耐旱、成熟期短，在黑龙江是秋收最早的作物；计划经济年代，淘米蒸豆包是改善生活的标志，生产队农忙时也会集体淘米蒸年糕犒劳社员。苏子叶包的粘食俗称“粘耗子”，是季节性的满族小吃。如今粘豆包一年四季都能买到，还有用江米、粘玉米做的品种。",
  "note": "康熙巡猎时爱吃粘豆包、粘豆包随八旗征战等说法属民间传说；称粘豆包是女真人传统食品，也多出自地方宣传。",
  "src": [S("澎湃新闻（吉林）：满族传承久远的十大美食（粘饽饽、粘豆包、苏子叶饽饽）", "https://m.thepaper.cn/newsDetail_forward_18997384"), S("买购网：粘豆包做法与初冬冻存的传统", "https://m.maigoo.com/citiao/279396.html"), S("买购网：亚沟粘豆包（黄米早熟、计划经济年代蒸豆包与年糕）", "https://m.maigoo.com/citiao/159290.html"), S("中国新闻网（2026-10-13）：一屉粘豆包 糯香存久远（康熙传说）", "https://www.chinanews.com.cn/txy/2026/10-13/10713842.shtml")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
