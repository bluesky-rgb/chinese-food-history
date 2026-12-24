#!/usr/bin/env python3
"""第一百五十三次扩充：黄桥烧饼。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "黄桥烧饼", "cat": "名菜与小吃", "era": "民国", "year": 1940, "when": "1940年10月黄桥战役期间名声大噪", "origin": "本土",
  "place": "江苏泰兴黄桥镇", "lng": 120.25, "lat": 32.26,
  "text": "烧饼的源头可追溯到汉代从西域传入的胡麻和胡饼，到北魏已有用芝麻制作的烧饼（参见“胡饼”）。江苏泰兴黄桥镇的烧饼出名，与1940年10月新四军与国民党韩德勤部之间的黄桥战役有关：据当地纪念馆资料，战役期间黄桥镇13家磨坊、66家烧饼店日夜赶制烧饼，百姓冒着炮火把烧饼送上前线，新四军战地服务团的李增援据此写下《黄桥烧饼歌》，由章枚谱曲，“黄桥烧饼黄又黄”传唱一时，黄桥烧饼由此名扬各地。当年送上前线的烧饼其实很简单，只是用酒酵发面、在草炉上烘烤的面饼，没有馅；今天的黄桥烧饼巴掌大小，外层裹满去皮的白芝麻，用中筋面粉、猪油、花生油起酥，分咸甜两种口味，咸馅有葱油、肉松、火腿、虾米等，烤成“蟹壳黄”色，外酥里软。如今它获得过“中华名小吃”等称号，成了黄桥古镇的名片。",
  "note": "黄桥战役是抗战期间国共双方在苏北的一次冲突，各方对其评价不同；本条只记述与烧饼相关的史实。",
  "src": [S("扬子晚报（2025）：《黄桥烧饼歌》诞生记（新四军黄桥战役纪念馆资料）", "https://www.yzwb.net/news/wl/202506/t20250620_224566.html"), S("扬州大学学报（2018）：邵万宽《胡饼、烧饼、黄桥烧饼新探》", "https://lyxy.yzu.edu.cn/__local/9/34/2C/819D2AC63C7EA78363F4EADBCA0_1A6AAE8C_302EB.pdf?e=.pdf"), S("泰州市政府（中国日报地方频道，2022）：Huangqiao shaobing", "https://regional.chinadaily.com.cn/jiangsu/taizhou/taixing/2022-12/21/c_837678.htm"), S("买购网：黄桥烧饼今昔做法对比", "https://m.maigoo.com/citiao/187983.html")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
