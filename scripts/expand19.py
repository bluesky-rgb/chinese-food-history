#!/usr/bin/env python3
"""第十九次扩充：七夕、端午食俗（每条附出处）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "巧果", "cat": "名菜与小吃", "era": "宋", "year": 1120, "when": "北宋汴京已有“果食”，今胶东、江浙仍流行", "origin": "本土",
  "place": "河南开封（今以山东胶东最盛）", "lng": 114.31, "lat": 34.8,
  "text": "七夕又叫乞巧节，女孩子穿针、看蛛网，向织女“乞巧”。节令吃食历代不同，汉代吃黍米糜，晋代北方吃汤饼。北宋《东京梦华录》记汴京七夕用油、面、糖、蜜做成“笑靥儿”，叫“果食”，花样奇巧，市面上就能买到，这就是巧果的早期样子。后来的巧果多是糖浆和面后用木模磕出花样，再烤或炸；山东烟台、威海一带用手刻梨木模子磕出喜鹊、知了、花朵，用红线穿成串挂给孩子。",
  "src": [S("中新网：七夕的十个小知识（《东京梦华录》“果食”）", "https://www.chinanews.com.cn/cul/2022/08-03/9818982.shtml"),
          S("中新网：七夕乞巧的N种打开方式（乞巧果子）", "https://www.chinanews.com/cul/2025/08-29/10473411.shtml"),
          S("中新社（凤凰网）：烟台人家七夕磕巧果", "https://news.ifeng.com/c/8m9jnu6fys2"),
          S("儒家网：七夕为何流行吃巧果（汉代食糜、晋代汤饼）", "https://www.rujiazg.com/article/26050")]},
 {"name": "菖蒲酒与雄黄酒", "cat": "饮品", "era": "元明", "year": 1550, "when": "菖蒲酒南朝已有、宋代成风；雄黄酒明代流行", "origin": "本土",
  "place": "浙江杭州（白蛇传故事地）", "lng": 120.15, "lat": 30.27,
  "text": "古人把五月看作“恶月”，端午要辟邪解毒。南朝起端午喝菖蒲酒，宋代成风，徐铉有“角黍菖蒲酒”句。雄黄早先产量低、价格贵，唐宋时主要用于炼丹配药；明代雄黄用途增多、开采量大增，价格下降，端午喝雄黄酒才流行开来，《警世通言》说端阳佳节“那家不吃几杯雄黄酒”，菖蒲酒则渐渐少见。民间还用雄黄酒在孩子额头写“王”字、洒在墙角驱虫。雄黄的主要成分是硫化砷，加热会生成剧毒的三氧化二砷（砒霜），今天医生和药师都提醒不要喝雄黄酒。",
  "note": "《白蛇传》里白娘子端午喝雄黄酒现形的情节设在宋代，但宋人端午流行的是菖蒲酒，这一情节带有明清时代的痕迹。",
  "src": [S("澎湃新闻：端午节喝雄黄酒，真能让白娘子现蛇形？", "https://www.thepaper.cn/newsDetail_forward_1477957"),
          S("世界日报：医师提醒雄黄有毒，端午别喝雄黄酒", "https://www.worldjournal.com/wj/amp/story/121617/8776324"),
          S("TVBS健康：雄黄加热生成三氧化二砷，只能外用", "https://health.tvbs.com.tw/tcm/355290"),
          S("大众新闻：端午饮雄黄酒与额头写“王”字的习俗", "https://m.dzplus.dzng.com/share/general/0/NEWS3475175LXMMEVUKFQFIS")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
