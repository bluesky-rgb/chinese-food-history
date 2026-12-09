#!/usr/bin/env python3
"""第八轮复查：外来作物。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
by = {f["name"]: f for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
HAN = S("樊志民：历史时期引种作物的本土化研究（汉唐间引入的园艺作物）", "https://ch.nwafu.edu.cn/gnxw/zjltgnx/335140.htm")
RM = S("人民论坛：古代中国的三次作物引种高潮", "https://paper.people.com.cn/rmlt/html/2024-05/01/content_26070979.htm")
fix = {
 "大蒜（胡蒜）": dict(src=[HAN, RM]),
 "芝麻（胡麻）": dict(src=[HAN, RM]),
 "黄瓜（胡瓜）": dict(src=[HAN, RM]),
 "豌豆与蚕豆": dict(src=[HAN]),
 "核桃（胡桃）": dict(src=[HAN, RM]),
 "莴苣": dict(src=[HAN]),
 "石榴": dict(note="李时珍说是张骞从安国带回石榴种，所以叫“安石榴”；这类“张骞带回”的说法多是后人附会。",
     src=[HAN, S("李时珍《本草纲目·果部》")]),
 "高粱": dict(year=1500, when="两汉传入，明中期以后普及",
     text="原产非洲，约在两汉时期经西北、西南和海上多条路线传入。起初只当救荒作物，明中期以后在北方迅速扩张，因为耐旱、耐涝、耐盐碱，能种在低洼和盐碱地上；清到民国在北方仅次于小麦或粟，在东北一度是第一大作物，也是酿造白酒的主要原料。",
     note="传入年代说法不一。",
     src=[S("赵利杰：高粱在中国，从备荒作物到主粮（澎湃）", "https://m.thepaper.cn/newsDetail_forward_26097130")]),
 "玉米": dict(year=1551, when="1551年见于记载", place="河南襄城（最早记载地）", lng=113.48, lat=33.85,
     text="1551年河南《襄城县志》是玉米在中国最早的文字记载，1555年《巩县志》称它为“玉麦”。它可能经西南陆路、东南海路和西北陆路几个方向传入。起初传播很慢，清代中后期才在山区大面积种植，近代以后成为重要粮食。",
     src=[S("凤凰网：玉米和红薯为何没拯救大明（各省最早种植年份）", "https://news.ifeng.com/a/20161018/50116901_0.shtml"), RM]),
 "花生": dict(src=[RM, S("陈明：花生何时“落”入中国（澎湃）", "https://www.thepaper.cn/newsDetail_forward_23359352")]),
 "南瓜": dict(src=[RM]),
 "西洋苹果": dict(year=1871, when="1871年",
     text="古代中国有本土的林檎、柰（绵苹果），果小、口感绵软。今天常见的脆甜大苹果是1871年美国传教士倪维思（John Nevius）引种到山东烟台的，烟台此后成为中国最大的苹果产区之一。",
     src=[S("中国日报：烟台苹果1871年由美国传教士引入", "https://covid-19.chinadaily.com.cn/m/shandong/yantai/2015-03/09/content_19791007.htm"),
          S("China Christian Daily：《烟台苹果》一书", "https://www.chinachristiandaily.com/news/culture/2021-09-30/new-book-famous-yantai-apple-introduced-by-western-missionaries--10638")]),
}
for n, d in fix.items():
    f = by[n]; src = d.pop("src")
    have = {x["title"] for x in f.get("src", [])}
    f["src"] = f.get("src", []) + [x for x in src if x["title"] not in have]
    f.update(d)
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("updated", len(fix))
