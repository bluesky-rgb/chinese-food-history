#!/usr/bin/env python3
"""第五十一次扩充：冰箱与电饭煲（厨房电器化）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "冰箱与电饭煲", "cat": "器具与习惯", "era": "改革开放以来", "year": 1985, "when": "1956年国产第一台冰箱、1976年第一台电饭煲；1985—2000年冰箱进入城镇家庭", "origin": "外来", "from": "欧美与日本（家用制冷与自动电饭锅技术）", "route": "海路",
  "place": "北京（雪花冰箱）与全国城镇", "lng": 116.40, "lat": 39.90,
  "text": "冰箱和电饭煲改变了中国人储存食物和做饭的方式。国内第一台冰箱1956年由北京雪花冰箱厂研制成功，这家厂的前身是生产医疗制冷设备的北京医疗器械厂；但那时冰箱产量极少，1956年全国只生产了300台家用冰箱。电饭锅则来自日本：20世纪40年代末三菱推出过简陋的电饭锅，1955年东芝推出第一台自动电饭锅，到1971年日本家庭的普及率已超过90%。1976年，广东湛江市家用电器工业公司生产出新中国第一台简易电饭煲。改革开放后冰箱才大量进入家庭。国家统计局数据显示，1985年城镇居民家庭平均每百户只有6.58台电冰箱，1990年增至42.33台，1995年66.22台，2000年达到80.13台；农村普及要晚得多，2004年底农村每百户只有17.75台。中国家用冰箱的年产量在2013年达到约9256万台的峰值。",
  "note": "“三大件”具体指哪几样，随年代不同说法不一，冰箱多出现在1980年代的说法中，未写入正文。",
  "src": [S("国家统计局：中国统计年鉴1999，城镇居民家庭平均每百户年底耐用消费品拥有量（1985—1998）", "https://www.stats.gov.cn/yearbook/1999/j06c.htm"),
          S("国家统计局：中国统计年鉴2001，城镇居民家庭平均每百户年底耐用消费品拥有量（2000年80.13台）", "https://www.stats.gov.cn/sj/ndsj/2001c/j1009c.htm"),
          S("国家统计局：中国统计年鉴2005，各地区农村居民家庭平均每百户耐用消费品拥有量（2004年）", "https://www.stats.gov.cn/sj/ndsj/2005/html/J1031C.HTM"),
          S("凤凰网财经：中国家电六十年（1956年雪花冰箱、1976年湛江电饭煲）", "https://finance.ifeng.com/news/special/hybjjdy"),
          S("CEIC（国家统计局数据）：中国家用电冰箱产量（1956年0.3千台、2013年峰值）", "https://www.ceicdata.com/zh-hans/china/industrial-production-annual/cn-production-household-refrigerators"),
          S("日本政府公报：The Evolution of the Rice Cooker（1955年自动电饭锅、普及率）", "https://www.gov-online.go.jp/pdf/hlj/20201101/18-19.pdf")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
