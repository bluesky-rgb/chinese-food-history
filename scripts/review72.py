#!/usr/bin/env python3
"""第七十二次复核（畜牧·家禽、鱼与水产 补证）：舒凫与舒雁、范蠡《养鱼经》、捞苗养家鱼、鸬鹚捕鱼。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
A = {a["animal"]: a for a in H}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
def ms(an, t):
    for m in A[an]["milestones"]:
        if m["title"] == t: return m
    raise KeyError(t)
m = ms("家禽", "舒凫与舒雁")
m["text"] = "《尔雅·释鸟》称家鸭为“舒凫”、家鹅为“舒雁”，以野鸭（凫）、大雁为名，可见先秦时人已把它们看作由野禽驯化来的家禽。家鸭一般认为由绿头鸭（或连同斑嘴鸭）驯化而成；不过近年的基因组研究提出，家鸭也可能来自一个目前尚未确认或未采样的野鸭种群，而不是今天的绿头鸭或斑嘴鸭。"
m["src"] = [S("《尔雅·释鸟》"), S("FAO AGRIS：Revisiting the evolutionary history of domestic and wild ducks based on genomic analyses（家鸭或源自尚未确认的野鸭种群）", "https://agris.fao.org/search/zh/records/68514b7baab9439e79fc11ee")]
m = ms("鱼与水产", "范蠡《养鱼经》")
m["text"] = "中国人工养鱼起源很早：殷墟甲骨文有“贞其雨，在圃鱼”的卜辞，《诗经·大雅·灵台》有“王在灵沼，于牣鱼跃”，周文王在灵台下凿池养鱼。鲤鱼能在池塘里产卵繁殖、生长快、肉味好，成为最早的单一养殖鱼类。《齐民要术》引的《陶朱公养鱼经》相传为春秋末年范蠡所作，讲在池中放养怀卵的鲤鱼繁殖，被称为世界上最早的养鱼专著；实际上它应是后人托名，总结的是秦汉以前民间养鲤的经验。汉代养鱼规模扩大，《史记》有“水居千石鱼陂”，汉武帝开昆明池练水军，也在池中养鱼供应祭祀和长安市场。"
m["src"] = [S("贾思勰《齐民要术》卷六引《陶朱公养鱼经》"), S("河南师范大学：中国古代养鱼史（甲骨文“在圃鱼”、灵沼、《陶朱公养鱼经》）", "https://www.htu.edu.cn/_upload/article/files/39/b7/d1b9ad95496591f3a42bd4abc4f1/35abdcb9-760b-4550-acad-652ca363958a.pdf"), S("《生命世界》：但新球《历史里的养鱼业》（殷商池塘养鱼、养鱼经总结民间养鲤经验、汉代鱼陂与昆明池）", "https://cjournal.hep.com.cn/1673-0437/CN/PDF/1160070077607371453")]
m = ms("鱼与水产", "捞苗养家鱼")
m["text"] = "鲤鱼之外，青鱼、草鱼、鲢鱼、鳙鱼（“四大家鱼”）在池塘里不能自然繁殖，鱼种全靠到江里捞取天然鱼苗。沿江百姓在鱼类产卵季节捞苗入塘饲养，从众多江苗中逐渐选出这几种生长快、能混养的鱼；宋代周密《癸辛杂识》记载江州（今九江）一带捞取鱼苗贩运各地，形成了专门的鱼苗业，清代屈大均《广东新语》也细致描写了珠江捞“鱼花”的情形。捞苗业维系中国淡水养鱼一千多年，直到1958年家鱼人工繁殖成功前，所有家鱼鱼种都还来自江河天然捞苗场。"
m["note"] = "“唐朝皇帝姓李，与‘鲤’同音，禁捕鲤鱼，百姓才改养家鱼”的说法流传很广，唐代确有禁捕鲤鱼的诏令，但以此解释四大家鱼的兴起，不少学者认为可信度不高。"
m["src"] = [S("周密《癸辛杂识》"), S("《生命世界》：四大家鱼江苗捞取（捞苗业为淡水养殖1300多年发展的基础、《广东新语》鱼花、1958年前鱼种全来自天然捞苗）", "https://cjournal.hep.com.cn/1673-0437/CN/PDF/10.202384065661"), S("《生命世界》：但新球《历史里的养鱼业》（唐代禁鲤与沿江捞苗之说）", "https://cjournal.hep.com.cn/1673-0437/CN/PDF/1160070077607371453"), S("澎湃新闻：漫话“家鱼”（对唐代避讳说的质疑）", "https://m.thepaper.cn/newsDetail_forward_21672444")]
m = ms("鱼与水产", "鸬鹚捕鱼")
m["text"] = "杜甫在夔州写下“家家养乌鬼，顿顿食黄鱼”，后人多把“乌鬼”解释为鸬鹚，这是驯养鸬鹚捕鱼较早的文字线索。鸬鹚又叫鱼鹰、墨鸦，羽毛有油质不怕水，嘴尖带钩，善于潜水。渔民在它脖子上套环，让它捉了鱼吞不下去，再从嘴里取出。中国渔民多用普通鸬鹚，撑竹排、小船在湖河上放鹰捕鱼，湖南沅水、江西鄱阳湖、云南洱海等地都曾常见，安徽一些地方的鱼鹰手艺也是祖辈相传。如今这种捕鱼方式已很少用于谋生，更多是作为旅游表演保留下来。"
m["src"] = [S("杜甫《戏作俳谐体遣闷二首》"), S("《野生动物学报》1984：张宗高《捕鱼能手鸬鹚》（沅水鸬鹚船）", "https://library.kab.ac.ug/Record/doaj-art-999649eca56e40b197e5971243ff4a86"), S("Wikiwand（维基百科）：Cormorant fishing（中国多用普通鸬鹚、颈部套环、如今多为旅游表演）", "https://wikiwand.com/en/articles/Cormorant_fishing"), S("网易：安徽襄安最后的放鱼鹰人（手艺祖辈相传）", "https://m.163.com/dy/article/L3A6MFE70556KPQ2.html")]
P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
