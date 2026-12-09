#!/usr/bin/env python3
"""第一轮复查：核对史前条目，改正错误并给每条加出处（src 字段）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
by = {f["name"]: f for f in foods}

def S(t, u): return {"title": t, "url": u}
PNAS_MILLET = S("吕厚远等 2009，PNAS：磁山窖穴早期只有黍，约8700年前起才出现少量粟", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2678631")
WHEAT = S("曾雄生、史晓雷：小麦如何走上中国人的餐盘（澎湃）", "https://www.thepaper.cn/newsDetail_forward_1334956")
ZOO = S("贵阳日报：中国动物资源标本库（南庄头家犬、贾湖家猪、喇家绵羊、山台寺黄牛）", "https://rb.gywb.cn/epaper/gyrb/res/2026-01/29/A08/gyrbgyrb20260129A08.pdf")

fix = {
 "陶器": dict(src=[S("Wu et al. 2012，Science：仙人洞早期陶片距今2万至1.9万年", "https://ui.adsabs.harvard.edu/abs/2012Sci...336.1696W/abstract")]),
 "稻": dict(src=[S("央视新闻联播：上山遗址距今一万多年，确认已人工栽培水稻", "https://china.huanqiu.com/article/4ND2PPKtmkt"),
                  S("中央社：吕厚远等研究判定上山稻至少9400年前已驯化", "https://www.cna.com.tw/news/acn/201705300234.aspx")]),
 "狗": dict(place="河北徐水南庄头", lng=115.66, lat=39.0,
           text="中国最早驯化的动物。河北徐水南庄头遗址出土的家犬骨骼距今约1万年，是目前中国最早的家犬遗存。先秦时狗肉是常见肉食，“六畜”中有狗，汉初樊哙就以屠狗为业。",
           src=[ZOO]),
 "家猪": dict(src=[S("科技日报：袁靖、罗运兵确认中国最早家猪出自贾湖，距今约9000年", "https://cssn.cn/kgxc/kgxc_kgsb/202207/t20220728_5431285.shtml")]),
 "酒": dict(note="2024年PNAS又报道上山遗址约1万年前的陶器里有红曲霉和酵母，可能已用稻米酿酒，比贾湖更早。",
           src=[S("McGovern等 2004，PNAS：贾湖陶器残留为稻米、蜂蜜和水果混酿的发酵饮料", "https://pmc.ncbi.nlm.nih.gov/articles/PMC539767/"),
                S("光明网：上山遗址1万年前已能酿酒", "https://m.gmw.cn/toutiao/2024-12/12/content_1303920817.htm")]),
 "黍（黄米）": dict(year=-8300, when="约1万年前", place="河北武安磁山遗址", lng=114.11, lat=36.57,
           text="北方最早驯化的谷物。河北磁山遗址的储粮窖穴约1万年前到8700年前存的全是黍，内蒙古敖汉兴隆沟约8000年前也种黍。黍生长期短、耐贫瘠，米有黏性，常用来做糕、包粽子和酿酒。",
           src=[PNAS_MILLET]),
 "粟（小米）": dict(year=-6700, when="约8700年前", place="河北武安磁山遗址",
           text="耐旱，后来成为北方旱作农业的核心。磁山窖穴约8700年前开始出现少量粟。先秦时与黍同为最主要的主食，“社稷”的“稷”一般认为就是粟。",
           note="过去常说磁山窖穴里存的是粟，2009年的植硅体分析表明早期窖穴里其实是黍。",
           src=[PNAS_MILLET]),
 "小麦": dict(text="起源于西亚，约4500至5000年前传入中国。甘肃民乐东灰山、天水西山坪等遗址出土了这一时期的炭化小麦，约4000年前已到山东。先秦时只能整粒煮着吃，口感差、地位低，到汉代石磨普及后才翻身。",
           src=[WHEAT, S("Li et al. 2007：西山坪遗址约4650年前已种植小麦", "https://agris.fao.org/search/zh/records/65de229c4c5aef494fda2605")]),
 "黄牛、绵羊、山羊": dict(when="约5000至4500年前",
           text="动物考古显示，它们作为畜牧经济的一部分从西亚经西北传入中国：青海喇家遗址有距今约5000年的家养绵羊，河南山台寺遗址有距今约4500年、中原最早的家养黄牛。周代牛、羊、猪并为祭祀的三牲。",
           src=[ZOO]),
 "喇家面条": dict(src=[S("Lu et al. 2005，Nature：Millet noodles in Late Neolithic China", "https://www.nature.com/articles/437967a.pdf"),
                    S("新华网：喇家面条直径3毫米、总长超过50厘米，以粟为主加少量黍", "https://www.news.cn/food/20220523/1cb50399da4b4512aa3924db81644c65/c.html")]),
 "家鸡": dict(text="家鸡由南亚、东南亚的红原鸡驯化而来，再传入中国。目前能确认的中国最早家鸡见于河南安阳殷墟，距今约3300年；更早的“万年家鸡”说法证据不足。",
           src=[S("Peters et al. 2022，PNAS：家鸡的起源与传播", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9214543")]),
 "筷子": dict(note="江苏高邮龙虬庄遗址出土过距今五六千年的骨棒，常成对放在碗钵下，有人认为是骨箸，但用途还有争议。",
           text="安阳殷墟1005号墓出土6支铜箸，《韩非子》也有“纣为象箸”的记载。先秦时吃饭主要用手和匕（勺子），筷子多用来夹羹里的菜，后来才成为主要餐具。",
           src=[S("澎湃：中国的筷子如何拓展出东亚“筷子文化圈”", "https://www.thepaper.cn/newsDetail_forward_2729666")]),
 "鹅": dict(year=-5000, era="史前", when="约7000年前", place="浙江余姚田螺山遗址", lng=121.37, lat=30.02,
           text="家鹅由鸿雁驯化而来。浙江余姚田螺山遗址出土了本地孵化、圈养的雁骨，距今约7000年，鹅可能是世界上最早驯化的家禽。先秦称鹅为“舒雁”。",
           src=[S("Eda et al. 2022，PNAS：田螺山遗址7000年前已驯化鹅", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8944903")]),
}
for name, d in fix.items():
    by[name].update(d)
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("updated", len(fix))
