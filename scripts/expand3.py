# 第三轮扩充：新增食物、畜牧节点、蜜蜂专题、菜系图层，并改正两处说法。保留在仓库里备查。
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FP, HP, MP = (ROOT / "data" / n for n in ("foods.json", "husbandry.json", "meta.json"))
foods = json.loads(FP.read_text(encoding="utf-8"))
hus = json.loads(HP.read_text(encoding="utf-8"))
meta = json.loads(MP.read_text(encoding="utf-8"))

NEW_FOODS = [
 {"name":"豆芽","cat":"蔬菜","era":"宋","year":1200,"when":"南宋","origin":"本土","place":"泉州（林洪家乡）","lng":118.6,"lat":24.9,"text":"林洪《山家清供》记录了用黑豆在盆里铺沙、压板、遮光发豆芽的方法，取名“鹅黄豆生”。豆芽不占耕地、冬天也能生，是古人重要的蔬菜补充。"},
 {"name":"金华火腿","cat":"肉食与水产","era":"宋","year":1100,"when":"宋代兴盛","origin":"本土","place":"浙江金华","lng":119.65,"lat":29.08,"text":"用本地“两头乌”猪的后腿，从立冬到立春之间上盐腌制，再经洗晒、整形、发酵，前后约十个月。清初已出口日本和东南亚，1915年在巴拿马万国博览会获奖。","note":"起源年代说法不一，一般认为唐代出现、宋代兴盛"},
 {"name":"油条","cat":"主食","era":"宋","year":1270,"when":"南宋","origin":"本土","place":"临安（杭州）","lng":120.2,"lat":30.25,"text":"南宋《梦粱录》已记载临安有“油炸从食”。“油炸桧”的叫法和痛恨秦桧的传说有关，清人笔记才有明确记载；清末这种早点才传到北方，北方人叫它“油炸鬼”。","note":"与秦桧有关的说法是民间传说"},
 {"name":"北京烤鸭","cat":"肉食与水产","era":"元明","year":1416,"when":"元代宫廷，明代入京","origin":"本土","place":"北京","lng":116.4,"lat":39.9,"text":"元代《饮膳正要》已记载宫廷的“烧鸭子”。明成祖迁都北京后，南方的焖炉烤鸭技术随之进京，便宜坊相传创于1416年；1864年全聚德开业，改用挂炉明火烤制。"},
 {"name":"皮蛋","cat":"肉食与水产","era":"元明","year":1504,"when":"1504年见于记载","origin":"本土","place":"松江（今上海）","lng":121.23,"lat":31.03,"text":"明代松江人宋诩的《竹屿山房杂部》记载了“混沌子”的做法：用炭灰、石灰加盐水敷在蛋上，五到七天后蛋黄蛋白混成一体，这就是皮蛋的雏形。明末又有“牛皮鸭子”，清初叫“变蛋”。"},
 {"name":"菠萝","cat":"水果与坚果","era":"元明","year":1580,"when":"16世纪","origin":"外来","from":"美洲（经南洋）","route":"南海","place":"广东、台湾","lng":113.3,"lat":23.1,"text":"原产南美，16世纪分两路传入：到广东、海南的因为像菠萝蜜，叫“菠萝”；到台湾的因为顶上的叶子像凤尾，叫“凤梨”。"},
 {"name":"啤酒","cat":"饮品","era":"清","year":1903,"when":"1900—1903年","origin":"外来","from":"欧洲","route":"海路","place":"哈尔滨、青岛","lng":120.38,"lat":36.07,"text":"1900年哈尔滨出现了中国最早的啤酒厂；1903年英德商人在青岛合资建厂，就是后来的青岛啤酒。啤酒大规模进入日常生活要到改革开放以后。"},
 {"name":"咖啡","cat":"饮品","era":"清","year":1904,"when":"1904年","origin":"外来","from":"法国传教士（经越南）","route":"越南","place":"云南宾川朱苦拉村","lng":100.57,"lat":25.83,"text":"法国传教士把一株咖啡苗种在朱苦拉村的教堂边，被认为是中国大陆最早的咖啡树。今天云南咖啡的种植面积和产量都占全国98%以上。"},
 {"name":"豆浆成为“摩登饮品”","cat":"饮品","era":"民国","year":1930,"when":"1920—1930年代","origin":"本土","place":"上海等城市","lng":121.47,"lat":31.23,"text":"西方营养学传入后，报刊大力宣传“豆奶”营养，喝豆浆一度成为摩登和“营养救国”的象征，商家还推出了豆奶营养粉。","note":"豆浆本身的起源年代有争议"},
 {"name":"方便面","cat":"主食","era":"计划经济时期","year":1970,"when":"1970年","origin":"外来","from":"日本（1958年发明）","route":"海路","place":"上海","lng":121.47,"lat":31.23,"text":"1970年上海益民四厂用高压蒸面、油炸工艺做出国产第一袋油炸方便面，当年卖出约200万袋。1992年碗装红烧牛肉面在天津问世，此后中国成为全球最大的方便面市场，2013年销量达到462亿份的顶峰。"},
 {"name":"速冻汤圆与水饺","cat":"主食","era":"改革开放以来","year":1991,"when":"1990年代初","origin":"本土","place":"河南郑州","lng":113.65,"lat":34.75,"text":"郑州医生陈泽民受哈尔滨人把饺子冻在室外的启发，改造冰淇淋设备做出速冻汤圆，1992年创办三全食品厂，次年试产速冻水饺。冰箱进入家庭后，速冻食品很快普及。"},
]
names = {f["name"] for f in foods}
foods += [f for f in NEW_FOODS if f["name"] not in names]

FIX = {
 "番薯": "福建商人陈振龙从吕宋（今菲律宾）把番薯藤带回福州，1593年试种成功。番薯耐旱高产，后来在山地和荒年中作用很大。",
 "玉米": "16世纪经陆路和海路传入。起初传播很慢，清代中后期才在山区大面积种植，近代以后成为重要粮食。",
 "地方菜系": "鲁、苏（淮扬）、粤、川四种地方风味在清代大体成型。不过“菜系”一词到1970年代才出现，“八大菜系”的说法最早见于1980年《人民日报》上的一篇文章。",
}
for f in foods:
    if f["name"] in FIX:
        f["text"] = FIX[f["name"]]
    if f["name"] == "地方菜系":
        f["when"] = "清代成型，1980年定名"
        f["note"] = "“菜系”一词1970年代才出现"

# ---- 畜牧 ----
def animal(name):
    return next(a for a in hus if a["animal"] == name)
cattle = animal("牛")
if not any(m["title"].startswith("牦牛") for m in cattle["milestones"]):
    cattle["milestones"] += [
     {"year":-1750,"when":"约3750年前","title":"牦牛驯养","text":"家牦牛最早的考古证据来自拉萨河谷，遗传学研究认为驯化可能更早，地点很可能在西藏东南部的昌都一带。","place":"西藏拉萨河谷","lng":91.1,"lat":29.65},
     {"year":-500,"when":"约2500年前","title":"牦牛、黄牛、犏牛同养","text":"西藏山南邦嘎遗址的牛骨显示，当时高原牧民已普遍饲养牦牛、黄牛，以及两者杂交的犏牛。","place":"西藏山南","lng":91.7,"lat":29.0}]
    cattle["milestones"].sort(key=lambda m: m["year"])
    cattle["techniques"].append({"title":"牦牛与犏牛","text":"青藏高原的牧民驯养了耐寒耐缺氧的牦牛，又让牦牛和黄牛杂交得到犏牛。犏牛产奶多、性情温顺，至今仍是高原畜牧的重要畜种。"})
    cattle["lead"] = cattle["lead"].replace("吃牛肉、喝牛奶的大规模普及则是近几十年的事。", "在青藏高原，牧民还驯养了牦牛。吃牛肉、喝牛奶的大规模普及则是近几十年的事。")

horse = animal("马")
if not any("安骥集" in m["title"] for m in horse["milestones"]):
    horse["milestones"] += [
     {"year":880,"when":"唐末","title":"《司牧安骥集》","text":"李石编撰，是现存最早的马医专书，原书已失传，今天只能看到明代重刊本。","place":"长安","lng":108.9,"lat":34.3},
     {"year":1608,"when":"1608年","title":"《元亨疗马集》","text":"安徽兽医喻仁、喻杰兄弟编成，附《疗牛集》，配有112幅图，是中兽医最有影响的著作之一。","place":"安徽","lng":117.3,"lat":30.5}]
    horse["milestones"].sort(key=lambda m: m["year"])
    horse["techniques"].append({"title":"中兽医","text":"从唐代的《司牧安骥集》到明代的《元亨疗马集》，古人积累了相马、针灸、草药治疗马牛疾病的整套经验。"})

pig = animal("猪")
if not any("两头乌" in m["title"] for m in pig["milestones"]):
    pig["milestones"].append({"year":1100,"when":"宋代起","title":"两头乌与火腿","text":"金华一带用酿酒剩下的酒糟喂猪，猪肥肉美；用本地“两头乌”猪的后腿腌制的金华火腿闻名全国。","place":"浙江金华","lng":119.65,"lat":29.08})
    pig["milestones"].sort(key=lambda m: m["year"])

poultry = animal("家禽")
if not any("填鸭" in m["title"] for m in poultry["milestones"]):
    poultry["milestones"].append({"year":1761,"when":"清中期","title":"北京填鸭","text":"乾隆年间，宫廷把潮白河一带的“白河蒲鸭”迁到玉泉山放养；后来北京发展出人工填喂的“填鸭”，专供烤鸭。","place":"北京玉泉山","lng":116.25,"lat":39.99})
    poultry["milestones"].sort(key=lambda m: m["year"])
    poultry["techniques"].append({"title":"填鸭","text":"出栏前十几天把饲料团直接填进鸭子嘴里，让鸭子快速长膘，皮下脂肪均匀，烤出来皮脆肉嫩。北京鸭就是这样育成的专用品种。"})

if not any(a["animal"] == "蜜蜂" for a in hus):
    hus.append({"animal":"蜜蜂","slug":"bee","color":"#b8860b","lead":"蜂蜜是蔗糖普及以前最重要的甜味来源之一。中国是人工养蜂最早的国家之一，东汉的姜岐被称为“养蜂鼻祖”。近代引进西方蜜蜂和活框蜂箱后，养蜂业迅速扩大，今天中国是世界上最大的蜂蜜生产国。","techniques":[
     {"title":"收捕野蜂","text":"早期养蜂人把野生蜂群收进木桶、竹篓或墙洞里饲养，割取蜂蜜，这种半野生的饲养方式在山区沿用至今。"},
     {"title":"活框蜂箱与摇蜜机","text":"近代引进可以抽出巢框的活框蜂箱、摇蜜机、隔王板等工具，不必毁巢就能取蜜，产量大增。"},
     {"title":"中蜂与意蜂","text":"本土的中华蜜蜂耐寒，七到九摄氏度就能出巢，适合山区分散的蜜源；引进的意大利蜜蜂个大产蜜多，适合平原大面积花期。两者也存在竞争，中蜂分布区曾大幅缩小。"},
     {"title":"转地放蜂与授粉","text":"养蜂人追着花期南北转场放蜂。蜜蜂授粉还能明显提高水果、蔬菜和油料作物的产量。"}],
     "milestones":[
     {"year":150,"when":"东汉","title":"姜岐养蜂","text":"姜岐在今甘肃天水收集野生蜂群集中饲养，还收了数百名徒弟，是有文献记载的最早养蜂人。","place":"甘肃天水","lng":105.7,"lat":34.58},
     {"year":290,"when":"3世纪末","title":"养蜂见于记载","text":"西晋时期的两部文献最早记录了养蜂方法；此前典籍里的“蜂”多是可怕或不祥之物。","place":"洛阳","lng":112.45,"lat":34.6},
     {"year":1915,"when":"20世纪初","title":"引进西方蜜蜂","text":"意大利蜜蜂和新式蜂具传入。1919年出现第一本介绍新法养蜂的中文书，1925年创办第一份养蜂期刊。","place":"河北、北京","lng":116.4,"lat":39.9},
     {"year":2000,"when":"当代","title":"世界最大蜂蜜产地","text":"中国成为世界上产蜂蜜最多的国家，转地放蜂遍布全国。","place":"全国","lng":110.0,"lat":33.0}]})

# ---- 菜系图层、路线、误区、来源、时期简介 ----
meta["routes"]["越南"] = {"label":"经越南（滇越）","from":[105.5,20.6]}
meta["cuisines"] = [
 {"name":"鲁菜","place":"济南、胶东","lng":117.0,"lat":36.65,"formed":"明清","dishes":"糖醋鲤鱼、葱烧海参、九转大肠","text":"明代迁都北京后，宫廷和京城饭庄的厨师多来自山东，鲁菜由此成为北方官府菜的底子。"},
 {"name":"川菜","place":"成都、重庆","lng":104.07,"lat":30.67,"formed":"清代中后期","dishes":"宫保鸡丁、麻婆豆腐、回锅肉","text":"清初“湖广填四川”带来各地移民，辣椒又在乾隆以后普及，四种地方风味中川菜成型最晚。"},
 {"name":"粤菜","place":"广州、潮汕","lng":113.27,"lat":23.13,"formed":"清末","dishes":"白切鸡、烧鹅、早茶点心","text":"广州是长期对外通商口岸，食材来源广，清末民国已有“食在广州”的说法。"},
 {"name":"苏菜（淮扬）","place":"扬州、南京、苏州","lng":119.42,"lat":32.39,"formed":"明清","dishes":"清炖狮子头、大煮干丝、松鼠鳜鱼","text":"运河与盐商带来的财富造就了精细讲究的淮扬菜，清代扬州的筵席闻名全国。"},
 {"name":"浙菜","place":"杭州、宁波、绍兴","lng":120.16,"lat":30.27,"formed":"南宋起","dishes":"西湖醋鱼、东坡肉、龙井虾仁","text":"南宋定都临安，北方饮食与江南物产融合，许多杭帮菜的传说都追溯到这一时期。"},
 {"name":"闽菜","place":"福州、闽南","lng":119.3,"lat":26.08,"formed":"清末民初","dishes":"佛跳墙、荔枝肉、沙茶面","text":"擅长海鲜和汤菜。民国初年北京的大饭庄“忠信堂”就以闽菜出名。"},
 {"name":"湘菜","place":"长沙、湘西","lng":112.94,"lat":28.23,"formed":"清代","dishes":"剁椒鱼头、辣椒炒肉、腊味合蒸","text":"湖南是辣椒最早普及的地区之一，烟熏腊味和酸辣是湘菜的底色。"},
 {"name":"徽菜","place":"徽州（今黄山）","lng":118.33,"lat":29.72,"formed":"明清","dishes":"臭鳜鱼、毛豆腐、徽州刀板香","text":"随着明清徽商走遍全国，徽州菜馆开到了各大商埠。"}]
m_claims = {m["claim"] for m in meta["myths"]}
for claim, fact in [
 ("“八大菜系”自古就有","“菜系”一词1970年代才出现，“八大菜系”的说法最早见于1980年的报刊。各地风味在清代就已成型，但“八大”的划分是现代才定下来的。"),
 ("清代人口暴涨全靠番薯和玉米","这个说法流传很广，但有研究认为，美洲粮食作物在清代传播很慢，大规模推广主要发生在近代以后，与清中期的人口增长关系有限。")]:
    if claim not in m_claims:
        meta["myths"].append({"claim": claim, "fact": fact})
for e in meta["eras"]:
    if e["name"] == "清":
        e["summary"] = "辣椒从贵州进入日常饮食，番薯、玉米开始在山区推广，四种主要地方风味大体成型。19世纪后期，西餐、啤酒、咖啡随通商口岸进入中国。"
    if e["name"] == "改革开放以来":
        e["summary"] = "包产到户让粮食和副食品快速增产，1993年粮票取消。蔬菜大棚让北方冬天也有新鲜蔬菜，速冻食品、方便面、洋快餐和外卖相继改变了城市人的吃饭方式；2025年全国肉类产量首次超过1亿吨。"
src_urls = {s["url"] for s in meta["sources"]}
for s in [
 {"title":"中华读书报：“八大菜系”说法的由来（1980年汪绍铨文章）","url":"https://finance.sina.cn/cj/2024-01-20/detail-inaeerav9401850.d.html"},
 {"title":"读书：美洲作物的中国故事（李昕升）","url":"https://m.huxiu.com/article/334904.html"},
 {"title":"关键评论网：皮蛋最早见于《竹屿山房杂部》","url":"https://www.thenewslens.com/article/128545"},
 {"title":"中国非遗网：烤鸭技艺（便宜坊1416年、全聚德1864年）","url":"https://www.ihchina.cn/news_1_details/14657.html"},
 {"title":"中国时报：油条与“油炸桧”的文献","url":"https://www.chinatimes.com/cn/newspapers/20190728000195-260508"},
 {"title":"浙江文旅：金华火腿","url":"https://ct.zj.gov.cn/art/2019/7/27/art_1663786_36151787.html"},
 {"title":"中新网：林洪《山家清供》的拨霞供与豆芽","url":"https://www.chinanews.com/cul/2014/05-20/6192193.shtml"},
 {"title":"Tsingtao Brewery（1903年创立）","url":"https://en.wikipedia.org/wiki/Tsingtao_Brewery"},
 {"title":"扬州大学《美食研究》：朱苦拉咖啡百年","url":"https://lyxy.yzu.edu.cn/__local/8/F4/43/AC0D26E8D984046AE6F8A88F684_1A9C36D0_3632D.pdf?e=.pdf"},
 {"title":"工商时报：豆浆与民国“营养救国”","url":"https://www.ctee.com.tw/news/20260125700013-431001"},
 {"title":"中国热带农业科学院：菠萝传入中国","url":"https://www.catas.cn/contents/8/242753.html"},
 {"title":"新民周刊：中国方便面简史","url":"https://img1.xinmin.cn/xmzk/2020-08-31/450831.pdf"},
 {"title":"界面新闻：第一颗速冻汤圆与三全","url":"https://www.jiemian.com/article/8008490.html"},
 {"title":"科技日报：姜岐与中国养蜂","url":"https://digitalpaper.stdaily.com/http_www.kjrb.com/kjwzb/images/2024-12/13/03/KJWZB2024121303.pdf"},
 {"title":"中蜂与意蜂的传粉差异（生物多样性）","url":"https://www.biodiversity-science.net/CN/Y2023/V31/I5/22528"},
 {"title":"科学通报：牦牛驯化研究进展","url":"https://www.sciengine.com/doi/pdf/E58E86FD0DBB4E9F911019CA3622197C"},
 {"title":"科学网：邦嘎遗址牦牛、黄牛、犏牛","url":"https://www.iikx.com/news/progress/26740.html"},
 {"title":"Yuan Heng Liao Ma Ji（元亨疗马集，1608）","url":"https://purplecloudinstitute.com/?p=1114"}]:
    if s["url"] not in src_urls:
        meta["sources"].append(s)

FP.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in sorted(foods, key=lambda x: x["year"])) + "\n]\n", encoding="utf-8")
HP.write_text(json.dumps(hus, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
MP.write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(len(foods), "条食物；", len(hus), "种畜牧专题；", len(meta["cuisines"]), "个菜系；", len(meta["sources"]), "条来源")
