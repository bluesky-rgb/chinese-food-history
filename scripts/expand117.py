#!/usr/bin/env python3
"""第一百一十七次扩充：红曲（古田红曲与永春老醋）、佛山海天与广式豉油。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "红曲：古田红曲与永春老醋", "cat": "调味", "era": "隋唐", "year": 740, "when": "福建古田红曲可考始于唐开元二十八年（740）之前；明代制法成熟", "origin": "本土",
  "place": "福建古田、永春", "lng": 118.75, "lat": 26.58,
  "text": "红曲是把红曲霉接种在蒸熟摊凉的大米上发酵而成的，米粒呈红紫色，古称丹曲。关于红曲的起源有多种说法，有研究依据新发现的史料否定了“唐以前已有红曲”的说法，认为福建古田的红曲可考始于唐开元二十八年（740年）之前，是目前可查证的最早记载，并推断古田是红曲发源地。历代红曲主产于福建、江西、浙江，以粳米、籼米为原料，经浸米、蒸饭、拌曲母、发酵、干燥等工序制成，到明代工艺已经成熟并沿用至今；宋应星《天工开物》说它“供用岐黄者神其名，而坚固食羞者丹其色”，既入药，也能给食物上色防腐。红曲最早用于酿酒，福建连江元红酒、台湾红露酒都用它；也用来做红腐乳、红糟肉、红烧肉的着色。福建永春老醋就是红曲醋的代表：以优质糯米、红曲、芝麻等为原料，陈酿三年以上，色泽棕黑、酸中带甘、久藏不腐，与山西老陈醋、镇江香醋、四川保宁醋并称“四大名醋”，2009年获地理标志产品保护；当地名菜有老醋猪脚、老醋鲫鱼、香酥醋肉。",
  "note": "也有人引三国王粲《七释》“瓜州红曲”论红曲更早，该研究认为证据不足；永春老醋“始于北宋初年”“曾为贡品”等说法多见于宣传材料，难以核实。",
  "src": [S("中草药（2017）：红曲起源再研考——古田红曲始于开元二十八年之前", "https://www.tiprpress.com/zcy/article/abstract/20171332"), S("中国药学杂志（2024）：红曲的本草考证——产地、原料、制法与《天工开物》", "https://castjournals.cast.org.cn/joweb/zgyxzz/EN/PDF/10.11669/cpj.2024.21.013"), S("澎湃新闻：红曲霉与红曲酒、红腐乳、永春红曲醋、王粲《七释》", "https://m.thepaper.cn/baijiahao_9707458"), S("买购网：永春老醋——糯米红曲芝麻、陈酿三年以上、2009年地理标志保护", "https://www.maigoo.com/citiao/50415.html"), S("携程游记：永春老醋与老醋猪脚等名菜", "https://you.ctrip.com/travels/2661/3998407.html")]},
 {"name": "佛山海天与广式豉油", "cat": "调味", "era": "计划经济时期", "year": 1955, "when": "1955年佛山25家古酱园合并重组；2014年上市；2025年高明工厂入选“灯塔工厂”", "origin": "本土",
  "place": "广东佛山", "lng": 113.12, "lat": 23.02,
  "text": "广东人把酱油叫“豉油”。传统豉油要经过蒸煮原料、制曲、发酵、压榨、调煮等工序，靠日晒发酵，一般需要三到六个月，时间越长味越浓；按提取先后与工艺分为头抽、生抽、老抽等，头抽最香浓。佛山是岭南酱园集中之地。1955年，佛山25家古酱园合并重组，成立了“海天酱油厂”，1994年转制，2014年在上交所上市。海天如今是世界最大的酱油生产商，2020年在国内酱油市场的占有率约17.7%，年产值超过两百亿元，产品除酱油外还有蚝油、酱、醋、料酒等。它的生产基地有面积60万平方米的天然晒池和数十米高的不锈钢发酵罐，2025年高明工厂入选“灯塔工厂”，是酱油酿造行业唯一上榜的企业，从选豆到灌装都用上了人工智能（参见“酱油”）。",
  "note": "海天自述的渊源说法不一：有溯源至明万历年间佛山“茂隆酱园”的，有称可追溯到清乾隆年间的，英文资料则称17世纪；均出自企业或转述。",
  "src": [S("21世纪经济报道（2025）：酱油界的灯塔工厂——1955年佛山25家古酱园合并、晒池与AI", "https://www.sfccn.com/2025/4-3/2MMDE0NzBfMjAyMDU2Mw.html"), S("Wikipedia：Foshan Haitian Flavouring & Food Co（世界最大酱油生产商）", "https://en.wikipedia.org/wiki/Foshan_Haitian_Flavouring_%26_Food_Co"), S("买购网：海天酱油——2020年市场占有率17.7%", "https://m.maigoo.com/product/specs_23021.html"), S("CNPP：海天1994年转制、2014年上市", "https://www.cnpp.cn/focus/3515527.html"), S("中国证券报（2026）：海天溯源明万历茂隆酱园与高明灯塔工厂", "https://www.cs.com.cn/ssgs/01/2026/09/16/detail_2026091610039471.html"), S("星岛：解构中式豉油——悦和酱园的传统酿制与头抽", "https://www.stheadline.com/zh-hans/food/3522190/%E8%A7%A3%E6%9E%848%E6%AC%BE%E4%B8%AD%E5%BC%8F%E8%B1%89%E6%B2%B9%E9%A3%8E%E5%91%B3%E7%89%B9%E7%82%B9-%E4%B8%A5%E9%80%89%E6%9C%AC%E5%9C%B0%E5%8F%A4%E6%B3%95%E5%A4%B4%E6%8A%BD-1%E6%AC%BE%E6%9C%80%E5%A4%B9%E7%85%B2%E4%BB%94%E9%A5%AD%E9%A3%9F%E6%9D%90%E7%9F%A5%E8%AF%86")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
