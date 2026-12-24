#!/usr/bin/env python3
"""第一百六十七次扩充：驴肉火烧（保定与河间）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "驴肉火烧（保定与河间）", "cat": "名菜与小吃", "era": "清", "year": 1911, "when": "传说清宣统三年御厨回河间开店；2013年“徐水漕河驴肉加工技艺”列入河北省级非遗", "origin": "本土",
  "place": "河北保定徐水漕河、沧州河间", "lng": 115.66, "lat": 39.02,
  "text": "驴肉火烧是冀中平原的代表小吃，俗话说“天上龙肉，地下驴肉”。它分两大流派：保定驴肉火烧发源于古城保定，以北部徐水县漕河一带历史最久，火烧是圆的；河间驴肉火烧是长方形，外皮金黄酥脆、皮薄透光。火烧用未经发酵的“死面”：和好的面擀成薄饼，抹油卷成柱状，揪成剂子，用像木头公章一样的圆木一压成圆饼，在铁板上两面烙到八成熟，再架在叉子上推进炉膛把四周烤熟，趁热劈开夹进熟驴肉。漕河驴肉用老汤大锅炖制，肉熟后不出锅，用热油封顶再闷一夜，让老汤滋味浸透。保定人吃驴肉火烧，还常配肉汤加淀粉熬成的“焖子”和槐茂酱菜、小米粥。2013年，“徐水漕河驴肉加工技艺”列入河北省级非遗；河间的驴肉火烧制作技艺也是河北省级非遗。河间一带流传着唐太宗、乾隆吃驴肉火烧的故事，还说清宣统三年（1911年），宫里一位河间籍御厨回乡开了“万贯”驴肉火烧店，后来一代代传给伙计和徒弟（参见“卤煮火烧与炒肝：北京的“下水”小吃”“黄桥烧饼”）。",
  "note": "唐太宗、乾隆和御厨开店的故事均出自河间当地讲述，属传说；年份按此示意。驴的驯化与饲养见畜牧专题“驴”。",
  "src": [S("中国新闻网（2026）：保定“驴火”是怎样制成的（2013年漕河驴肉加工技艺列入省级非遗）", "https://www.chinanews.com.cn/sh/2026/02-09/10568477.shtml"), S("新华网（2021）：漕河驴肉的炖制与“打火烧”", "https://www.xinhuanet.com/2021-02/12/c_1127095553.htm"), S("中国非物质文化遗产网：河间方形与保定圆形驴肉火烧", "https://www.ihchina.cn/news_1_details/27744.html"), S("北京旅游网（河北省文化产业互联网服务平台）：河间驴肉火烧制作技艺", "https://www.visitbeijing.com.cn/article/47QtWJAl1Oh"), S("保定LocalWiki：驴肉火烧", "https://localwiki.org/baoding/%E9%A9%B4%E8%82%89%E7%81%AB%E7%83%A7")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
