#!/usr/bin/env python3
"""第十一次扩充：江浙与西北名食（每条附出处）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "绍兴黄酒", "cat": "饮品", "era": "宋", "year": 1100, "when": "春秋有记载，北宋成型，明清兴盛", "origin": "本土",
  "place": "浙江绍兴", "lng": 120.58, "lat": 30.0,
  "text": "以糯米为主料、麦曲发酵的黄酒，取鉴湖水冬季酿造。绍兴酿酒文字记载可追溯到春秋战国，技艺“源于春秋、成于北宋、兴于明清”。1915年巴拿马万国博览会上，东浦云集酒坊的“周清酒”为绍兴酒拿到第一枚国际金奖。2006年绍兴黄酒酿制技艺列入第一批国家级非遗；如今绍兴还在尝试黄酒咖啡、黄酒鸡尾酒等新喝法。",
  "src": [S("中国非物质文化遗产网：绍兴黄酒酿制技艺", "https://www.ihchina.cn/project_details/14368.html"),
          S("中国非物质文化遗产网：绍兴黄酒与1915年巴拿马金奖", "https://www.ihchina.cn/news_1_details/10807.html"),
          S("新华网：绍兴黄酒“四味”", "https://www.news.cn/globe/20261124/37fddbbde4a34629826822a88ac37caa/c.html")]},
 {"name": "西湖醋鱼", "cat": "名菜与小吃", "era": "清", "year": 1848, "when": "相传源于南宋，清末楼外楼名菜", "origin": "本土",
  "place": "浙江杭州", "lng": 120.15, "lat": 30.25,
  "text": "草鱼先在清水里饿养去土腥，整条汆熟后浇糖醋芡汁，酸甜鲜嫩，号称有蟹肉味。西湖边的楼外楼创于1848年，1940年代厨师蒋水根改进刀工、火候和调汁，被称为“醋鱼状元”。1956年浙江认定36道杭州名菜，西湖醋鱼居首，其中10道依楼外楼的做法整理。如今它也是网上争议最大的杭帮菜之一。",
  "note": "“宋五嫂”创制的故事是传说，宋嫂鱼羹的记载与醋鱼不是一回事。",
  "src": [S("杭州网：楼外楼的西湖醋鱼与“醋鱼状元”", "https://hznews.hangzhou.com.cn/chengshi/content/2018-07/26/content_7042253_0.htm"),
          S("潮新闻：西湖醋鱼为何争议大仍有流量", "https://tidenews.com.cn/news.html?id=2441687")]},
 {"name": "羊肉泡馍", "cat": "名菜与小吃", "era": "清", "year": 1898, "when": "1898年老孙家创办", "origin": "本土",
  "place": "陕西西安", "lng": 108.94, "lat": 34.26,
  "text": "把烙得半生的“饦饦馍”掰成黄豆大小，浇上久煮的羊肉汤煮透，配糖蒜、辣酱。关中自古看重羊羹；1898年孙广贤、孙万年叔侄开办老孙家，1920年同盛祥在西安竹笆市开业，“同盛祥的饭，易俗社的戏”一度家喻户晓。同盛祥牛羊肉泡馍制作技艺2008年、老孙家羊肉泡馍制作技艺2021年先后列入国家级非遗。",
  "src": [S("中国非物质文化遗产网：老孙家羊肉泡馍制作技艺", "https://www.ihchina.cn/project_details/23792.html"),
          S("中国非物质文化遗产网：同盛祥牛羊肉泡馍制作技艺", "https://www.ihchina.cn/project_details/14653.html"),
          S("新华网：百年同盛祥", "https://www.xinhuanet.com/2021-02/14/c_1127100316.htm")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
