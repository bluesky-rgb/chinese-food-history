#!/usr/bin/env python3
"""第一百三十七次扩充：枇杷、草莓。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "枇杷", "cat": "水果与坚果", "era": "秦汉", "year": -130, "when": "西汉司马相如《上林赋》已提到；宋代莆田已有栽培", "origin": "本土",
  "place": "四川大渡河中下游（栽培枇杷发源地）", "lng": 102.80, "lat": 29.60,
  "text": "枇杷原产中国，四川大渡河中下游被公认为世界栽培枇杷的发源地，大渡河枇杷被认为是栽培枇杷的始祖。它在中国栽种历史悠久：西汉司马相如《上林赋》中有“卢橘夏熟，黄甘橙楱；枇杷橪柿，亭柰厚朴”，可见汉代皇家园林已有枇杷。枇杷之名一般认为源于叶形像乐器琵琶；汉代刘熙《释名》记载的乐器“枇杷”就与果名同字，后来乐器才另写作“琵琶”。苏轼有诗“客来茶罢浑无有，卢橘微黄尚带酸”，据北宋《冷斋夜话》，友人问他卢橘是什么果，他答“枇杷是矣”，并引《上林赋》为证，而《上林赋》里卢橘、枇杷其实是并列的两种果子。英文loquat就来自粤语“卢橘”的读音。宋代莆田已有枇杷栽培，绍熙三年（1192）《莆阳志》记载枇杷别名芦橘、夏季成熟、色黄味酸。枇杷后来传到日本等许多国家，长期在欧洲被叫作“日本欧楂”，被误认为原产日本；1998年莆田籍学者林顺权在《园艺述评》发表论文论证枇杷原产中国，此说逐渐得到学界认可。今天福建莆田、浙江塘栖、苏州东山西山都是著名产区，福州的国家枇杷种质资源圃保存了700多份资源。",
  "src": [S("海峡都市报（福建日报，2023）：原产于中国的枇杷咋成了“日本山楂”", "https://hxdsb.fjdaily.com/pc/att/202303/23/b7269c13-9530-4c84-96e0-8b0b31230691.pdf"), S("海峡都市报（福建日报，2024）：莆田枇杷与国家枇杷种质资源圃", "https://hxdsb.fjdaily.com/pc/att/202405/22/a5284bb3-28a7-4515-86f4-a3e1a4aabd34.pdf"), S("福建日报（中国日报，2021）：枇杷原产我国东南部，因叶似琵琶得名", "https://www.fjdaily.com/app/content/2021-04/17/content_995337.html"), S("Wikipedia: Loquat（loquat一词来自粤语“卢橘”）", "https://en.wikipedia.org/wiki/Loquat"), S("台湾“国科会”报告：四川枇杷产业与塘栖等产区成熟期", "https://report.nat.gov.tw/ReportFront/PageSystem/reportFileDownload/C09802027/001")]},
 {"name": "草莓", "cat": "水果与坚果", "era": "民国", "year": 1915, "when": "1915年引入现代大果草莓；1990年代起大规模发展", "origin": "外来", "from": "欧洲、美洲（现代大果草莓起源于法国）", "route": "海路",
  "place": "辽宁丹东东港（今主要产区之一）", "lng": 124.15, "lat": 39.86,
  "text": "中国本是野生草莓资源大国：沈阳农业大学自1980年起在20多个省区调查收集了958份野生草莓材料，全世界约26个草莓属物种中，中国分布有15个。但今天市场上吃的大果草莓（又叫凤梨草莓）起源于法国，人工栽培的食用品种几乎都是它的后代。中国1915年才引入现代大果草莓，直到1990年代才真正发展起来。如今中国草莓种植面积约14万公顷，年产近400万吨，约占世界种植面积的35%，面积和产量都居世界第一，几乎每个省份都有生产。中国种植的品种大多来自日本和韩国，口味甜而温和，适合本地消费而不太适合出口；红色和心形也契合中国人的喜好，草莓常被包装成精美礼盒送人。日本品种“章姬”1996年由辽宁东港市草莓研究所引入，果软多汁、带奶香，被叫作“奶油草莓”，适合城郊采摘园。",
  "note": "1915年由何人、经何地引入，本轮检索到的资料未有可靠记载，本条不作判断。",
  "src": [S("HortiDaily（2025）：中国草莓起步晚，如今占全球面积35%", "https://hortidaily.com/article/9771227/chinese-strawberry-crop-started-late-but-now-accounts-for-35-of-global-area"), S("国际园艺学会（ISHS）：中国野生草莓资源的调查、分布与分类", "https://ishs.org/ishs-article/1465_9/"), S("FreshPlaza：Chinese strawberry crop started late but now accounts for 35% of global area", "https://www.freshplaza.com/europe/article/9770504/chinese-strawberry-crop-started-late-but-now-accounts-for-35-of-global-area/"), S("哔哩哔哩（TUTU笔记）：草莓种类图鉴（1915年引入、章姬1996年引入东港）", "https://www.bilibili.com/opus/791829589787672665")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
