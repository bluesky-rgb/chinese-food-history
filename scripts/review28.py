#!/usr/bin/env python3
"""第二十八轮：扩写过短条目（柑橘、胡床、茶、蔗糖、荔枝、五果），补出处。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
UP = {

 "柑橘": dict(
  text="柑橘家族的起源一直有争论。2018年《自然》发表的一项研究分析了60种柑橘的基因组，认为柑橘属在距今800万到600万年前快速分化，起源于喜马拉雅山东南麓一带。2023年华中农业大学徐强团队在《自然·遗传学》发表研究，认为最早的柑橘属物种大约800万年前出现在今天的中国中南部。枳、金柑和柑橘属都原产中国，野生资源极为丰富。先秦时屈原写《橘颂》赞美橘树“受命不迁，生南国兮”；《晏子春秋》说“橘生淮南则为橘，生于淮北则为枳”。今天柑橘在140多个国家和地区种植，中国的面积和产量都居世界第一。",
  note="柑橘属的起源地有喜马拉雅山东南麓和中国中南部两种说法，目前仍有争论。",
  add=[S("Wu et al. 2018，Nature：柑橘属的起源与演化（中新世晚期东南亚快速辐射）", "https://www.doi.org/10.1038/nature25447"),
       S("Science News：最早的柑橘可能来自中国南方（2023年《自然·遗传学》）", "https://www.sciencenews.org/article/first-citrus-fruits-china-origin"),
       S("南华早报：华中农大团队挑战2018年喜马拉雅起源说", "https://www.scmp.com/news/china/science/article/3236950/did-citrus-fruit-originate-china-genetic-scientists-may-have-solved-bitter-debate"),
       S("中国科学（徐强、黄跃、邓秀新）：基于全基因组信息的“柑”“橘”定义与演化", "https://www.sciengine.com/doi/pdf/DD54F376B20C4F5A9C1D4CC22190E4AB")]),
 "胡床": dict(
  when="东汉末传入，宋代垂足坐普及民间",
  text="胡床是从北方游牧民族传入的折叠坐具，类似今天的马扎。《后汉书·五行志》说汉灵帝“好胡服、胡帐、胡床、胡坐、胡饭”，京城贵戚争相效仿；宋人《事物纪原》说胡床就是后来的“交椅”。现存最早的胡床坐像见于敦煌莫高窟北魏第257窟。隋炀帝忌讳“胡”字，把胡床改名“交床”。考古学家李济认为，中国人放弃跪坐，大概源于胡床传入和佛教僧人跏趺坐的影响。唐代是跪坐、盘腿坐与垂足坐并存的时代，高桌、椅子开始在上层社会流行；到宋代，椅凳等高足家具普及到民间，结束了几千年的席地而坐，也让一家人围坐一张高桌吃饭成为可能。交椅携带方便又显身份，后来“第一把交椅”就成了地位的代名词。",
  add=[S("中国非物质文化遗产网：汉灵帝好胡床与敦煌北魏257窟胡床坐像", "https://www.ihchina.cn/art/detail/id/10363.html"),
       S("朱大渭：中古汉人由跪坐到垂脚高坐（引李济《跪坐蹲居与箕踞》）", "https://www.sohu.com/a/424150513_466973"),
       S("爱思想（扬之水）：家具史中若干细节的考证（唐代低型与高型家具并行）", "https://www.aisixiang.com/data/89266.html"),
       S("澎湃新闻：古代“头把交椅”有多金贵（交椅前身是胡床）", "https://thepaper.cn/newsDetail_forward_32822853"),
       S("看中国：宋代高足家具普及民间，结束席地而坐", "https://www.aboluowang.com/2021/1007/1656334.html")]),
 "茶": dict(
  text="西汉王褒《僮约》（公元前59年）写奴仆要“烹荼尽具”“武阳买荼”，这是关于茶的最早文字记载，说明当时四川已有买茶、煮茶的风气。2016年，中国科学院吕厚远团队在《科学报告》发表研究：在西安汉景帝刘启（前188—前141年）阳陵的陪葬坑中发现了茶叶遗存，这是世界上已知最早的茶叶实物，说明两千一百多年前西汉皇室已经饮茶；西藏阿里故如甲木墓地约公元200年的遗存中也检测到茶，说明茶早在汉代就经高原丝路传到西藏西部，比文成公主带茶入藏的传说早约450年。不过也有学者指出，汉代的茶可能是和其他配料一起煮成药汤，未必是后来意义上的“喝茶”。",
  add=[S("Lu et al. 2016，Scientific Reports：最早的茶叶与青藏高原丝路", "https://pmc.ncbi.nlm.nih.gov/articles/4704058"),
       S("Phys.org：汉景帝陵出土世界最早茶叶（最早文字记载为公元前59年）", "https://phys.org/news/2016-01-world-oldest-tea-chinese-emperor.pdf"),
       S("NPR：学者对汉代“喝茶”形式的不同看法与文成公主传说", "https://www.npr.org/sections/thesalt/2016/01/26/464437173/worlds-oldest-tea-discovered-in-an-ancient-chinese-emperors-tomb")]),
 "蔗糖": dict(
  when="先秦有柘浆，唐代学印度熬糖法，宋有糖霜，明有白糖",
  text="先秦时南方已种甘蔗，主要榨汁喝（“柘浆”）或生吃，后来把蔗汁晒煮成较浓的“蔗饧”。汉魏时从西域传来块状的“石蜜”，魏文帝曹丕曾拿五饼“西国石蜜”向孙权夸耀。贞观二十一年（647年）唐太宗派人到印度摩揭陀国学习熬糖法，回国后令扬州照法制作，据说品质胜过印度。季羡林在一张敦煌残卷背面读出了印度制“煞割令”（糖）的方法，写成巨著《糖史》。北宋已有固体的“糖霜”，南宋王灼《糖霜谱》专记四川遂宁的冰糖制法，但宋人日常吃的“沙糖”多还是湿软的糖浆。明代宋应星《天工开物·甘嗜》记载了用黄泥水淋糖脱色制白糖的方法；明清时福建、广东、四川等地大片专业种蔗，糖由海路远销江浙。",
  add=[S("新京报：季羡林《糖史》自序（先秦有“柘”、唐太宗遣使学熬糖法、敦煌残卷）", "https://www.bjnews.com.cn/detail/1773647289169492.html"),
       S("人民周刊：丝路“糖史”（柘浆、蔗饧与曹丕赠孙权西国石蜜）", "https://paper.people.com.cn/rmzk/html/2017-06/30/content_1788811.htm"),
       S("澎湃新闻（孟晖）：宋人的沙糖与王灼《糖霜谱》", "https://www.thepaper.cn/newsDetail_forward_4500697"),
       S("新民晚报：唐太宗学熬糖法后令扬州仿制，胜过印度", "https://xmwb.xinmin.cn/xmwbusa/resfile/2014-07-03/B09/B09.pdf"),
       S("爱思想（赵国壮）：中国糖业经济的“明清变革”", "https://www.aisixiang.com/data/121868.html"),
       S("中山大学学报：中国古代蔗糖科学技术的经典——评《甘嗜》", "https://xuebaozr.sysu.edu.cn/rc-pub/front/front-article/download/43657379/lowqualitypdf/中国古代蔗糖科学技术的经典——评《甘嗜》蔗糖部分.pdf")]),
 "荔枝": dict(
  when="战国岭南已种，汉代进贡，唐代因杨贵妃闻名",
  text="战国时岭南丘陵间已广泛种植荔枝。《西京杂记》说南越王赵佗向汉高祖进献荔枝，汉高祖回赠葡萄锦四匹。东汉时南海进贡新鲜龙眼、荔枝，沿途“十里一置，五里一堠”，奔走险阻，死者相继，元兴元年（105年）才下令罢贡。巴蜀也很早就有荔枝，《华阳国志》记僰道、江阳一带产荔枝。唐代张九龄作《荔枝赋》，说它“百果之中，无一可比”；杨贵妃嗜荔枝，杜牧“一骑红尘妃子笑，无人知是荔枝来”让这件事家喻户晓。宋代竹筒密封等保鲜法已能短途运送鲜荔枝；蔡襄写成《荔枝谱》，推福建荔枝为天下第一。",
  note="杨贵妃所吃荔枝来自岭南还是涪州（今重庆涪陵）至今有争论：唐人多说岭南，宋以后多说涪州。",
  add=[S("凤凰网：两千多年来想让荔枝“一骑红尘”有多难（赵佗献荔枝）", "https://news.ifeng.com/c/8k89dAOtqUN"),
       S("人民日报客户端（贾雪枫）：四川荔枝栽培的文献与文物实证（东汉罢贡）", "https://www.peopleapp.com/rmharticle/30019707490"),
       S("澎湃新闻（于赓哲、王昊斐）：唐天宝荔枝贡来源献疑", "https://m.thepaper.cn/baijiahao_31117911"),
       S("西南石油大学学报：杨贵妃所嗜荔枝贡地涪州说", "https://html.rhhz.net/XNSYDXXBSKB/HTML/2016-5-86.htm"),
       S("澎湃新闻：宋代竹筒密封保鲜荔枝", "https://www.thepaper.cn/newsDetail_forward_1396299")]),
 "桃、李、杏、枣、栗": dict(
  text="《黄帝内经》说“五谷为养，五果为助”，五果指桃、李、杏、枣、栗，都是中国原产的果树。桃的驯化地长期不明，2014年浙江省考古研究所郑云飞与多伦多大学Gary Crawford等在《PLOS ONE》发表研究，根据长江下游多处遗址出土的桃核，认为桃在约7500年前就开始在这里与野生祖先分化，后来经丝绸之路传到波斯和欧洲。2024年的一项研究则在河南淇河流域的新石器遗址中找到了先民栽培、利用枣的证据。果树驯化往往靠长期无意识的选择慢慢完成，在中国大约从新石器晚期就开始了。",
  note="云南昆明还发现过260万年前、与现代栽培桃十分相似的桃核化石，说明桃可能在人类驯化以前就已长出可食的果肉。",
  add=[S("ScienceDaily：桃约7500年前在长江下游驯化（Zheng、Crawford等，PLOS ONE）", "https://sciencedaily.com/releases/2014/09/140906093100.htm"),
       S("Genome re-sequencing reveals the evolutionary history of peach fruit edibility（昆明桃核化石）", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6302090/"),
       S("Li et al. 2024，Scientific Reports：淇河流域新石器时代枣的栽培", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10821880"),
       S("Fuller et al.：亚洲果树驯化的无意识选择", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6954012")]),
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







