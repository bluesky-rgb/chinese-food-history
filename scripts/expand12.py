#!/usr/bin/env python3
"""第十二次扩充：武汉热干面、天津煎饼馃子（每条附出处）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "热干面", "cat": "主食", "era": "民国", "year": 1930, "when": "1920—30年代汉口", "origin": "本土",
  "place": "湖北武汉", "lng": 114.27, "lat": 30.59,
  "text": "武汉夏天长而闷热，面条里加碱防馊。碱面先煮到八成熟，捞出拌油、摊开扇凉，吃时在沸水里烫几秒，浇芝麻酱、酱油，加萝卜丁、酸豆角、葱花。1928年蔡林记在汉口满春路开张；1950年蔡明纬办营业执照时在经营项目栏写下“热干面”三字，此前叫“麻酱面”“把子面”。热干面制作技艺列入湖北省级非遗，是武汉人“过早”的头一样。",
  "note": "另一流行说法是1930年代初汉口长堤街小贩李包把剩面拌麻油晾凉、烫后出售，随口叫出“热干面”，属民间传说。",
  "src": [S("新华社：热干面，鱼米之乡“搞”了一碗大名鼎鼎的面", "https://www.chinanews.com/sh/2020/07-15/9239079.shtml"),
          S("中国非物质文化遗产网：蔡林记与武汉老字号", "https://www.ihchina.cn/news2_details/21022.html"),
          S("搜狐：蔡汉文谈“热干面”名称由来", "https://www.sohu.com/a/163867170_355684")]},
 {"name": "煎饼馃子", "cat": "名菜与小吃", "era": "清", "year": 1890, "when": "清末天津码头", "origin": "本土",
  "place": "天津", "lng": 117.2, "lat": 39.13,
  "text": "天津因漕运而兴，山东的煎饼和南来的油条经运河在码头相遇：用纯绿豆面（或掺小米面）摊成薄饼，磕上鸡蛋，裹进馃子（油条）或薄脆“馃箅儿”，抹甜面酱、腐乳、辣酱，热量足、单手能吃，适合扛活的码头工人。2017年煎饼馃子制作技艺列入天津市级非遗，2018年出台技术规范，要求饼径38到45厘米、必须用绿豆面。",
  "note": "起源年代说法不一，有“明代山东移民带来”“清光绪年间已有煎饼挑子”等说法，都缺少原始文献；年份只用于在时间轴上排序。",
  "src": [S("新华网：从“倍儿耐吃”到“精神食粮”——天津煎饼馃子", "https://www.xinhuanet.com/photo/20250627/50578083fd6d4c60a12d0028eacd67bd/c.html?page=2"),
          S("中新社：天津煎饼馃子，豆粉“画”饼落蛋香", "https://www.chinanews.com.cn/sh/2023/01-03/9926365.shtml")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
