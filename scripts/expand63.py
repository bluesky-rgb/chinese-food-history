#!/usr/bin/env python3
"""第六十三次扩充（敦煌吐鲁番文书）：交河郡市估案、敦煌寺院的饮食账。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "交河郡市估案：唐代西州的物价表", "cat": "器具与习惯", "era": "隋唐", "year": 743, "when": "唐天宝二年（743）", "origin": "本土",
  "place": "交河郡（唐西州，今新疆吐鲁番）", "lng": 89.19, "lat": 42.95,
  "text": "吐鲁番出土的《唐天宝二年交河郡市估案》，是交河郡市司评估市场物价的官方档案。按唐代《关市令》，市司每隔十天检校一次各行货物，按上、中、下三等定价（文书写作“上直、次直、下直”），公布执行。文书里的市场分成谷麦行、果子行、菜子行、饲草行、驼马行、牛行、铛釜行、帛练行、药行等四十多个“行”，商品来自中原、西域、波斯、天竺等地，有一百多种，包括米面、果实、牲畜、器物、香料、药物。粮价可与同期文书对照：交河郡白面一斗的中等价是三十七文；敦煌文书P.3348所见天宝四载（745）豆卢军和籴，粟每斗估价三十二文。研究者据此讨论唐代“三贾均市”的物价管理，以及西北边地粮、帛、马匹之间的折算。",
  "src": [S("丝绸之路多媒体系列资源库（陕西省图书馆）：天宝年间交河郡某市时价簿（40余行、百种以上商品）", "https://www.sxlib.org.cn/dfzy/sczl/wwgjp/jdwz/201808/t20180806_931596.html"), S("丝绸之路多媒体系列资源库：隋唐五代丝绸之路贸易中的货币（市司十日一估、白面一斗次值三十七文）", "https://www.sxlib.org.cn/dfzy/sczl/wwgjp/qt_5799/201808/t20180806_929575.html"), S("国家社科基金重大项目阶段成果：唐代西州市司与“三贾均市”（《市估案》上直、次直、下直）", "http://www.nopss.gov.cn/NMediaFile/2013/0419/MAIN201304191623000237683058179.pdf"), S("中国社会科学院历史研究所：从敦煌吐鲁番文书看唐代丝绸之路上的剑南丝绸（P.3348天宝四载粟斗估32文）", "http://lishisuo.cass.cn/xsyj/gdzwgxs/202011/t20201109_5213046.shtml")]},
 {"name": "敦煌寺院的饮食账", "cat": "器具与习惯", "era": "隋唐", "year": 931, "when": "晚唐五代（如P.2049背，后唐长兴二年即931年净土寺入破历）", "origin": "本土",
  "place": "沙州敦煌", "lng": 94.66, "lat": 40.14,
  "text": "敦煌藏经洞文书里有大量晚唐五代寺院的收支账，称为“入破历”，逐日记下用了多少面、油、粟，做了什么吃的，成了研究当时日常饮食的第一手材料。学者高启安在敦煌文献中找到二十多种饼，有胡饼、蒸饼、煎饼、烧饼、油胡饼、梧桐饼、菜饼、馒头、饆饠等，其中吃得最多的是胡饼，其次是馎饦。账上写“付面五斗造胡饼一百枚”，一枚用面半升，个头很大，黄正建认为唐代胡饼与今天新疆的馕很相似；加油做的另称“油胡饼”。寺院办事都要管饭：寺院修造期间的工匠，剪羊毛、拔羊毛的日子，都有专门支出面、油做胡饼、馎饦的记录。账里还常见支油“炒臛”“调臛”，张弓认为冬至“解斋”时寺院吃胡饼和肉羹而不饮酒，这也是讨论敦煌僧人是否食肉的主要证据。",
  "note": "“臛”是否一定是肉羹、敦煌僧团食肉的范围有多大，学界仍有讨论。",
  "src": [S("光明日报：黄正建《唐五代的衣食住行》（“付面五斗造胡倂一百枚”）", "https://epaper.gmw.cn/gmrb/html/2015-10/22/nw.D110000gmrb_20151022_1-11.htm"), S("高启安：唐五代敦煌的“饮食胡风”（《民族研究》2002年第3期；26种饼、胡饼最多）", "https://hyc.jsfpc.edu.cn/_upload/article/files/8b/d5/d8e6453d4f9895cb19dde5cdaaf9/137b7e05-7c10-4431-ae88-ae2b2ac17c07.pdf"), S("晚唐五代敦煌僧人饮食戒律初探（台湾大学佛学数位图书馆；P.2049背、炒臛、冬至解斋）", "https://buddhism.lib.ntu.edu.tw/FULLTEXT/JR-MAG/mag206460.pdf"), S("山西大学学位论文：敦煌女性经济活动（净土寺入破历剪羊毛日造胡饼）", "https://ygx.sxu.edu.cn/db/%E5%AD%A6%E4%BD%8D/xwB7388_hebing/D02642115.pdf"), S("墨客网：黄正建研究员演讲（唐代胡饼与馕相似）", "https://m.mokecn.com/guoxue/info_2876.html")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
