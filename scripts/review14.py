#!/usr/bin/env python3
"""第十四轮复查：鸬鹚捕鱼、中国猪种西传、家鱼人工繁殖、桑基鱼塘。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
fix = {
 ("鱼与水产", "鸬鹚捕鱼"): dict(year=766, when="唐代",
     text="杜甫在夔州写下“家家养乌鬼，顿顿食黄鱼”，后人多把“乌鬼”解释为鸬鹚，这是驯养鸬鹚捕鱼较早的文字线索。渔民在鸬鹚脖子上套环，让它捉了鱼吞不下去，再从嘴里取出。",
     note="常见“汉代”“三国”“三千年前”等说法，都没有找到可靠证据。",
     src=[S("杜甫《戏作俳谐体遣闷二首》")]),
 ("猪", "中国猪种远渡英国"): dict(year=1770, when="18世纪起",
     text="18世纪起中国猪多次被引入欧洲改良本地猪，19世纪英国约克夏一带的大型猪与中国猪杂交，分化出大白、中白、小白等品种，带去了早熟、多产等特点。基因组研究发现，多数欧洲猪种约有两成血统来自中国猪。",
     src=[S("Frontiers in Genetics 2022：中国猪18世纪起多次引入欧洲", "https://www.frontiersin.org/articles/10.3389/fgene.2022.1070783"),
          S("Wikipedia：Large White pig", "https://en.wikipedia.org/wiki/Large_White_pig"),
          S("Molecular Ecology 2019：欧洲猪种约20%血统来自中国猪", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6346729")]),
 ("鱼与水产", "家鱼人工繁殖成功"): dict(
     text="千百年来家鱼苗种全靠从江河捕捞。1958年南海水产研究所用池塘培育的鲢、鳙人工催产繁殖成功，1960年草鱼也获成功，鱼苗从此可以在养殖场批量生产。",
     src=[S("刘筠：家鱼人工繁殖研究工作的现状与展望（水产学报1965）", "https://china-fishery.com/scxuebao/article/pdf/19650305"),
          S("FAO：中国1958年用激素实现主要养殖鲤科鱼人工繁殖", "https://www.fao.org/4/X5686E/x5686e06.htm")]),
 ("鱼与水产", "珠三角桑基鱼塘"): dict(src=[S("吴建新：从生态美学视角研究桑基鱼塘（中国社会科学网）", "https://www.cssn.cn/ztzl/jzz/rwln/wh/lnfw1/202209/t20220923_5541481.shtml")]),
}
for a in H:
    for t in a["techniques"]:
        if t["text"] == "汉代已驯养鸬鹚捕鱼，唐代文献还有驯水獭捕鱼的记载。":
            t["text"] = "唐代已有驯养鸬鹚、水獭帮助捕鱼的记载，鸬鹚捕鱼一直延续到今天。"
n = 0
for a in H:
    for m in a["milestones"]:
        d = fix.get((a["animal"], m["title"]))
        if not d: continue
        d = dict(d); src = d.pop("src")
        have = {x["title"] for x in m.get("src", [])}
        m["src"] = m.get("src", []) + [x for x in src if x["title"] not in have]
        m.update(d); n += 1
    a["milestones"].sort(key=lambda m: m["year"])
P.write_text(json.dumps(H, ensure_ascii=False, indent=1), encoding="utf-8")
print("updated", n)
