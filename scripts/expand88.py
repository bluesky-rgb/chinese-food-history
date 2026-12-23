#!/usr/bin/env python3
"""第八十八次扩充（南方的热带作物）：芒果、木薯。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "芒果", "cat": "水果与坚果", "era": "元明", "year": 1511, "when": "海南的文字记载最早见于明正德年间《琼州府志》；20世纪50年代后自主选育品种，大面积种植", "origin": "外来", "from": "印度、东南亚", "route": "南海",
  "place": "海南、广西百色、云南", "lng": 106.62, "lat": 23.90,
  "text": "芒果属起源于亚洲南部和东南部的热带地区，中国广西、云南与越南、缅甸交界一带处在起源带的边缘。印度是最早栽培芒果的国家，佛教徒把它视为圣果；公元前5至前4世纪，芒果随佛教传到东南亚，15—16世纪又被葡萄牙航海家带到欧洲。中国引种芒果有两种说法：一说是玄奘西行取经带回，但芒果果实和种子不耐贮运，直接从印度带回的可能性不大，更可能是归途中从周边国家带回；另一说是分别经海路和滇缅、桂越边境传入。海南的芒果最早见于明代正德年间的《琼州府志》。1950年以后中国自主选育了不少品种，如今主要有贵妃芒、台农1号、金煌芒、桂七芒、象牙芒等。中国芒果种植面积仅次于印度；2021年云南、广西、海南、四川的芒果园面积分别为175.2万、158.4万、99.3万、80.7万亩，海南芒果产值最高。广西百色田东、田阳被授予“芒果之乡”称号，百色芒果年产值超过100亿元。",
  "note": "海南方面的报道称《琼州府志》记载“距今有近400年”，与正德年间（1506—1521年）相差约百年，此处按正德年间计。",
  "src": [S("中国新闻网（东西问·黄国弟）：芒果起源、印度圣果、两种传入说、百色芒果产业", "https://www.chinanews.com.cn/gn/2023/09-05/10072667.shtml"), S("中国热带农业科学院：海南芒果最早见于正德《琼州府志》、主要品种", "https://www.catas.cn/contents/8/242543.html"), S("澎湃新闻（云果产业大脑）：2021年各省芒果园面积与产值", "https://www.thepaper.cn/newsDetail_forward_27704473"), S("国家基因组科学数据中心：芒果主产区与“芒果之乡”", "https://ngdc.cncb.ac.cn/tcod/mango?lang=zh")]},
 {"name": "木薯", "cat": "主食", "era": "清", "year": 1820, "when": "1820年前后从南洋传入广东高州；20世纪60年代向北推广；2005年起中国成为世界最大木薯进口国", "origin": "外来", "from": "南美洲（经东南亚）", "route": "南海",
  "place": "广东高州", "lng": 110.85, "lat": 21.92,
  "text": "木薯原产南美洲亚马孙河流域，在巴西已有4000多年栽培史，与甘薯、马铃薯并称世界三大薯类。1820年前后，木薯从东南亚（南洋）首次传入广东高州，随后引入海南岛，逐渐遍及华南，今以广东、广西、海南种植最多。木薯耐旱、耐瘠、抗病虫，在饥荒年代让很多人填饱了肚子，20世纪60年代大饥荒后还曾大力向北推广。但普通木薯块根含氰化物，加工不当会中毒，“木薯吃多了会醉”“生吃会中毒”的故事在南方流传很广；按通行标准，鲜块根氢氰酸含量低于每千克50毫克的才算可食用品种。1900年中国已出版第一本木薯种植书。进入21世纪，中国热带农业科学院选育出可以生吃、色泽金黄的食用木薯“华南9号”，2011年还编出了收录88种做法的《中国木薯食谱》。不过木薯在中国主要用作工业原料，可生产淀粉、酒精等两千多种产品；国内产量远不够用，2005年以来中国一直是世界最大的木薯进口国，对外依存度超过八成。",
  "src": [S("国家基因组科学数据中心：木薯（南美起源、三大薯类、1820年引种、主产省份）", "https://ngdc.cncb.ac.cn/tcod/cassava?lang=zh"), S("热带作物学报 2023：中国木薯病害研究（1820年前后自东南亚传入高州、最大进口国、依存度81.91%）", "https://castjournals.cast.org.cn/joweb/rdzwxb/EN/PDF/10.3969/j.issn.1000-2561.2023.12.001"), S("Alliance Bioversity–CIAT：Trends and distribution of Chinese cassava production and use, 1820-1984（60年代饥荒后北扩、1900年首本木薯书）", "https://alliancebioversityciat.org/publications-data/trends-and-distribution-chinese-cassava-production-and-use-1820-1984"), S("中国热带农业科学院：《中国木薯食谱》与“华南9号”、木薯中毒记忆", "https://www.catas.cn/contents/8/13372.html"), S("食用木薯加工综述（1820年自南洋传入、可食用品种氢氰酸标准）", "https://www.sciengine.com/doi/pdf/541B39A018F542BF971664954A282766")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
