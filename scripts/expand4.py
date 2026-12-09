# 第四轮扩充：名菜小吃、后来的果蔬、现代水产养殖。保留在仓库里备查。
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FP, HP, MP = (ROOT / "data" / n for n in ("foods.json", "husbandry.json", "meta.json"))
foods = json.loads(FP.read_text(encoding="utf-8"))
hus = json.loads(HP.read_text(encoding="utf-8"))
meta = json.loads(MP.read_text(encoding="utf-8"))

NEW = [
 {"name":"胡萝卜","cat":"蔬菜","era":"元明","year":1300,"when":"元代","origin":"外来","from":"中亚","route":"西域","place":"北方，后传至南方","lng":116.4,"lat":39.9,"text":"李时珍说胡萝卜“元时始自胡地来，气味微似萝卜，故名”。早期传入的是亚洲类型，颜色偏红、紫、黄，先在北方种植，再传到中部和南方。"},
 {"name":"麻婆豆腐","cat":"器具与习惯","era":"清","year":1862,"when":"1862年","origin":"本土","place":"成都万福桥","lng":104.06,"lat":30.68,"text":"成都万福桥边“陈兴盛饭铺”的老板娘脸上微麻，人称陈麻婆。她给挑油的脚夫烧豆腐，麻辣烫嫩，出了名。1909年的《成都通览》已把陈麻婆豆腐列为成都著名食品。"},
 {"name":"宫保鸡丁","cat":"器具与习惯","era":"清","year":1880,"when":"清光绪年间","origin":"本土","place":"成都（丁宝桢任四川总督）","lng":104.07,"lat":30.67,"text":"丁宝桢1876年由山东巡抚调任四川总督，喜欢吃辣炒鸡丁。他有“太子少保”衔，人称“丁宫保”，这道菜就叫宫保鸡丁。","note":"有起源于山东、四川、贵州等不同说法"},
 {"name":"兰州牛肉面","cat":"主食","era":"民国","year":1915,"when":"1915年","origin":"本土","place":"甘肃兰州","lng":103.83,"lat":36.06,"text":"回族小贩马保子挑担沿街叫卖热锅牛肉面，1919年开店，定下“一清二白三红四绿五黄”的标准：汤清、萝卜白、辣油红、香菜蒜苗绿、面条黄亮。2021年其制作技艺列入国家级非物质文化遗产。"},
 {"name":"海带","cat":"蔬菜","era":"计划经济时期","year":1952,"when":"1950年代","origin":"外来","from":"日本、朝鲜沿海","route":"海路","place":"山东青岛","lng":120.38,"lat":36.07,"text":"中国并不是海带的天然产区，过去主要靠进口。1950年代青岛的科研和养殖单位研究出筏式养殖、夏苗培育和施肥技术，1958年干海带产量达到约6200吨，此后中国发展成世界最大的海带养殖国。"},
 {"name":"螺蛳粉","cat":"主食","era":"改革开放以来","year":1979,"when":"1970年代末","origin":"本土","place":"广西柳州","lng":109.41,"lat":24.33,"text":"柳州夜市摊主把熬螺蛳的老汤和本地米粉结合，加上酸笋、腐竹、花生，成了螺蛳粉。2014年柳州发出第一张袋装螺蛳粉生产许可证，2020年袋装螺蛳粉销售收入约110亿元。"},
 {"name":"小龙虾","cat":"肉食与水产","era":"改革开放以来","year":1995,"when":"1990年代起","origin":"外来","from":"北美（经日本）","route":"海路","place":"湖北潜江、江苏盱眙","lng":112.9,"lat":30.4,"text":"原产北美，约1928—1929年被日本人当作宠物或鱼饵带到南京附近。1980年代以前中国人很少吃，90年代起在湖北、江苏开始捕捞、养殖和上桌，2000年后风靡全国。2018年全国小龙虾养殖产量超过160万吨，四分之三来自稻田里的“稻虾共作”。"},
 {"name":"猕猴桃","cat":"水果与坚果","era":"清","year":1904,"when":"古已有之，1904年走向世界","origin":"本土","place":"湖北宜昌","lng":111.29,"lat":30.7,"text":"《诗经》里的“苌楚”就是野生猕猴桃，唐代已有人在庭院种植。1904年新西兰女教师伊莎贝尔从宜昌带回种子，新西兰人把它驯化成商品水果，1959年改名“kiwifruit”。中国从1978年起才开展全国性的野生资源调查和产业开发。"},
]
names = {f["name"] for f in foods}
foods += [f for f in NEW if f["name"] not in names]

# 新类别：名菜与小吃
if not any(c["name"] == "名菜与小吃" for c in meta["categories"]):
    meta["categories"].append({"name":"名菜与小吃","slug":"dishes","color":"#a0336b","intro":"有名有姓、能追到出处的菜和小吃：从宋代的东坡肉、涮锅、油条，到清代的麻婆豆腐、宫保鸡丁，再到民国的兰州牛肉面和当代的螺蛳粉。"})
DISHES = {"麻婆豆腐","宫保鸡丁","东坡肉","北京烤鸭","兰州牛肉面","螺蛳粉","油条","拨霞供（涮锅）"}
for f in foods:
    if f["name"] in DISHES:
        f["cat"] = "名菜与小吃"

fish = next(a for a in hus if a["slug"] == "fish")
fish["animal"] = "鱼与水产"
if not any("罗非鱼" in m["title"] for m in fish["milestones"]):
    fish["milestones"] += [
     {"year":1928,"when":"约1928—1929年","title":"小龙虾来到中国","text":"克氏原螯虾被日本人作为宠物或饵料带到南京附近，此后在长江中下游野外扩散。","place":"江苏南京","lng":118.8,"lat":32.05},
     {"year":1955,"when":"1950年代","title":"海带全人工养殖","text":"筏式养殖、夏苗培育和施肥技术相继成功，海带养殖从北方推广到南方沿海，带动了中国第一次海水养殖浪潮。","place":"山东青岛","lng":120.38,"lat":36.07},
     {"year":1957,"when":"1957年起","title":"引进罗非鱼","text":"1957年引进莫桑比克罗非鱼，1978年引进尼罗罗非鱼，1983年起养殖奥尼杂交罗非鱼，2000年后形成出口产业。","place":"广东","lng":113.3,"lat":23.1},
     {"year":1990,"when":"1980年代末","title":"对虾养殖热潮与病害","text":"80年代末90年代初，中国对虾养殖年产量约20万吨，居世界前列；1993年病害暴发，次年产量只剩约6万吨。后来引进南美白对虾、改进防病技术，产业才恢复。","place":"山东、辽宁沿海","lng":121.4,"lat":37.5},
     {"year":2000,"when":"2000年后","title":"稻虾共作","text":"在稻田里同时种稻和养小龙虾，小龙虾吃虫和杂草，粪便肥田。2018年稻田养殖已占小龙虾养殖面积的四分之三。","place":"湖北潜江","lng":112.9,"lat":30.4}]
    fish["milestones"].sort(key=lambda m: m["year"])
    fish["techniques"].append({"title":"筏式养殖与稻渔共生","text":"在海上用浮筏吊养海带、贝类，在稻田里养鱼、养虾、养蟹，一块水面或田地同时产出粮食和水产，是现代水产养殖的两大特色。"})
    fish["lead"] += "20世纪以后，海带筏式养殖、罗非鱼、对虾和小龙虾相继兴起。"

claims = {m["claim"] for m in meta["myths"]}
for c, f in [
 ("小龙虾是日军引进来处理尸体的","这是流传很广的谣言。小龙虾约在1928—1929年被日本人当作宠物或鱼饵带到南京附近，后来在野外扩散。"),
 ("宫保鸡丁是丁宝桢在四川发明的","宫保鸡丁的名字来自丁宝桢“太子少保”的官衔，这一点没有争议；但这道菜起源于山东、四川还是贵州，各地说法不一。")]:
    if c not in claims:
        meta["myths"].append({"claim": c, "fact": f})
urls = {s["url"] for s in meta["sources"]}
for s in [
 {"title":"澎湃新闻：麻婆豆腐的来历（1862年）","url":"https://www.thepaper.cn/newsDetail_forward_10845810"},
 {"title":"北京晚报：宫保鸡丁的前身“丁家鸡”","url":"https://www.visitbeijing.com.cn/article/47QriSr5I9l"},
 {"title":"中新网：兰州牛肉面与马保子","url":"https://www.chinanews.com.cn/m/sh/2019/06-21/8870885.shtml"},
 {"title":"人民日报：螺蛳粉“三个百亿”产业","url":"https://www.chinanews.com.cn/cj/2021/06-18/9501855.shtml"},
 {"title":"凤凰网：小龙虾从日本到中国","url":"https://finance.ifeng.com/a/20170824/15602933_0.shtml"},
 {"title":"现代食品科技：2018年小龙虾养殖数据","url":"https://xdspkj.ijournals.cn/xdspkj/article/pdf/20200341"},
 {"title":"20世纪50年代中国海带养殖技术体系的建立","url":"https://search.napstic.cn/literature/periodical/010gjny202402001"},
 {"title":"FAO：中国海带人工养殖产量（1946—1958）","url":"https://www.fao.org/4/ab724e/AB724E01.htm"},
 {"title":"FAO：中国罗非鱼产业（1957年引进）","url":"https://www.fao.org/fi/static-media/MeetingDocuments/TiLV/p3.pdf"},
 {"title":"刘瑞玉等：我国对虾养殖的现状与问题","url":"https://core.ac.uk/download/71567278.pdf"},
 {"title":"新京报：猕猴桃的百年之旅","url":"https://www.bjnews.com.cn/detail/1788995908019885.html"},
 {"title":"澎湃新闻：丝绸之路带来的食物（胡萝卜等）","url":"https://www.thepaper.cn/newsDetail_forward_1862656"}]:
    if s["url"] not in urls:
        meta["sources"].append(s)

FP.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in sorted(foods, key=lambda x: x["year"])) + "\n]\n", encoding="utf-8")
HP.write_text(json.dumps(hus, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
MP.write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(len(foods), "条食物；水产节点", len(fish["milestones"]), "；来源", len(meta["sources"]))
