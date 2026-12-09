#!/usr/bin/env python3
"""第三轮复查：宋到清的条目。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
by = {f["name"]: f for f in foods}
def S(t, u): return {"title": t, "url": u}
CAO = S("曹雨：中国人是从什么时候开始吃辣的？（澎湃）", "https://www.thepaper.cn/newsDetail_forward_3596538")
fix = {
 "以辣代盐": dict(year=1721, when="1721年", place="贵州思州府（今岑巩一带）", lng=108.8, lat=27.17,
     text="贵州不产盐，盐价昂贵。康熙末年的《思州府志》记载“海椒，俗名辣火，土苗用以代盐”，这是目前所知最早明确把辣椒当食物的记载。吃辣是从当地土家、苗族百姓开始的。",
     note="此前浙江《山阴县志》（1671）、湖南《邵阳县志》（1684）已记载辣椒，但没说能吃。《思州府志》的成书年份有1721、1722两种说法。",
     src=[CAO]),
 "辣椒（番椒）": dict(src=[S("曹雨：中国食辣史，广东人引入辣椒、贵州人最早吃辣椒（澎湃）", "https://www.thepaper.cn/newsDetail_forward_4040569")]),
 "辣椒入川": dict(text="1749年四川《大邑县志》首次记载辣椒，称“秦椒，又名海椒”，比湖南晚了半个多世纪。清初湖广等地移民大量入川，带来了吃辣的习惯。川菜的麻辣风味只有两百多年历史，到嘉庆、道光年间湘、川、黔已形成重辣区。",
     src=[S("食力：辣椒的传入与川湘黔的食辣文化", "https://www.foodnext.net/life/culture/paper/5111918411"), CAO]),
 "占城稻": dict(src=[S("Rice 期刊：1012年宋真宗从福建取占城稻种三万斛分发江淮两浙", "https://link.springer.com/article/10.1007/s12284-011-9079-6")]),
 "番薯": dict(text="福建长乐商人陈振龙在吕宋（今菲律宾）见到番薯，把薯藤编进绳子带回福州。1593年福建大旱，他的儿子陈经纶上书巡抚金学曾，在福州纱帽池边试种，四个月就收成。番薯耐旱高产，后来在山地和荒年中作用很大。",
     src=[S("海峡都市报：陈振龙引种番薯", "https://hxdsb.fjdaily.com/pc/att/202311/20/99f38f67-514a-4377-b387-17245707cecc.pdf")]),
 "马铃薯": dict(note="“马铃薯”一词最早见于1700年福建《松溪县志》，但有学者认为那里指的是本土的黄独，现在的用法是经日语转回来的。",
     src=[S("海峡都市报：马铃薯一词的来历", "https://hxdsb.fjdaily.com/pc/att/202401/19/011dde0f-92a1-408d-9cf8-0d9c26fc0efa.pdf")]),
 "皮蛋": dict(src=[S("关键评论网：皮蛋最早见于1504年《竹屿山房杂部》", "https://www.thenewslens.com/article/128545")]),
 "咖啡": dict(src=[S("凤凰网：1904年朱苦拉种下第一株咖啡，2024年云南咖啡面积产量均占全国98%以上", "https://news.ifeng.com/c/8ioBxPJ5tmW")]),
 "广式早茶": dict(src=[S("澎湃：广府饮茶入选第八批广东省级非遗", "https://www.thepaper.cn/newsDetail_forward_18547576")]),
}
for n, d in fix.items(): by[n].update(d)
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
M = json.loads((P.parent / "meta.json").read_text(encoding="utf-8"))
urls = {s["url"] for s in M["sources"]}
for x in [CAO, S("海峡都市报：陈振龙引种番薯", "https://hxdsb.fjdaily.com/pc/att/202311/20/99f38f67-514a-4377-b387-17245707cecc.pdf")]:
    if x["url"] not in urls: M["sources"].append(x)
(P.parent / "meta.json").write_text(json.dumps(M, ensure_ascii=False, indent=1), encoding="utf-8")
print("updated", len(fix))
