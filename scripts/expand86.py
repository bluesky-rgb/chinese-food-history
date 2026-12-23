#!/usr/bin/env python3
"""第八十六次扩充（南宋的两部食物专谱）：韩彦直《橘录》、陈仁玉《菌谱》。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "韩彦直《橘录》", "cat": "水果与坚果", "era": "宋", "year": 1178, "when": "南宋，温州知州韩彦直撰，距今800多年", "origin": "本土",
  "place": "浙江温州", "lng": 120.70, "lat": 28.00,
  "text": "柑橘在中国种植极早：屈原有《橘颂》，汉代巴郡、蜀郡、交趾都设“橘官”专管贡橘，《史记》说在蜀、汉、江陵种上千棵橘树，收益抵得上千户侯。唐代温州、台州的柑橘已成贡品，宋代更有“永嘉之柑为天下冠”的名声，苏轼写过“三寸黄柑擘永嘉”。南宋温州知州韩彦直写成《橘录》，是世界现存最早的柑橘专著。书中把温州所产分为柑八种、橘十四种、橙类五种，共二十七种，认为乳柑最好，温州人称之为“真柑”，意思是别的都像假柑；温州四县都种，以平阳泥山所产最佳。书中还按始栽、培植、去病、浇灌等环节记录了栽培方法。温州的柑花还被用来蒸馏“柑花香露”，宋人张世南《游宦纪闻》记下了用锡甑分层蒸花取香的方法。今天温州瓯柑仍是国家地理标志保护产品。",
  "note": "《橘录》成书年份一般定为南宋淳熙五年（1178年），此处取通行说法。",
  "src": [S("扬子晚报：苏东坡笔下的“好东西”（永嘉之柑为天下冠、韩彦直《橘录》为世界现存最早柑橘专著）", "https://www.yzwb.net/news/txs/202610/t20261008_400552.html"), S("机核网：《橘录》白话（二十七种、乳柑称真柑、泥山最佳）", "https://www.gcores.com/articles/185394"), S("中国作家网：秦汉的橘官（巴郡、严道、交趾橘官，《史记》千树橘）", "https://www.chinawriter.com.cn/n1/2025/1128/c442005-40613842.html"), S("中国作家网：温台柑橘唐代起入贡", "https://www.chinawriter.com.cn/n1/2022/0803/c419926-32492768.html"), S("中国作家网：《游宦纪闻》记温州柑花香露蒸馏法", "https://www.chinawriter.com.cn/n1/2025/0627/c419003-40510366.html")]},
 {"name": "陈仁玉《菌谱》", "cat": "蔬菜", "era": "宋", "year": 1245, "when": "南宋淳祐五年（1245年）作序", "origin": "本土",
  "place": "浙江台州仙居", "lng": 120.73, "lat": 28.85,
  "text": "中国人很早就采食野生菌，东汉时已有利用野菌的记载。1245年，台州仙居人陈仁玉写成《菌谱》，篇幅不到三页，前有作者自序，逐条描述了家乡仙居出产的十一种食用菌。这是一部早期的食用菌专著，作者年轻时写成此书，后来中进士（1259年），官至兵部侍郎。此后明代李时珍《本草纲目》、清代吴林《吴蕈谱》都记载了大量菌类，形成了一条菌谱传统。今天中国已记录食药用菌1495种，其中食用菌1013种。",
  "src": [S("Cambridge（核心阅读）：陈仁玉《菌谱》研究（1245年序、仙居十一种菌、作者生平）", "https://www.cambridge.org/core/product/6524B1BB5A8AE91FFF4C4294E48B6BB1/core-reader"), S("台湾农业部资料：宋代陈仁玉《菌谱》、明代《本草纲目》、清代吴林《吴蕈谱》均记菌类", "https://kmweb.moa.gov.tw/redirect_files.php?id=155766"), S("菌物学报：中国食药用菌物种编目（1495种，食用菌1013种）", "https://castjournals.cast.org.cn/joweb/jwxb/CN/1256540739983519893"), S("UC Berkeley：Fungi Treasure 序（东汉时已利用野生菌）", "https://ucjeps.berkeley.edu/people/chen/fungi_treasures/preface.html")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
