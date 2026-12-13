#!/usr/bin/env python3
"""第二十八次扩充：德州扒鸡、道口烧鸡（每条附出处）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "德州扒鸡", "cat": "肉食与水产", "era": "清", "year": 1692, "when": "康熙三十一年创制扒鸡做法，2014年列入国家级非遗", "origin": "本土",
  "place": "山东德州", "lng": 116.36, "lat": 37.44,
  "text": "德州扒鸡又叫德州五香脱骨扒鸡，是从烧鸡演变来的，它的兴起和交通紧密相连。德州位于京杭大运河边，运河开通后成了京城通往各省的要道。据国家级非遗项目介绍，元末明初德州的码头、集市上已有叫卖烧鸡的人；康熙三十一年（1692年），以贾健才为代表的烧鸡艺人改进工艺，用大火煮、小火焖，创制了扒鸡最初的做法，“扒”字就来自这种先武后文的火候。扒鸡要经过选料、腌制、整型、油炸、煮制、焖煨等工序，成品双腿盘起、双翅从鸡嘴交叉而出，煮到骨肉轻轻一拽就分离，连骨头都酥软。20世纪初津浦铁路、石德铁路相继通车，德州成为华北的铁路枢纽，扒鸡铺子挤满火车站前，德顺斋的韩世功等传人进一步改进了技艺；扒鸡方便携带、耐保存，成了旅客必买的“火车美食”，跟着火车走向全国。1956年，德州13家老店和几十位传人并入国营食品公司；2014年，德州扒鸡制作技艺列入第四批国家级非物质文化遗产。",
  "note": "“1702年康熙南巡尝后称赞‘神州一奇’、钦定为贡品”属于传说。",
  "src": [S("中国非物质文化遗产网：德州扒鸡制作技艺（2014年第四批，贾健才改进工艺）", "https://www.ihchina.cn/project_details/14758.html"),
          S("中新网：德州扒鸡——火车美食“顶流”（1956年13家老店合并）", "https://www.chinanews.com/sh/2022/09-15/9852625.shtml"),
          S("澎湃新闻：德州扒鸡源流（铁路通车与德顺斋韩世功）", "https://www.thepaper.cn/newsDetail_forward_32600860")]},
 {"name": "道口烧鸡", "cat": "肉食与水产", "era": "清", "year": 1787, "when": "顺治年间张家开店，乾隆年间张炳改进配方", "origin": "本土",
  "place": "河南滑县道口镇", "lng": 114.48, "lat": 35.57,
  "text": "道口烧鸡出自河南滑县的道口镇，以“义兴张”烧鸡铺最有名。道口镇在卫河边，卫河是隋代开凿的大运河永济渠的重要河段，旧时南粮北运、津货南来，镇上设有十多个码头，号称“小天津”；船民返乡时总爱带上几只烧鸡，道口烧鸡也随着航运出了名。据报道，张家祖上在清顺治年间就在镇上开了烧鸡铺，但起初生意并不好；乾隆年间，后人张炳得到一个秘方，从此生意兴旺，店名定为“义兴张”。这个秘方概括为“要想烧鸡香，八料加老汤”：八料是陈皮、肉桂、豆蔻、良姜、丁香、砂仁、草果、白芷八种香料，老汤是煮鸡的陈汤，每煮一锅都要兑入上一锅的老汤，越老越好。做法是把整鸡造型后抹上糖色或蜂蜜，油炸上色，再加香料和老汤，大火烧开后用小火焖煮两三个小时，成品轻轻一抖就骨肉分离。民国年间，张炳的后人又把义兴张烧鸡带到了河北邢台。今天“义兴张”的第八代传人仍在镇上做烧鸡。",
  "note": "“清宫御厨传授秘方”“慈禧西逃路过道口、封为贡品”等故事属于传说；“始于顺治十八年（1661年）”是店家说法。",
  "src": [S("中新网（央广网）：河南道口——古埠流芳（卫河、八料加老汤、第八代传人）", "https://www.chinanews.com.cn/sh/2025/12-07/10528684.shtml"),
          S("China Daily：It's the sauce that matters（顺治年间开店，乾隆年间张炳）", "https://europe.chinadaily.com.cn/life/2012-06/25/content_15521603.htm"),
          S("中文拼音网：道口烧鸡的传说（八料名目）", "https://cnpinyin.com/?p=2092"),
          S("澎湃新闻：邢台义兴张道口烧鸡", "https://www.thepaper.cn/newsDetail_forward_2663221")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
