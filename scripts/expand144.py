#!/usr/bin/env python3
"""第一百四十四次扩充：四季豆（菜豆）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "四季豆（菜豆）", "cat": "蔬菜", "era": "元明", "year": 1578, "when": "16世纪传入；首见于李时珍《本草纲目》；清康熙以后由云贵向全国推广", "origin": "外来", "from": "中南美洲", "route": "南海",
  "place": "云贵高原", "lng": 103.0, "lat": 25.5,
  "text": "四季豆植物学上叫菜豆，又有芸豆、敏豆、粉豆等叫法，原产墨西哥南部和中美洲一带（苏联学者瓦维洛夫1935年推定），今天是产量仅次于大豆的世界性豆类蔬菜。中国古代没有菜豆的记载。据南京农业大学冯竹清、王思明的研究，地理大发现以后，欧洲人把它带到世界各地；16至18世纪，在殖民与海上贸易中，四季豆先从美洲传到东南亚，再传入中国东南沿海和西南边疆。有意思的是，它在东南沿海没有发展起来，反而在云贵高原扎下了根：清康熙以后，四季豆以云贵为中心向全国推广，到清末已传到东北，大致呈现由西南向东北传播的路线。民国以后，随着近代作物育种的发展，四季豆进一步推广，成了各地的家常蔬菜；各地五花八门的叫法和因地制宜的种法，正是它“本土化”的体现。台湾则迟至1905年才由日本引入蔓性菜豆（参见“辣椒（番椒）”“南瓜”“豌豆与蚕豆”）。",
  "note": "菜豆传入中国的时间有不同说法：有综述称15世纪已从美洲直接引入，但多数研究认为在16世纪以后，首见于《本草纲目》。本条年份仅为示意。",
  "src": [S("海交史研究（2023）：冯竹清、王思明《四季豆在中国的传入、传播与本土化发展》", "https://search.napstic.cn/literature/periodical/010hjsyj202303010"), S("台中市教育局食农教育资源：菜豆（原产地、首见于《本草纲目》、1905年引入台湾）", "https://tc.edu.tw/cms-file/61f20be537fb8c0c4c3470cf.pdf"), S("植物遗传资源学报（2007）：普通菜豆种质资源遗传多样性研究进展（15世纪引入之说）", "https://data.zhenzhi.com/details/1/576887241")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
