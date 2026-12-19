#!/usr/bin/env python3
"""第七十三次复核（畜牧·家禽、鱼与水产 补证二）：殷墟家鸡、人工孵化、稻田养鸭、北京鸭远渡重洋、珠三角桑基鱼塘、海带全人工养殖。可重复运行。"""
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
def add(m, *ss):
    for s in ss:
        m["src"] = [x for x in m["src"] if x.get("url") != s["url"]] + [s]

m = ms("家禽", "殷墟家鸡")
m["text"] = "已知最早的中国家鸡骨骼出自河南安阳殷墟，距今约3300年，说明最晚在商代晚期家鸡已出现在中原（这些骨骼是否全属家鸡，学界仍未完全确认）。基因研究认为，几乎所有家鸡都源自红原鸡的滇南亚种，驯化中心在泰国北部和中国西南一带的东南亚地区；早期农民开林种旱稻、粟，村落里的谷物吸引了原鸡，人和鸡由此走到一起。"
m["note"] = "河北武安磁山、徐水南庄头遗址出土的早期禽骨，曾被当作华北独立驯化家鸡的证据，近年的研究多不支持。"
add(m, S("澎湃新闻：《动物驯化科学史鉴》·基因研究和考古发现锁定家鸡起源（殷墟鸡骨约3300年、滇南亚种红原鸡、稻粟农业）", "https://www.thepaper.cn/newsDetail_forward_31874333"))

m = ms("家禽", "人工孵化")
m["text"] = "中国很早就发展出大规模人工孵化，一处孵坊可容数万枚蛋。技术靠师徒、父子秘传，没有温度计，师傅把蛋贴在眼窝上判断冷热；靠挪动蛋的位置、添进新蛋借用老蛋胚胎自身的热量、调节通风来控制温度。"
add(m, S("Hobby Farms：Incubation History（中国约公元前250年已有人工孵化）", "https://www.hobbyfarms.com/?p=52878"))

m = ms("家禽", "稻田养鸭")
m["text"] = "在稻田里放鸭，鸭子吃虫除草，粪便肥田。这种稻鸭共养约600年前已见于中国记载，农民沿用了几百年，直到化肥、农药普及才逐渐少用。近几十年为减少农药化肥，“稻鸭共作”又重新推广，研究把它在中国的发展分为理念植入与技术萌芽、技术引进与产业塑形、规范建设与推广、技术迭代与创意发展四个阶段；湖南的田间试验显示，稻田放鸭对杂草的控制率接近99%。"
add(m, S("浙江农林大学学报 2025：中国稻鸭共作的发展进程与生态效应", "https://zlxb.zafu.edu.cn/fileZJNLDXXB/journal/article/zjnldxxb/2025/3/PDF/2025-0239.pdf"),
       S("生态学报 2004：杨治平等《稻田养鸭对稻鸭复合系统中病、虫、草害及蜘蛛的影响》", "https://www.ecologica.cn/stxb/article/pdf/041212"))

m = ms("家禽", "北京鸭远渡重洋")
add(m, S("Wikipedia：American Pekin（124天航行、9只存活、1873年3月抵纽约）", "https://en.wikipedia.org/wiki/American_Pekin"),
       S("威斯康星大学推广站：The Origin of Ducks（1873年北京鸭引入长岛）", "https://livestock.extension.wisc.edu/articles/the-origin-of-ducks"))

m = ms("鱼与水产", "珠三角桑基鱼塘")
m["text"] = "珠江三角洲的南海、顺德一带地势低洼，农民把低田挖深成塘蓄水养鱼，挖出的泥堆在四周成“基”，基上种作物。早期基上种桑、茶、蔬果都有，以果基鱼塘最多；明末清初蚕丝业兴起后大量种桑，桑叶喂蚕、蚕又拿来喂鱼、塘泥肥桑，到晚清定型为桑基鱼塘，塘上还搭架养猪。兴起于明初，盛于清中叶，晚清达到极盛；当地有“十亩基塘胜种田”的说法。太湖南岸的浙江湖州也有悠久的桑基鱼塘传统，2017年被认定为全球重要农业文化遗产。"
add(m, S("中国社会科学网：水乡农谚见证桑园围发展（“十亩基塘胜种田”）", "https://cssn.cn/ztzl/jzz/rwln/wh/lnfw/202209/t20220923_5541513.shtml"),
       S("珠三角基塘系统研究综述（湖州桑基鱼塘2017年列为全球重要农业文化遗产）", "https://www.researching.cn/ArticlePdf/m40004/2020/39/7/07001236.pdf"))

m = ms("鱼与水产", "海带全人工养殖")
m["text"] = "中国沿海原本不是海带的天然产区，解放前海带主要靠从日本、朝鲜进口。20世纪50年代，青岛的山东水产养殖场、中国科学院海洋生物研究室和黄海水产研究所等单位相继攻克筏式养殖、夏苗培育和施肥技术，海带养殖从北方推广到南方沿海。人工养殖产量1952年只有10吨（干重），1958年已超过5000吨，占总产量的八成多；1958年起掀起中国第一次海水养殖浪潮，今天中国是世界最大的海带养殖国。"
add(m, S("FAO：Laminaria culture in China（1946—1958年产量表、筏式养殖与室内育苗）", "https://www.fao.org/4/ab724e/AB724E01.htm"),
       S("中国科学院：New Technologies Create China's Kelp Aquaculture Industry", "https://english.cas.cn/Special_Reports/CAS_75th_anniversary/National_Economic_Development/202410/t20241010_691321.shtml"))

P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
