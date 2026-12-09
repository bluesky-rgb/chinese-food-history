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

 ("猪", "非洲猪瘟传入"): dict(src=[S("中新网：农业农村部通报沈阳沈北新区发生我国首例非洲猪瘟", "https://www.chinanews.com/gn/2018/08-03/8589086.shtml")]),
 ("鱼与水产", "引进罗非鱼"): dict(text="1957年从越南引进莫桑比克罗非鱼；1978年长江水产研究所从苏丹引进22尾尼罗罗非鱼，很快取代了长得慢的莫桑比克罗非鱼；1983年起养殖奥尼杂交罗非鱼，2000年后形成出口产业。中国是世界最大的罗非鱼生产国。",
     src=[S("杨弘：中国罗非鱼产业技术研究与应用（FAO）", "https://www.fao.org/fi/static-media/MeetingDocuments/TiLV/p3.pdf"),
          S("水产学报2001：我国大陆尼罗罗非鱼引种历史", "https://china-fishery.com/scxuebao/article/pdf/20010118")]),
 ("鱼与水产", "养殖大国"): dict(when="21世纪",
     text="约1989年起中国一直是世界最大的水产品生产国，2022年约占全球水产品产量的四成。如今中国水产品中八成以上靠养殖，养殖产量约占世界的56%；草鱼是世界养殖量最大的鱼之一。",
     src=[S("Dialogue Earth：中国渔业与水产养殖（FAO数据）", "https://dialogue.earth/en/?p=60050513"),
          S("新华网：养捕比83:17，养殖产量约占世界56%", "https://www.news.cn/fortune/20260320/49e3e4de2cc144128038510724d247d1/c.html")]),
 ("蜜蜂", "世界最大蜂蜜产地"): dict(when="当代",
     text="中国蜂群从1949年的约50万群增加到2023年的约949万群，约占世界的十分之一；蜂蜜年产量从1958年的1.23万吨增加到四五十万吨，约占世界的四分之一，产量和出口量长期居世界首位。转地放蜂遍布全国。",
     src=[S("中国贸易报：《中国蜂蜜产业现状与发展》白皮书", "https://chinatradenews.com.cn/epaper/content/1/2013-11/12/A3/20131112A3_pdf.pdf"),
          S("新华网：2023年我国蜂群约949万群", "https://www.news.cn/20250520/fa64e8076e1f4a079be0b151372b6d2b/c.html")]),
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
