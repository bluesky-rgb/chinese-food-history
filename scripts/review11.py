#!/usr/bin/env python3
"""第十一轮复查：宋代饮食变革、草原奶茶、豆浆。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
by = {f["name"]: f for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
LI = S("北京青年报（李开周）：宋朝为什么流行炒菜", "https://www.chinanews.com.cn/cul/2023/06-06/10019907.shtml")
fix = {
 "植物油": dict(text="宋代榨油技术进步，植物油变便宜。老百姓炒菜多用菜籽油，芝麻油较贵，多用来拌菜；各地还吃大麻油、杏仁油、苍耳子油等。沈括说北方人“喜用麻油煎物，不问何物，皆用油煎”。当时还不会大规模榨豆油。在此之前，人们多用动物油脂。",
     src=[LI, S("食力（李开周）：宋朝的食用油", "https://www.foodnext.net/issue/paper/3616165260"),
          S("庄绰《鸡肋编》"), S("沈括《梦溪笔谈》")]),
 "铁锅与炒": dict(note="炒菜为什么在宋代流行，说法不一：有人强调铁锅变便宜，也有学者认为关键是植物油变便宜。",
     src=[LI]),
 "高桌椅与合餐": dict(text="唐代已出现高桌长凳，敦煌473窟唐代壁画里就有男女围坐一张长桌宴饮的场面。宋代高桌椅在民间普及，八仙桌、长条凳随处可见，一家人围坐一桌、共享几道菜的合餐方式由此定型。",
     src=[S("中新网：王仁湘谈由分食到会食", "https://www.chinanews.com.cn/cul/2014/03-03/5904188.shtml"),
          S("中国时报：宋代的太师椅与长条凳", "https://www.chinatimes.com/cn/opinion/20201202000001-262107")]),
 "草原奶茶": dict(era="元明", year=1400, when="唐宋起饮茶，明代已普遍",
     text="唐宋起中原王朝在边境以茶换马，草原和高原的牧民逐渐离不开茶。《明史·食货志》说“湖茶味苦，于酥酪为宜”，可见明代奶茶已在牧区流行。砖茶加奶和盐熬成奶茶，配手把肉、炒米，成为游牧饮食的核心；过去一块砖茶能换一只羊。17世纪末起，经蒙古通往俄国的“万里茶道”兴起。",
     src=[S("《明史·食货志》"),
          S("澎湃：中国奶茶史（茶马互市与明代奶茶）", "https://m.thepaper.cn/newsDetail_forward_23648621"),
          S("中新网：蒙古奶茶，南茶北乳", "https://www.chinanews.com.cn/gn/2022/07-26/9812286.shtml")]),
 "豆浆成为“摩登饮品”": dict(src=[S("工商时报（中研院研之有物）：豆浆也能救国？", "https://www.ctee.com.tw/news/20260125700013-431001")]),
}
for n, d in fix.items():
    f = by[n]; src = d.pop("src")
    have = {x["title"] for x in f.get("src", [])}
    f["src"] = f.get("src", []) + [x for x in src if x["title"] not in have]
    f.update(d)
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("updated", len(fix))
