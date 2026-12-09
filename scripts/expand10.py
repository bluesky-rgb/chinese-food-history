#!/usr/bin/env python3
"""第十次扩充：东北、海南、西藏饮食（每条附出处）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "杀猪菜", "cat": "名菜与小吃", "era": "清", "year": 1850, "when": "清代以来东北腊月年俗", "origin": "本土",
  "place": "黑龙江哈尔滨双城", "lng": 126.31, "lat": 45.38,
  "text": "东北进了腊月家家“宰年猪”，把五花白肉煮过切片，和自家腌的酸菜、现灌的血肠一起大锅炖，请亲友邻里来吃，叫杀猪菜。过去这几乎是农家一冬的肉食，能杀年猪请客说明日子过得红火；改革开放后，杀猪菜从年关大餐变成冬天常吃的家常菜。",
  "note": "双城一带有说法称它源于清代满族地主秋收后请雇工吃“酸菜白肉”，属民间口述；年份只用于在时间轴上排序。",
  "src": [S("新华社：东北“杀猪菜”里的年味", "https://china.huanqiu.com/article/9CaKrnJTLqb"),
          S("环球网：细数老东北的年味儿", "https://china.huanqiu.com/article/9CaKrnJTjn1")]},
 {"name": "锅包肉", "cat": "名菜与小吃", "era": "清", "year": 1907, "when": "1907年前后", "origin": "本土",
  "place": "黑龙江哈尔滨", "lng": 126.63, "lat": 45.75,
  "text": "流行最广的说法是：1907年郑兴文到新设的哈尔滨关道（道台府）当官厨，衙门常要接待俄国客人，他把咸鲜的焦炒肉片改成酸甜口，叫“锅爆肉”，后来读成“锅包肉”。里脊切片挂糊两次炸，再用糖醋汁快速翻炒，外酥里嫩。辽宁的做法加番茄酱，和哈尔滨的老式白汁不同。",
  "note": "起源有多种说法：黑龙江另有王福来所创之说，辽宁则有沈阳厨师王善才、周富根改良之说。",
  "src": [S("北京晚报（中国作家网）：锅包肉的东北往事", "https://www.chinawriter.com.cn/n1/2024/0711/c442005-40275731.html"),
          S("澎湃新闻：吉林论证锅包肉起源", "https://m.thepaper.cn/newsDetail_forward_27694382")]},
 {"name": "风干牦牛肉", "cat": "肉食与水产", "era": "改革开放以来", "year": 1985, "when": "藏区传统冬季吃法", "origin": "本土",
  "place": "西藏拉萨、那曲", "lng": 91.13, "lat": 29.65,
  "text": "入冬后藏族人家把牦牛肉切成10到15厘米长的条，撒上盐、花椒、辣椒粉，挂在阴凉通风处。高原低温、低气压、风大，肉里的冰直接升华，等于天然冻干，吃起来酥脆，还能长期保存。风干肉是藏家待客的传统食品，也是常见的礼物。",
  "note": "起源年代没有文献记载，年份只用于在时间轴上排序。",
  "src": [S("China Daily：Winter in Tibet is the time for making meat jerky", "https://www.chinadaily.com.cn/a/201801/05/WS5a4f54d9a31008cf16da55cc.html"),
          S("肉类研究2019：牦牛肉干的传统与现代加工", "https://www.sciengine.com/doi/pdfView/ABA6D43CEAB24EF4BA95523BD2D933B6")]},
 {"name": "文昌鸡", "cat": "肉食与水产", "era": "改革开放以来", "year": 2004, "when": "清代已成名，2004年起获地理标志保护", "origin": "本土",
  "place": "海南文昌", "lng": 110.75, "lat": 19.61,
  "text": "海南有“无鸡不成宴”的说法。文昌鸡个头小、脚胫细短、皮薄骨酥，在林下半放养，出栏前再圈养催肥。最传统的吃法是白切：整鸡在将沸未沸的水里浸熟，保持鲜嫩，蘸姜蒜酱吃，居海南“四大名菜”之首。2004年起陆续获得国家地理标志产品保护、地理标志证明商标，并列入海南省级非遗。",
  "note": "“400多年养殖历史”“榕树籽喂养”等说法流传很广，但没有找到文献依据。",
  "src": [S("团体标准编制说明：“海南鲜品”文昌鸡", "https://www.ttbz.org.cn/upload/file/20260310/6390875456513049796949826.pdf"),
          S("Wikipedia：Wenchang chicken", "https://en.wikipedia-on-ipfs.org/wiki/Wenchang_chicken")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
