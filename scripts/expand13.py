#!/usr/bin/env python3
"""第十三次扩充：山西与湖南名食（每条附出处）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "山西老陈醋", "cat": "调味", "era": "元明", "year": 1368, "when": "明洪武元年（1368）美和居创熏醅法", "origin": "本土",
  "place": "山西太原、清徐", "lng": 112.55, "lat": 37.75,
  "text": "以高粱为主料，经“蒸、酵、熏、淋、陈”酿成。相传明洪武元年太原醋坊“美和居”创出熏蒸醋醅的工艺，白醋由此变成色深味厚的黑醋，又用“夏伏晒、冬捞冰”的办法让醋在陈放中浓缩。传统工艺有80多道工序，从选料到成醋至少400多天。明清时山西醋随晋商走遍各地；美和居、清徐两项老陈醋酿制技艺都列入国家级非遗。如今山西食醋年产80多万吨，约占全国两成。",
  "src": [S("中国非物质文化遗产网：老陈醋酿制技艺（美和居）", "https://www.ihchina.cn/project_details/14370.html"),
          S("新华网：山西老陈醋的“蒸酵熏淋陈”", "https://xinhuanet.com/food/20210702/C96FE39070200001DA4E9F90127014CF/c.html"),
          S("中新社：山西老陈醋与晋商", "https://www.chinanews.com.cn/sh/2022/07-05/9795707.shtml")]},
 {"name": "刀削面", "cat": "主食", "era": "元明", "year": 1300, "when": "相传元代，明清随晋商远播", "origin": "本土",
  "place": "山西太原", "lng": 112.55, "lat": 37.87,
  "text": "师傅一手托着硬面团，一手拿弧形削刀，把面一片片削进沸水，“刀不离面、面不离刀”，熟练的一分钟能削二百刀。面叶中间厚、两边薄，外滑内筋，浇肉臊子或番茄鸡蛋卤吃。山西号称“中国面食之乡”，有四百多种面食，刀削面是名气最大的一种。",
  "note": "“元代禁止民间用刀，一家只许用一把，于是用薄铁片削面”是流行说法，没有可靠史料证实；年份只用于在时间轴上排序。",
  "src": [S("中国非物质文化遗产网：山西面食与刀削面", "https://www.ihchina.cn/project_details/26101.html"),
          S("中国非物质文化遗产网：元代“限刀”与山西刀削面的说法", "https://www.ihchina.cn/news_1_details/26408.html")]},
 {"name": "长沙臭豆腐", "cat": "名菜与小吃", "era": "清", "year": 1908, "when": "清同治年间湘阴，1908年进火宫殿", "origin": "本土",
  "place": "湖南长沙", "lng": 112.98, "lat": 28.19,
  "text": "清同治年间，湘阴一户姜姓人家做的酱干放久发黑发臭，用茶油一炸反而奇香。1908年姜家后人姜炳坤到长沙火宫殿庙坪摆摊卖臭豆腐，名气越来越大。卤水用鲜冬笋、香菇、紫苏、浏阳豆豉在冬天熬制，加曲酒后经年发酵；白豆腐泡卤2到6小时，用茶油炸到外黑焦脆、里面嫩白，浇辣椒蒜汁。2021年火宫殿臭豆腐制作技艺列入国家级非遗。",
  "src": [S("中国非物质文化遗产网：火宫殿臭豆腐制作技艺", "https://www.ihchina.cn/art/detail/id/23593.html"),
          S("中新社：长沙臭豆腐，五味之外逐臭品香", "https://www.chinanews.com.cn/cul/2022/09-06/9845764.shtml")]},
 {"name": "剁椒鱼头", "cat": "名菜与小吃", "era": "改革开放以来", "year": 1985, "when": "1980年代随湘菜出湘走红", "origin": "本土",
  "place": "湖南湘潭、长沙", "lng": 112.94, "lat": 27.83,
  "text": "用鳙鱼（胖头鱼）头劈开，铺满坛子里发酵过的剁辣椒，下垫姜葱，大火蒸十来分钟，出锅浇热油。湖南河湖密布，淡水鱼产量常年居全国前列。有专家认为这道菜真正兴起是在1980年代湘菜走出湖南时，厨师加大剁椒用量改良了传统蒸鱼头；2018年入选“湖南十大经典名菜”，2023年剁椒鱼头制作技艺列入湖南省级非遗。",
  "note": "流传最广的是“清代文人黄宗宪避文字狱借住农家，主人用剁椒蒸鱼头招待”的故事，此人史籍难考，属民间传说。",
  "src": [S("湖南日报新媒体：剁椒鱼头起源众说，1980年代兴起", "https://m.voc.com.cn/xhn/news/202606/32892935.html"),
          S("湖南日报新媒体：湘味里的非遗——剁椒鱼头", "https://m.voc.com.cn/xhn/news/202502/28036487.html"),
          S("新京报：剁椒鱼头上桌", "https://www.bjnews.com.cn/detail/1738217980168918.html")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
