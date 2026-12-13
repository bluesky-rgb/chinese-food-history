#!/usr/bin/env python3
"""第三十七轮：扩写过短条目（酥油茶、家鸡、筷子、狗、地方菜系），补出处。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
UP = {

 "酥油茶": dict(
  text="2016年，中科院吕厚远团队在《科学报告》发表研究：在西安汉景帝阳陵陪葬坑里鉴定出约2100年前的茶叶，是已知最早的茶叶实物；又在西藏阿里故如甲木墓地发现约1800年前的茶叶残留，说明茶在公元200年前后就已越过青藏高原，比文献记载早了几百年，也证明丝绸之路有一条支线经过西藏西部。故如甲木的茶与大麦等植物混在一起，研究者认为当时的吃法可能类似传统酥油茶——把茶和盐、糌粑或姜混在一起，这在中亚寒冷山区很常见。也有学者提醒，汉代的“茶”未必是后世意义上的饮茶，也可能和别的东西一起煮成药汤。唐代茶叶输入吐蕃大体经历三个阶段：起初数量有限，后来输入量渐大，到唐后期吐蕃社会用茶已经相当普遍；除了民间往来，吐蕃还从南诏以官方形式获得茶叶。高原上以青稞、牛羊肉和奶为主，茶能解油腻、助消化，再加上牦牛的酥油和盐，在长筒里反复捣打成酥油茶，成了藏族人的日常饮品。此后历代的茶马互市，又使内地茶叶大量入藏。",
  add=[S("Nature：Earliest tea as evidence for one branch of the Silk Road（正文）", "https://www.nature.com/articles/srep18955"),
       S("NPR：汉帝陵中发现世界最古老茶叶（故如甲木茶与酥油茶的推测、学者质疑）", "https://www.npr.org/sections/thesalt/2016/01/26/464437173/worlds-oldest-tea-discovered-in-an-ancient-chinese-emperors-tomb"),
       S("唐代茶叶输入吐蕃的三个阶段（期刊论文摘要）", "https://nose.cbpt.cnki.net/portal/journal/portal/client/paper/90efb23a0b13898daf4fc820f9d72b89"),
       S("西藏研究（2024）：饮食人类学与酥油茶", "https://xzyj.cbpt.cnki.net/portal/journal/portal/client/paper/f7d6218024e4cb348e1066243e8204dd")]),
 "家鸡": dict(
  text="2020年发表在《细胞研究》上的一项研究，分析了世界各地863只家鸡和野生原鸡的全基因组，发现全球家鸡几乎都起源于红原鸡的滇南亚种，这个亚种今天主要分布在中国西南、缅甸北部和泰国北部。2022年，彼得斯、拉森等人在《美国国家科学院院刊》发表研究，重新检验了89个国家600多处遗址报告的鸡骨，认为过去所谓“一万年前在中国、东南亚或印度驯化”的说法都站不住，能确认的最早家鸡出现在约公元前1650至前1250年的泰国中部。研究者认为，鸡最初是被稻米和小米等谷物吸引而走近人类村落的，驯化与稻作农业的扩张密切相关。中国动物考古学家的研究显示，中国境内能确认的家鸡出现在距今约3300年的河南，也就是商代晚期。鸡传到欧洲则要到约公元前800年。今天鸡是世界上数量最多的家养动物。",
  note="中国学者对“东南亚起源”有不同意见，认为云南也应是关键地区，相关讨论仍在继续。",
  add=[S("澎湃新闻：基因研究和考古发现锁定家鸡起源（2020年《细胞研究》滇南亚种）", "https://www.thepaper.cn/newsDetail_forward_31874333"),
       S("Peng et al. 2022，PNAS来信：家鸡起源的缺失一环", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9636945"),
       S("袁靖：中国古代家养动物的动物考古学研究（距今约3300年出现鸡）", "https://www.sciengine.com/doi/pdfView/F2CD949D48AB4536AB444FE27E852887"),
       S("慕尼黑大学：稻作吸引了鸡（鸡约公元前800年进入欧洲）", "https://www.lmu.de/en/newsroom/news-overview/news/tempting-rice.html")]),
 "筷子": dict(
  text="筷子古称“箸”，先秦也叫“梜”。安阳殷墟1005号墓出土了6支铜箸，《韩非子》也记载“纣为象箸，而箕子怖”，大臣箕子从纣王用象牙筷子看出了奢靡亡国的苗头。但商周时吃饭的主要工具是手和勺（匕），筷子用途有限。《礼记·曲礼》说“饭黍毋以箸”，吃黍饭不能用筷子；“羹之有菜者用梜，其无菜者不用梜”，羹里有菜才用筷子夹。《韩非子》还记了一个故事：鲁哀公赐孔子桃子和黍饭，黍饭本是用来擦桃毛的，孔子却先把黍饭吃了——可见当时饭多半是用手抓着吃的。直到唐代，北方人吃的“饭”还常是煮成糊状的谷物，诗文里多写用勺舀饭；随着面条、炒菜等更适合用筷子夹的食物普及，筷子才逐渐成为主要餐具。“箸”改称“筷”起于明代江南：陆容《菽园杂记》说，吴中民间忌讳多，船家行船忌说“住”（与“箸”同音），便反其意把箸叫作“快儿”，后来加上竹字头成了“筷”。筷子还传到朝鲜半岛、日本、越南，形成东亚的“筷子文化圈”。",
  note="江苏高邮龙虬庄遗址出土过距今五六千年的骨棒，常成对放在碗钵下，有人认为是骨箸，但用途还有争议；也有学者认为考古所见的筷子最早只能追溯到春秋时期。",
  add=[S("儒家网（张竞《餐桌上的中国史》）：筷子是何时起源的？", "https://www.rujiazg.com/article/24010"),
       S("网易：《礼记》饭黍毋以箸与陆容《菽园杂记》“快儿”", "https://c.m.163.com/news/a/LD42FN9305566U7S.html"),
       S("王晴佳《筷子》（三联香港版样章）：唐代用勺舀饭与筷子用途的变迁", "https://www.jointpublishing.com/wp-content/uploads/2024/10/9789620449376-text.pdf")]),
 "狗": dict(
  text="狗是人类最早驯化的动物，基因证据表明世界各地的家犬都来自灰狼。中国动物考古学家在河北徐水南庄头遗址发现了一块约1万年前的狗下颌骨，判断依据有三：各项测量数据都比狼小，形态特征接近狗而与狼明显不同，在遗址哺乳动物中所占比例远高于狼。这是中国目前最早的家犬遗存。也有遗传学者根据现代狗的DNA，认为狗约1.5万年前在长江以南驯化，但南方晚更新世遗址很少发现灰狼化石，同时期南方遗址也没有发现狗骨，两种观点仍有矛盾。新石器时代村落里普遍养狗；对河南康家遗址龙山时期狗牙的分析显示，当时的狗多靠人类吃剩的熟谷物为食。先秦时狗既用来看家，也是常见肉食，“六畜”中有狗，祭祀用的狗还专门叫“羹献”；汉初名将樊哙早年就以屠狗为业。",
  add=[S("澎湃新闻（袁靖）：狗是人类最早的家养动物（南庄头三条证据与南方起源说的矛盾）", "https://www.thepaper.cn/newsDetail_forward_1992300"),
       S("中新网：“汪星人”的中国史（南庄头狗下颌骨测量）", "https://www.chinanews.com.cn/m/cul/2016/06-01/7891109.shtml"),
       S("南华早报：康家遗址的狗以人类熟食残渣为食", "https://mcdn.i-scmp.com/news/people-culture/trending-china/article/3262396/scientists-find-feeding-domesticated-dogs-ancient-china-human-food-may-be-tradition-old-time"),
       S("Sterckx（剑桥）：祭祀用狗称“羹献”", "https://cambridge.org/core/services/aop-cambridge-core/content/view/9E8030BBEA65BF0F26E4B9D9351D386D/9781108428156c2_46-63.pdf/animal-to-edible.pdf")]),
 "地方菜系": dict(
  text="地方风味古已有之，但“菜系”这个词很年轻。1983年《人民日报》一篇文章说“近20年，才出现‘菜系’的提法”；1984年《中国烹饪》的文章说它是“20世纪70年代才出现的名称”。1970年代商业部组织编写《中国菜谱》时，提出鲁、川、淮扬、粤“四大菜系”。1980年，汪绍铨在《财贸战线报》发表《我国的八大菜系》，把山东、四川、江苏、浙江、广东、湖南、福建、安徽并称八大菜系，这是现有文献中最早的“八大菜系”记录，同年6月《人民日报》“小常识”栏目也刊登了他的这篇文章。此后“四大”“五大”“十大”说法并存，后来才逐渐定型为鲁、川、苏、粤、湘、徽、浙、闽八大菜系；辽菜等名称更是1980年代才出现。菜系形成离不开物产、文化和商业：鲁菜沿运河码头兴起，明清时山东厨师掌管北京大批饭庄，因而常被称为八大菜系之首。",
  add=[S("澎湃新闻：鲁菜和山东菜竟然不是一回事儿（1980年6月《人民日报》、1983年《经济日报》四大菜系）", "https://m.thepaper.cn/newsDetail_forward_17555779"),
       S("澎湃新闻：鲁菜为何成八大菜系之首", "https://www.thepaper.cn/newsDetail_forward_2751779")]),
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



