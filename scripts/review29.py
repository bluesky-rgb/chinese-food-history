#!/usr/bin/env python3
"""第二十九轮：扩写过短条目（辣椒、葡萄酒、拨霞供、散茶冲泡、鼎与列鼎、大麦），补出处。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
UP = {

 "辣椒（番椒）": dict(
  year=1600, when="明末传入，清康熙年间始见食用记载",
  text="辣椒原产美洲，明末传入中国。传入后的第一个百年里，它只被当作奇花异草种在园林里观赏，汤显祖《牡丹亭》里也出现过辣椒花。方志里的辣椒记载，最早是康熙十年（1671年）浙江《山阴县志》和康熙二十三年（1684年）湖南《邵阳县志》，但都没说能吃；最早的食用记载是康熙六十年（1721年）贵州《思州府志》：“海椒，俗名辣火，土苗用以代盐”，山区缺盐，土家、苗族先用辣椒代替盐。此后辣椒沿长江上溯，乾隆、嘉庆年间迅速进入湖南、四川、贵州、云南，形成中国最典型的重辣区；最早引种的江浙沿海反倒一直口味清淡。",
  note="常说的“最早记载”是高濂《遵生八笺》（1591年）中的“番椒”条，但有学者指出这一条只见于明末崇祯年间的翻刻本，不见于万历十九年的初刻本，最早记载应是稍晚的《群芳谱》；还有学者据此认为辣椒最早可能经朝鲜半岛传入山东。",
  add=[S("澎湃新闻（曹雨）：中国人是从什么时候开始吃辣的（《思州府志》土苗用以代盐）", "https://www.thepaper.cn/newsDetail_forward_3596538"),
       S("澎湃新闻：中国食辣史——第一个百年辣椒只作观赏", "https://www.thepaper.cn/newsDetail_forward_4040569"),
       S("澎湃新闻（程杰）：我国辣椒起源与早期传播考——最早记载不是《遵生八笺》", "https://www.thepaper.cn/newsDetail_forward_8383960"),
       S("澎湃新闻：《遵生八笺》版本与“番椒”条的真伪", "https://www.thepaper.cn/newsDetail_forward_27299138"),
       S("美食研究：辣椒沿长江上溯，乾嘉时期形成湘川黔重辣区", "https://lyxy.yzu.edu.cn/__local/8/81/D0/2005F05E65B8523020685B5C0E0_5DFCA0E1_362D6.pdf?e=.pdf")]),
 "葡萄酒": dict(
  text="汉代以后西域葡萄酒传入中原，但酿法没有一起传来，所以长期极为珍贵，晋代流传西域葡萄酒“可至十年”不坏。贞观十四年（640年）唐军攻破高昌（今新疆吐鲁番），唐太宗在御苑种下马乳葡萄，并得到当地酒法，“自损益造酒，酒成凡有八色，芳辛酷烈”，颁赐群臣，“京师始识其味”。吐鲁番的唐代遗址里发现过成排外裹厚胶泥的陶缸、大瓮，被认为是酿酒和贮酒的器具。此后宰相魏征也向胡人学酿葡萄酒，河东、陇右以及长安、洛阳一带成为产地，唐代名酒里有河东的“乾和葡萄”。王翰《凉州词》“葡萄美酒夜光杯，欲饮琵琶马上催”写的正是边塞将士的葡萄酒。",
  add=[S("中国作家网：唐代葡萄酒（《唐会要》破高昌得酒法、《博物志》西域葡萄酒可至十年）", "https://www.chinawriter.com.cn/n1/2023/0717/c442005-40036869.html"),
       S("人民周刊：唐太宗平高昌与吐鲁番唐代酿酒陶缸", "https://paper.people.com.cn/rmzk/html/2017-10/13/content_1810615.htm"),
       S("澎湃新闻：没了酒唐朝该多寂寞（魏征酿葡萄酒、唐代产地）", "https://m.thepaper.cn/newsDetail_forward_3687447"),
       S("网易：《册府元龟》卷九七〇与河东“乾和葡萄”", "https://m.163.com/dy/article/JM38B3G80521SD3U.html")]),
 "拨霞供（涮锅）": dict(
  when="南宋理宗年间（13世纪中叶）",
  text="南宋泉州人林洪有一年冬天去武夷山拜访隐士止止师，路上大雪，捡到一只滑下山崖的野兔，却找不到厨子。止止师教他：桌上放个风炉，架上汤锅，用酒、酱、椒、桂调好蘸汁，把兔肉切成薄片，等汤开了用筷子夹着在汤里涮熟，蘸汁吃。林洪觉得汤涌肉红像晚霞，写下“浪涌晴江雪，风翻晚照霞”，给它取名“拨霞供”，收进《山家清供》，还注明“羊肉亦可”，这就是涮羊肉的早期样子。火锅的器具出现得更早：2015年江西南昌海昏侯墓出土了一件西汉青铜火锅，炭盘里有炭迹，锅里还有板栗残留。到清代，乾隆年间的千叟宴摆了上千个火锅；袁枚却嫌火锅吵闹、菜易煮老，很不喜欢。川渝麻辣火锅则要到清道光年间才见于宴席。",
  add=[S("澎湃新闻：涮羊肉究竟源自何方（林洪武夷山拨霞供、“羊肉亦可”）", "https://www.thepaper.cn/newsDetail_forward_9707291"),
       S("澎湃新闻：海昏侯墓出土西汉青铜火锅", "https://www.thepaper.cn/newsDetail_forward_10236537"),
       S("澎湃新闻：林洪爱火锅、袁枚厌火锅与千叟宴", "https://m.thepaper.cn/baijiahao_10682698"),
       S("新民周刊：川渝火锅道光年间才出现", "https://img1.xinmin.cn/xmzk/2024-01-29/730129.pdf"),
       S("豆瓣：《山家清供》目录（含拨霞供）", "https://book.douban.com/subject/25797851/")]),
 "散茶冲泡": dict(
  text="唐宋人喝的是团饼茶：唐代碾末煎煮，宋代碾末点茶，制作费工。元代已渐渐摒弃加葱姜盐混煮的喝法，开始“清饮”。明初贡茶仍沿宋制做成大小龙团。洪武二十四年（1391年）九月，朱元璋以“重劳民力”为由下诏“罢造龙团，惟采芽茶以进”，史称“废团兴散”。明人沈德符说，从此人们只取初萌的嫩芽，“汲泉置鼎，一瀹便啜，遂开千古茗饮之宗”。到成化年间，丘濬说只有闽广还用末茶，叶茶已遍及全国。冲泡法也带动了茶具的变化：宜兴紫砂壶、景德镇白瓷茶盏兴起，取代了宋代点茶用的黑釉盏；万历年间的书里已辑录了九十多种名茶。",
  add=[S("新京报：朱元璋“废团兴散”与丘濬、《事物绀珠》97种名茶", "https://www.bjnews.com.cn/detail/174579558519010.html"),
       S("中国社会科学网：饮茶方式历史变革与茶文化发展（元代清饮、明代瀹饮）", "https://www.cssn.cn/dfpd/djbd/202506/t20250619_5880405.shtml"),
       S("澎湃新闻：沈德符《野获编补遗》“遂开千古茗饮之宗”", "https://m.thepaper.cn/newsDetail_forward_22761301"),
       S("巴士的报：散茶普及与紫砂壶、白瓷取代黑釉盏", "https://www.bastillepost.com/hongkong/article/16349404-%e5%94%90%e5%ae%8b%e4%ba%ba%e3%80%8c%e5%90%83%e8%8c%b6%e3%80%8d%ef%bc%8c%e6%88%91%e5%80%91%e3%80%8c%e5%96%9d%e8%8c%b6%e3%80%8d%ef%bc%8c%e5%b7%ae%e4%ba%86%e4%b8%80%e5%80%8b%e6%9c%9d%e4%bb%a3"),
       S("台湾工艺季刊：明代时大彬紫砂壶与宣德白瓷茶盏", "https://themefile.culture.tw/ntcri/quarterly/files/d85be716-5eed-487d-862d-ff4bf1949a99.pdf")]),
 "鼎与列鼎": dict(
  text="鼎最早是带支脚的炊器，考古所见最早的陶鼎出自裴李岗文化；河南偃师二里头遗址出土过一件距今3500多年的青铜平底圆鼎。商代后期青铜鼎大量出现，后母戊鼎重达832.84公斤。商周墓里的铜鼎常存有牛、羊、猪、鱼、鸡的遗骨，说明鼎主要用来煮肉、盛肉：煮肉的叫镬鼎，盛熟肉的叫升鼎，盛调料的叫羞鼎。西周以后鼎、簋成为礼器的核心，鼎用奇数、簋用偶数，形成“列鼎”制度，何休注《公羊传》说“天子九鼎，诸侯七，卿大夫五，元士三”。考古也印证了这一点：山西晋侯墓地出土五件大小递减的晋侯苏鼎，河南三门峡虢国墓地出土七件虢仲列鼎，安徽淮南武王墩楚墓出土九件升鼎配八件簋。“钟鸣鼎食”“问鼎”“定鼎”等词都由此而来。",
  add=[S("中国社会科学网（人民日报）：青铜食器 钟鸣鼎食（二里头圆鼎、后母戊鼎、列鼎制度）", "https://cssn.cn/kgxc/kgxc_kgsb/202207/t20220728_5431295.shtml"),
       S("澎湃新闻：虢国墓地虢仲列鼎", "https://www.thepaper.cn/newsDetail_forward_15377548"),
       S("北京日报（央视）：武王墩楚墓九鼎八簋", "https://news.bjd.com.cn/2025/02/02/11054554.shtml"),
       S("大众新闻：镬鼎、升鼎、羞鼎与裴李岗陶鼎", "https://m.dzplus.dzng.com/share/general/0/NEWS3325726HARAGOOWMLHWV"),
       S("人民日报客户端：鼎内存牛羊猪鱼鸡遗骨", "https://www.peopleapp.com/article/5073870/4968419")]),
 "大麦": dict(
  text="大麦约一万年前在西亚“新月沃地”驯化，是人类最早的栽培谷物之一。它传到中国的时间可能很早：陕西西安米家崖遗址约5000年前的陶器残留物显示，当时人用黍、大麦、薏苡和块茎一起酿造啤酒，研究者推测大麦最初也许是为了酿酒而传入中原的，三千年后才成为农业的一部分。大麦耐寒耐旱，能在海拔4200米左右种植，约公元前1600年起帮助农业扩展到青海、西藏的高海拔地区。青藏高原的裸大麦就是青稞，炒熟磨粉做糌粑，至今是藏族的主粮；皮大麦则多用来酿酒（啤酒、威士忌）和作饲料。",
  add=[S("Wang et al. 2016，PNAS：米家崖约5000年前的啤酒配方（含大麦）", "https://pubmed.ncbi.nlm.nih.gov/27217567/"),
       S("光明网：啤酒、威士忌、糌粑都离不开大麦（新月沃地驯化、青稞）", "https://m.gmw.cn/toutiao/2026-06/01/content_38803618.htm"),
       S("UCL：大麦约公元前1600年起扩展到青海、西藏高海拔地区", "https://discovery.ucl.ac.uk/id/eprint/10206464/1/Gepa%20Serul-TLY240204revision-ms.pdf")]),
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

# 古籍书目里《遵生八笺》的说明同步修正
M = P.parent / "meta.json"
meta = json.loads(M.read_text(encoding="utf-8"))
def fix(o):
    if isinstance(o, dict):
        if o.get("note") == "养生饮食，最早记载“番椒”":
            o["note"] = "养生饮食；后世翻刻本有“番椒”条，是否初刻本原文有争议"
        for v in o.values(): fix(v)
    elif isinstance(o, list):
        for v in o: fix(v)
fix(meta)
M.write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
