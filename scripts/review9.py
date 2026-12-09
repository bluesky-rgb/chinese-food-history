#!/usr/bin/env python3
"""第九轮复查：剩余条目。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
by = {f["name"]: f for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
fix = {
 "大豆（菽）": dict(src=[S("《诗经·小雅·小宛》（“中原有菽”）")]),
 "桃、李、杏、枣、栗": dict(src=[S("《黄帝内经·素问·藏气法时论》（“五果为助”）及王冰注")]),
 "葱与薤": dict(src=[S("《礼记·内则》（“脂用葱，膏用薤”）")]),
 "芥": dict(src=[S("《礼记·内则》（“鱼脍芥酱”）")]),
 "茱萸": dict(src=[S("《礼记·内则》（“三牲用藙”）及郑玄注")]),
 "羹": dict(src=[S("《礼记·内则》")]),
 "豆酱": dict(src=[S("崔寔《四民月令》")]),
 "胡床": dict(src=[S("《后汉书·五行志》（汉灵帝好胡床）")]),
 "饺子": dict(src=[S("中新社东西问：阿斯塔那出土的唐代饺子与点心", "https://www.chinanews.com.cn/dxw/2025/10-05/10494228.shtml")]),
 "铁锅与炒": dict(src=[S("新京报：宋代铁锅变便宜、浅底炒锅出现", "https://www.bjnews.com.cn/detail/1796325770189871.html"), S("宋应星《天工开物·冶铸》")]),
 "地方菜系": dict(src=[S("中华读书报：“八大菜系”说法的由来（1980年汪绍铨文章）", "https://finance.sina.cn/cj/2024-01-20/detail-inaeerav9401850.d.html")]),
 "烧酒": dict(text="李时珍说“烧酒非古法也，自元时始创”。江西李渡发现的元代烧酒作坊是目前年代最早、遗迹最全的白酒作坊遗址，在此之前中国人喝的主要是度数较低的发酵酒。",
     note="蒸馏酒的起源争论很大：有东汉、唐、宋、元多种说法，2025年还有团队用海昏侯墓的西汉青铜蒸馏器做模拟实验，认为西汉已能蒸酒。可以确定的是元代以后烧酒才普及。",
     src=[S("李时珍《本草纲目·谷部》"),
          S("新华网：江西李渡元代烧酒作坊遗址入选2002年十大考古新发现", "https://news.sina.cn/sa/2003-10-14/detail-ikkntiak8328239.d.html"),
          S("新华社：海昏侯墓蒸馏器模拟实验", "https://www.toutiao.com/zixun/7548640481803290687/")]),
 "港式奶茶": dict(text="英式奶茶传到香港后，茶档为干体力活的工人把茶煮得更浓，加入淡奶，滤茶的白布袋用久了染成褐色，像丝袜，所以俗称“丝袜奶茶”。1952年林木河在中环开设兰芳园，推出“八手撞茶法”，至今仍是老店。2017年港式奶茶制作技艺列入香港首批非遗代表作名录。",
     src=[S("人民日报海外版：多元香港的多样茶饮（兰芳园）", "https://paper.people.com.cn/hwbwap/html/2023-11/25/content_26028787.htm"),
          S("中新网：港式奶茶制作技艺2017年列入香港首批非遗代表作名录", "https://www.chinanews.com.cn/dwq/2023/07-10/10040150.shtml")]),
 "啤酒": dict(src=[S("第一财经：1900年乌卢布列夫斯基在哈尔滨开办中国第一家啤酒厂", "https://www.yicai.com/news/2301039.html"),
                    S("凤凰网：中国啤酒地理", "https://finance.ifeng.com/c/7kvtPN1qrUz")]),
 "哈尔滨红肠与大列巴": dict(src=[S("36氪：秋林洋行1900年创建、1909年创立灌肠庄", "https://www.36kr.com/p/2619545418391426")]),
}
for n, d in fix.items():
    f = by[n]; src = d.pop("src")
    have = {x["title"] for x in f.get("src", [])}
    f["src"] = f.get("src", []) + [x for x in src if x["title"] not in have]
    f.update(d)
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("updated", len(fix))
