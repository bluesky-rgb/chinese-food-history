#!/usr/bin/env python3
"""第二十二轮：扩写过短条目（大蒜、南瓜、茄子、胡椒、豆腐），补出处。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
UP = {

 "大蒜（胡蒜）": dict(
  text="中国本土原有小蒜，最早的农事历《夏小正》里就有“卵蒜”。分瓣的大蒜原产中亚、地中海一带，古埃及很早就有栽培。东汉王逸、延笃和西晋张华《博物志》都说张骞出使西域带回了大蒜，因来自胡地，又叫“胡蒜”“葫”。大蒜在汉代先多作药用，后来成为日常的辛香调料。唐代佛门把它列为“荤”，禁止僧人食用，诗僧寒山却写过“蒸豚搵蒜酱”。今天中国是世界最大的大蒜产地，2010年产量约占全球四分之三。",
  note="张骞带回大蒜的说法都出自东汉以后的追述。",
  add=[S("澎湃新闻（高国金、韩冰）：辛辣之神——中国古代大蒜的栽培与利用", "https://m.thepaper.cn/newsDetail_forward_26635430"),
       S("关键评论网：大蒜在中国的历史（《正部》《古今注》《博物志》与产量）", "https://www.thenewslens.com/article/114755"),
       S("少数派：《夏小正》卵蒜与小蒜、大蒜", "https://sspai.com/post/75232"),
       S("什么值得买：唐代佛家禁蒜与寒山“蒸豚搵蒜酱”", "https://post.smzdm.com/p/agqzo0m3/")]),
 "南瓜": dict(
  year=1560, when="明嘉靖末年传入", place="福建、浙江（东南海路）", lng=119.3, lat=26.08,
  text="南瓜原产美洲，16世纪传入中国。据李昕升考证，比较可信的路线是明嘉靖末年分别从东南海路进入福建、浙江，从西南陆路进入云南，再传遍全国。明代田艺蘅《留青日札》称它“番瓜”，李时珍《本草纲目》说“种出南番，转入闽浙，今燕京诸处亦有之”；《红楼梦》里的“倭瓜”指的也是南瓜。南瓜好种、高产、耐放，菜粮兼用，是美洲作物里传播最快的“急先锋”之一，民间煮食、作羹、晒干储存，荒年也用来充饥。今天中国是世界最大的南瓜生产国、消费国和出口国。",
  note="葡萄牙人在南瓜传入中起了什么作用，目前尚难定论。",
  add=[S("李昕升：我国南瓜传入与早期分布再考（海交史研究2023）", "https://search.napstic.cn/literature/periodical/010hjsyj202303009"),
       S("李昕升、惠富平：古人怎么吃南瓜（生命世界2018）", "https://cjournal.hep.com.cn/1673-0437/CN/PDF/10.2018103488893"),
       S("虎嗅：美洲作物在中国（南瓜和烟草是急先锋）", "https://m.huxiu.com/article/334904.html"),
       S("什么值得买：中国南瓜地理（《本草纲目》与《红楼梦》倭瓜）", "https://post.smzdm.com/p/a99v8gqe/")]),
 "茄子": dict(
  text="茄子原产印度一带，也有研究认为它在印度和中国南方至东南亚各驯化过一次。大约4至5世纪已在中国栽培，北魏《齐民要术》记有种茄子和留种的方法。中科院植物所等利用历代古籍做过一项研究：南北朝时的茄子只有弹丸大小、圆形，味道还不好；唐代以后渐渐变得好吃，宋代果实大如盏、有圆有长，明清时形状更多样，清代记载的大茄子一个重达三斤多。古人又叫它“落苏”“昆仑瓜”，广州叫“矮瓜”。",
  add=[S("Wang, Gao, Knapp 2008，Annals of Botany：古代中国文献揭示茄子驯化过程", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2712397"),
       S("Phylogeographic relationships among Asian eggplants（至少两次驯化）", "https://agris.fao.org/search/es/records/65dfc3340f3e94b9e5dc0148"),
       S("台湾农业部台中区农改场：茄子原产印度，约4至5世纪传入中国", "https://fae.moa.gov.tw/redirect_files.php?id=40392"),
       S("澎湃新闻：丝绸之路带来的食物（茄子又名落苏、昆仑瓜）", "https://www.thepaper.cn/newsDetail_forward_1862656")]),
 "胡椒": dict(
  place="经海路至广州、泉州",
  text="胡椒原产印度西南的马拉巴尔海岸。唐代时胡椒耐储存、好出售，又极贵重，富贵人家常囤积，权相元载被抄家时查出胡椒八百石，成了史书里有名的事。五代闽国进贡胡椒六百斤；宋太平兴国三年（978年）割据泉州、漳州的陈洪进向宋太宗进贡胡椒五百斤，都来自海外贸易。宋代爪哇（阇婆）是胡椒集散地，番商把它运到泉州。明初郑和下西洋带回大量香料，胡椒价格下跌，普通百姓也渐渐用得起。今天胡椒最大的生产和出口国是越南。",
  add=[S("澳门文化局《文化杂志》：唐宋胡椒贸易（元载八百石、闽国与陈洪进进贡、《诸蕃志》）", "https://www.icm.gov.mo/rc/viewer/pdfViewerParts/10104/2567"),
       S("海峡都市报：郑和带回香料，胡椒变得家常", "https://hxdsb.fjdaily.com/pc/att/202311/04/b32e5dc7-9b8a-4770-91f7-268b9486d047.pdf"),
       S("澎湃新闻：印度尼西亚的香料与胡椒（原产马拉巴尔海岸）", "https://www.thepaper.cn/newsDetail_forward_1801602"),
       S("食力foodNEXT：越南是最大的胡椒生产与出口国", "https://www.foodnext.net/life/culture/paper/5975780737")]),
 "豆腐": dict(
  place="安徽青阳（最早的文字记载）", lng=117.85, lat=30.64,
  text="“豆腐”一词最早见于北宋初陶谷《清异录》：五代时青阳县丞时戢为官清廉，吃不起肉，每天到市上买几块豆腐，当地人把豆腐叫“小宰羊”。可见最晚五代末到北宋初，市面上已能买到豆腐。宋代豆腐成为重要食品，《梦粱录》记临安酒铺卖豆腐、煎豆腐。明代《本草纲目》详细记了做豆腐的工艺，与今天大体相同。清代除了独立的豆腐坊，还有边做边卖边喝酒的“豆腐酒店”，豆腐成了价廉、人人吃得起的日常蛋白质来源。",
  note="豆腐为西汉淮南王刘安发明之说直到宋代才出现，汉至唐的典籍都没有记载。1960年河南密县打虎亭东汉墓的画像石，有学者认为画的是做豆腐，也有人认为是酿酒，至今有争议。",
  add=[S("澎湃新闻（常建华）：清朝的豆腐营生（孙机论刘安说出自宋代）", "https://m.thepaper.cn/detail/28193412"),
       S("新民周刊：大豆之路（《清异录》与打虎亭汉墓壁画之争）", "https://img1.xinmin.cn/xmzk/2022-06-27/340627.pdf"),
       S("工商时报：《清异录》时戢与“小宰羊”", "https://www.ctee.com.tw/news/20260322700002-430903"),
       S("京都大学人文研究所：豆腐起源研究综述与《清异录》", "https://repository.kulib.kyoto-u.ac.jp/dspace/bitstream/2433/246110/1/nianbao_10_2_467.pdf"),
       S("下厨房·吃货研究所：北宋“硙为腐”与《本草纲目》的豆腐工艺", "https://m.xiachufang.com/post/1704/")]),
}
n = 0
for f in foods:
    u = UP.get(f["name"])
    if not u: continue
    for k, v in u.items():
        if k != "add": f[k] = v
    have = {s.get("url") for s in f["src"]}
    f["src"] += [s for s in u["add"] if s["url"] not in have]
    n += 1
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("updated", n)

