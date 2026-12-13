#!/usr/bin/env python3
"""第四十三轮：畜牧专题新增“水牛”。可重复运行（同名专题会被替换）。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
buffalo = {
 "animal": "水牛", "slug": "buffalo", "color": "#4f5d6b",
 "lead": "水牛和稻米相伴而生。家水牛分两类：沼泽型水牛性格温顺、耐力强，是南方水田耕作的主要劳力；河流型水牛体格大、产奶多，主要提供奶和肉。中国本土的水牛都是沼泽型，20世纪50年代以后才从印度、巴基斯坦引进河流型奶水牛来杂交改良。中国水牛是怎么驯化的，学界争论了近百年，至今没有定论。如今两广的双皮奶、姜撞奶、大良牛乳，用的都是水牛奶。",
 "techniques": [
  {"title": "水田役用", "text": "沼泽型水牛耐热、耐泡水、性情温顺，能在泥泞的稻田里长时间拉犁耙田，是传统稻作的主要动力，被农户称为“移动的拖拉机”。全世界约97%的家水牛分布在亚洲，沼泽型水牛主要分布在中国南方和东南亚。"},
  {"title": "杂交改良奶水牛", "text": "本地沼泽型水牛产奶少。1957年中国从印度引进摩拉水牛，1974年又从巴基斯坦引进尼里-拉菲水牛，用于改良本地水牛。现在广西南宁等地主要养殖摩拉、尼里-拉菲和地中海水牛，并推广人工授精、同期发情、胚胎移植等繁育技术。不过经过改良的水牛仍只占全国水牛的一小部分。"},
  {"title": "水牛奶加工", "text": "水牛奶的脂肪、蛋白质和干物质含量都明显高于荷斯坦奶牛的奶，适合做奶制品。顺德大良的“牛乳”是把新鲜水牛奶加热后用醋点凝、压出花纹、再泡盐水制成的薄片，当地人爱配白粥；双皮奶、姜撞奶也都靠水牛奶的高乳脂才能凝出厚实的奶皮。20世纪80年代前后，顺德厨师又用水牛奶加淀粉蒸成固体再裹面油炸，发明了炸牛奶。"}
 ],
 "milestones": [
  {"year": -4000, "when": "距今约8000—3600年", "title": "渭河流域的野生水牛", "text": "陕西渭河流域7处考古遗址出土的水牛骨骼，年代在距今8000至3600年之间。2008年发表的古DNA研究显示，这些古代水牛与现代家水牛并没有直接的祖先关系，说明中国古代曾生活着一种如今已灭绝的本土野生水牛（圣水牛）。",
   "place": "陕西渭河流域", "lng": 108.90, "lat": 34.30,
   "src": [S("Yang et al.：Wild or domesticated: DNA analysis of ancient water buffalo remains from north China", "https://pure.york.ac.uk/portal/en/publications/wild-or-domesticated-dna-analysis-of-ancient-water-buffalo-remain/")]},
  {"year": -1250, "when": "商代晚期至今", "title": "殷墟水牛与百年争论", "text": "殷墟发掘出大量水牛遗存，此后一百年间，中国水牛是本土驯化还是外来传入，经历了多次观点反转。一种观点认为，中国家水牛属于沼泽型，新石器时代就已由吴越先民驯化，考古发现的“圣水牛”就是中国现存水牛的祖先型；“水牛”这个词来自汉代传入的佛经，原指西域的河流型水牛，大约到晋代才用来称呼中国的家水牛。另一些古DNA研究则认为古代本土水牛不是现代家水牛的直接祖先，家水牛可能另有来源。",
   "place": "河南安阳殷墟", "lng": 114.31, "lat": 36.12,
   "src": [S("中国家水牛起源通考（2024）", "https://search.napstic.cn/literature/periodical/010gjny202402002"),
           S("Yue et al. 2013, PLOS ONE：Phylogeography and Domestication of Chinese Swamp Buffalo", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3577850")],
   "note": "“吴越先民驯化”“黄牛传入前水牛是唯一家养牛”等是部分研究者的观点，与“本土野水牛并非家水牛祖先”的古DNA结论相互矛盾，目前没有定论。"},
  {"year": 1932, "when": "20世纪30年代初", "title": "大良的水牛奶甜品", "text": "顺德大良耕地较少，过去很多人家养水牛，水牛奶成了重要收入来源，为了让奶耐放，人们把它做成“大良牛乳”。20世纪30年代初，董孝华在大良华盖路开设“民信”奶品店，经营双皮奶，至今已传到第三代。双皮奶、姜撞奶、炸牛奶后来成了顺德甜品的招牌。",
   "place": "广东顺德大良", "lng": 113.25, "lat": 22.84,
   "src": [S("澎湃新闻（顺德发布）：首届“凤城老字号”名单（民信老铺）", "https://www.thepaper.cn/newsDetail_forward_10344784"),
           S("网易号：大良牛乳的做法", "https://www.163.com/dy/article/EIK39RV60529DMHP.html")],
   "note": "双皮奶的“发明者”有仁信、民信等多家老店的说法。"},
  {"year": 1957, "when": "1957—1958年", "title": "引进摩拉水牛，建水牛研究所", "text": "1957年，中国从印度引进摩拉水牛，用于改良本地水牛的产奶性能，如今已分布在广西、广东、湖南、湖北、四川、云南等十四个省区。1958年，中国唯一的水牛专业研究机构——水牛研究所在广西南宁成立，此后在人工授精、杂交改良、体外受精、奶肉加工等方面开展研究，现为全国最大的水牛繁育基地。",
   "place": "广西南宁", "lng": 108.37, "lat": 22.82,
   "src": [S("《中国水牛产业》综述：摩拉水牛1957年从印度引进", "https://www.sciengine.com/doi/pdf/B05B19E1F07D4367A15FE8A190C11960"),
           S("中德农业中心：广西水牛研究所（1958年成立）", "https://www.dcz-china.org/?p=14423")]},
  {"year": 1974, "when": "1974年", "title": "引进尼里-拉菲水牛", "text": "1974年，中国从巴基斯坦引进尼里-拉菲水牛，这是乳、肉、役兼用的河流型水牛，现分布在广西、广东、湖南、四川等省区。联合国粮农组织也把摩拉、尼里-拉菲列为著名的专门化奶水牛品种。",
   "place": "广西南宁", "lng": 108.37, "lat": 22.82,
   "src": [S("《中国水牛产业》综述：尼里-拉菲水牛1974年从巴基斯坦引进", "https://www.sciengine.com/doi/pdf/B05B19E1F07D4367A15FE8A190C11960"),
           S("联合国粮农组织：水牛与奶业", "https://www.fao.org/dairy-production-products/dairy/buffaloes/zh")]},
  {"year": 2011, "when": "2010年代初", "title": "2300多万头水牛", "text": "据行业综述，全国共有水牛2300多万头，其中能繁母牛约800万头，经过改良的水牛只有约100万头，不到总数的5%。水牛存栏约占全国牛总存栏的20%，广西居全国首位、云南其次。",
   "place": "广西", "lng": 108.32, "lat": 22.82,
   "src": [S("《中国水牛产业》综述：存栏与地区分布", "https://www.sciengine.com/doi/pdf/B05B19E1F07D4367A15FE8A190C11960")]},
  {"year": 2020, "when": "2020年", "title": "沼泽型与河流型的基因组", "text": "广西大学、中国农业科学院等单位在《国家科学评论》（National Science Review）发表研究，对沼泽型和河流型水牛做全基因组测序，比较两类水牛在驯化中形成的不同性状。据联合国粮农组织统计，2018年全世界存养水牛约2亿头，有20亿人依赖水牛提供的劳力和奶肉产品生活。",
   "place": "广西南宁（广西大学）", "lng": 108.29, "lat": 22.84,
   "src": [S("网易号：与栽培水稻相伴的水牛是如何驯化的（NSR研究介绍）", "https://www.163.com/dy/article/F66QOAQT0512TP34.html")]}
 ]
}
H = [a for a in H if a["animal"] != "水牛"] + [buffalo]
P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("animals", len(H), "milestones", sum(len(a["milestones"]) for a in H))
