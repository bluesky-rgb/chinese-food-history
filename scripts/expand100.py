#!/usr/bin/env python3
"""第一百次扩充：隆庆开海与月港（美洲作物与番银进入的通道）；并充实“番薯”条。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "隆庆开海与月港", "cat": "器具与习惯", "era": "元明", "year": 1567, "when": "洪武四年（1371）起海禁；隆庆元年（1567）于漳州月港开海", "origin": "外来", "from": "吕宋（今菲律宾）与美洲", "route": "吕宋",
  "place": "福建漳州海澄月港", "lng": 117.87, "lat": 24.45,
  "text": "明朝开国后一直实行“海禁”，洪武四年（1371年）明太祖下诏“禁濒海民不得私出海”。九龙江口的月港早在明初就是走私据点，葡萄牙人1518年前后就到过漳州海面。十六世纪中期东南沿海动乱多年后，隆庆元年（1567年）朝廷在月港设关开海，准许漳州、泉州两府商人出海，“准贩东西二洋”，月港成了当时唯一合法的民间海外贸易港口。西班牙人1570年到达吕宋后，月港—马尼拉航线与跨太平洋的“马尼拉大帆船”相连：漳州瓷器、丝绸、茶叶运往美洲和欧洲，换回大量西班牙美洲银元。张燮《东西洋考》说，从吕宋回来的船上除了银钱几乎没有别的货。月港也是美洲作物进入中国的重要通道，番薯、玉米、烟草、花生不少经马尼拉—月港航线传入，《漳浦县志》《海澄县志》记番薯时多说是月港商船“从吕宋携种”而来。17世纪后，福建的主要外贸港口逐渐转到安海、厦门。",
  "src": [S("人民论坛网：隆庆开海——明朝海外贸易政策的重大变革", "https://www.rmlt.com.cn/2018/1108/532616.shtml"), S("Wikipedia：Yuegang", "https://en.wikipedia.org/wiki/Yuegang"), S("海峡都市报（2024-09-06）：月港“准贩东西二洋”与番银流入、《东西洋考》", "https://hxdsb.fjdaily.com/pc/att/202409/06/142f0897-2722-4ead-af40-99eea6277bf7.pdf"), S("中国时报（中新社访金国平）：月港与美洲作物传入、《海澄县志》“从吕宋携种”", "https://www.chinatimes.com/opinion/20260826000008-262110"), S("厦门大学（陈博翼）：从月港到安海——明末清初的港口转移", "https://crlhd.xmu.edu.cn/_upload/article/files/bd/7f/9a4e581946cdabdccb78b8698f4d/a3b801c7-fb8b-4330-9968-089f40ad95b5.pdf"), S("季风亚洲研究（Iaccarino）：西班牙人1570年抵达吕宋", "https://unora.unior.it//retrieve/handle/11574/209584/103646/Sangleyes_2017.pdf")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
for f in foods:
    if f["name"] == "番薯":
        add = "因金学曾倡导推广，当地人又称它“金薯”。陈家子孙七代接力推广，把番薯传到浙江、山东等地，1768年陈振龙五世孙陈世元把引种经过和种植经验编成《金薯传习录》；乾隆二十二年（1757年）陈家兄弟还把番薯从胶州运种到北京郊区。在东南沿海沙地上，番薯一度到了“闽广人以当米谷”的程度。"
        if "金薯”" not in f["text"]:
            f["text"] += add
        have = {s.get("url") for s in f["src"]}
        for s in [S("海峡都市报（2023-11-20）：“金薯”得名、传种各地、“闽广人以当米谷”、1757年运种京郊", "https://hxdsb.fjdaily.com/pc/att/202311/20/4d91c06c-34b6-4eed-8f5e-6136fef847b9.pdf"), S("海峡都市报（2024-01-19）：陈家七代推广与1768年《金薯传习录》", "https://hxdsb.fjdaily.com/pc/att/202401/19/011dde0f-92a1-408d-9cf8-0d9c26fc0efa.pdf")]:
            if s["url"] not in have: f["src"].append(s)
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
