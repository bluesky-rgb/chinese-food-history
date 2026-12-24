#!/usr/bin/env python3
"""第一百六十二次扩充：八角（大料）与五香卤味。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "八角（大料）", "cat": "调味", "era": "元明", "year": 1578, "when": "明代李时珍《本草纲目》称“舶茴香”“八角茴香”；今广西为原产地和主产区", "origin": "本土",
  "place": "广西左右江一带", "lng": 107.5, "lat": 22.8,
  "text": "八角是木兰科植物八角茴香的干燥成熟果实，通常由八个分果组成，呈八角星形，故名八角；北方多叫“大料”，南方叫“八角”，又称大茴香。明代李时珍《本草纲目》在“茴香”条下把它和本土的茴香分开：茴香俗称大茴香、小茴香，而“自番舶来者，实大如柏实，裂成八瓣，一瓣一核……俗呼舶茴香，又曰八角茴香（广西左右江峒中亦有之）”，说它与中国茴香“形色迥别，但气味同耳”。今天的说法则是：广西既是八角的原产地，又是主产区，八角产品已闻名中外四百多年，广西八角种植约550万亩，面积和产量约占全国的九成；中国八角产量占世界总产量九成以上，是主要生产国和出口国。八角气味芳香辛甜，能去肉类的腥膻，是卤水、烧腊和五香粉的常用香料。2002年，八角茴香被卫生部列入《既是食品又是药品的物品名单》。需要提防的是，市售八角有掺假现象，常见伪品是同属的莽草、红茴香、野八角等果实，有的误食会引起中毒（参见“花椒”“泉州湾宋代海船：一船香料”“潮汕卤鹅”“武汉鸭脖与休闲卤味”）。",
  "note": "《本草纲目》称八角由“番舶”带来，又说广西亦有，与今天“广西原产”的说法并不矛盾，但古代海路输入的情形未见专门考证；引文据转引，未核原书。",
  "src": [S("香港注册中医学会：中药趣谈——八角", "https://www.cmchk.org.hk/pdf/ich_bj.pdf"), S("《八角茴香真伪快速鉴别 实时荧光PCR法》编制说明（广西—东盟食品检验检测中心等）", "https://www.ttbz.org.cn/upload/file/20250717/6388836718680873684870709.docx"), S("高等教育出版社期刊：广西香料产业（八角闻名中外400多年、产量占全国90%）", "https://cjournal.hep.com.cn/1673-0437/CN/PDF/10.2021938345"), S("什么值得买：大料还是八角？（转引《本草纲目》茴香条）", "https://post.smzdm.com/p/a8pe6qgl/"), S("西湖大学神农Alpha：《中国药典》八角茴香", "https://shennongalpha.westlake.edu.cn/knowledge/nmm-002a")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
