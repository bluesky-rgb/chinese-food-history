#!/usr/bin/env python3
"""畜牧专题新增：狗（dog）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
h = json.loads(P.read_text(encoding="utf-8"))
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
YJ = S("澎湃新闻（袁靖）：狗年说狗——狗是人类最早的家养动物", "https://www.thepaper.cn/newsDetail_forward_1992300")
JM = S("界面新闻：古代中国人怎样看待狗（田犬、吠犬、食犬与屠狗之风）", "https://www.jiemian.com/article/1940229.html")
LFS = S("林富士：殺狗四篇（犬祭与食犬，中研院史语所）", "https://www.ihp.sinica.edu.tw/~linfs/fslin/killdog.PDF")
WG = S("儒家网（吴钩）：宋朝人吃狗肉火锅吗？", "https://www.rujiazg.com/article/15527")
SCMP = S("SCMP：古代中国人用人类食物喂狗（康家遗址研究）", "https://mcdn.i-scmp.com/news/people-culture/trending-china/article/3262396/scientists-find-feeding-domesticated-dogs-ancient-china-human-food-may-be-tradition-old-time")
dog = {"animal": "狗", "slug": "dog", "color": "#a06b3b",
 "lead": "狗可能是唯一在农耕经济出现之前就被驯化的动物，在中国至少已有一万年。古代“六畜”指马、牛、羊、鸡、犬、豕，狗既看家、打猎，也被用来祭祀和食用；宋代以后，狗肉逐渐退出城市的日常食谱。2020年，农业农村部公布的《国家畜禽遗传资源目录》没有把狗列入，理由是狗已“特化”为伴侣动物。",
 "techniques": [
  {"title": "看家与狩猎", "text": "唐人贾公彦为《周礼》作疏时说：“犬有三种：一者田犬，二者吠犬，三者食犬。若田犬、吠犬，观其善恶；若食犬，观其肥瘦。”可见古人按用途把狗分为猎犬、看门犬和食用犬，挑选的标准也各不相同。宋代的城市里已经有人专门卖狗粮。", "src": [JM]},
  {"title": "人类食物残渣喂养", "text": "狗不像牛羊那样需要草场。对陕西康家等龙山文化遗址出土狗牙的分析显示，当时的狗很可能主要吃人类剩下的、煮熟的谷物残渣。研究者认为，用人吃剩的食物喂狗，可能是一个非常古老的传统。", "src": [SCMP]},
  {"title": "祭祀用犬", "text": "殷人相信杀狗祭神可以止息风雨、攘除疾疫，殷代宫室和墓葬的地基下常埋有作为牺牲的狗；周人也有犬祭，并设专人豢养祭祀用的“犬牲”。这种风俗延续很久，后来佛教、道教都对屠狗提出批评。", "src": [LFS, S("Wikipedia：Dogs in ancient China（宁祭、祭风等犬祭仪式）", "https://en.wikipedia.org/wiki/Dogs_in_ancient_China")]}],
 "milestones": [
  {"year": -8000, "when": "距今约10000年", "title": "南庄头的家犬", "text": "河北徐水南庄头遗址出土了距今约1万年的狗骨。动物考古学家依据三点判断它已是家犬：骨骼测量值都小于狼，形状特征接近狗而与狼差别明显，在哺乳动物群中所占比例也明显大于狼。这是迄今中国发现的最早家犬遗存。", "place": "河北徐水南庄头遗址", "lng": 115.65, "lat": 39.02, "src": [YJ, S("贵阳日报：中国动物资源标本库（南庄头家犬、贾湖家猪等）", "https://rb.gywb.cn/epaper/gyrb/res/2026-01/29/A08/gyrbgyrb20260129A08.pdf")], "note": "也有根据现代DNA的研究认为，狗的驯化约始于15000年前的长江以南地区，与动物考古的结果存在明显分歧。"},
  {"year": -5000, "when": "距今约7000年", "title": "田螺山的狗", "text": "研究者从黄河、长江流域距今7000至2000年的狗和狼骨中提取到27个完整线粒体基因组。其中浙江余姚田螺山遗址距今约7000年的样本，是长江以南发现的最早的狗。", "place": "浙江余姚田螺山遗址", "lng": 121.36, "lat": 30.03, "src": [S("Molecular Biology and Evolution 2020：黄河、长江流域古代狗的线粒体基因组", "https://academic.oup.com/mbe/article/37/5/1462/5698279")]},
  {"year": -2300, "when": "龙山文化时期", "title": "吃剩饭的狗", "text": "对龙山文化康家遗址狗牙化石的分析显示，狗很可能靠人类煮熟的谷物残渣为生。研究者指出，目前证据表明狗在中国是独立驯化的，世界上狗的驯化可能有多个起源。", "place": "陕西临潼康家遗址（示意）", "lng": 109.30, "lat": 34.45, "src": [SCMP], "note": "地图位置为示意。"},
  {"year": -1300, "when": "商代", "title": "殷墟的犬牲", "text": "20世纪30年代发掘安阳殷墟时，德日进和杨钟健首次在出土动物遗存中鉴定出狗骨，拉开了中国古代狗研究的序幕。商代甲骨文问卜过走失的狗，也记载了肢解狗来平息四方之风的祭祀；殷代宫室和墓葬的基址下常埋有狗。", "place": "河南安阳殷墟", "lng": 114.31, "lat": 36.12, "src": [YJ, LFS, S("Wikipedia：Dogs in ancient China", "https://en.wikipedia.org/wiki/Dogs_in_ancient_China")]},
  {"year": -200, "when": "战国至汉初", "title": "屠狗为业", "text": "《左传》杜预注说“六畜”是马、牛、羊、鸡、犬、豕。商周时狗肉是贵族的食物，春秋到两汉食狗之风扩大到平民，屠狗甚至成为一种职业：战国刺客聂政“客游以为狗屠”，汉初功臣樊哙“以屠狗为事”。魏晋南北朝时，随着北方人口南迁，食狗之风也传到了长江中下游。", "place": "江苏沛县（樊哙故里）", "lng": 116.93, "lat": 34.72, "src": [JM, S("儒家网（杨丁宇）：“六畜”的文献记载", "https://www.rujiazg.com/article/18534")]},
  {"year": 1100, "when": "宋代", "title": "狗肉退出日常食谱", "text": "北宋《东京梦华录》记录的东京肉食中，羊肉约占36%、猪肉约12%，没有狗肉；南宋《梦粱录》所列杭州两百多个菜品也不见狗肉。佛教、道教把狗视为不宜吃的“厌物”，苏轼等士大夫也认为狗是人的伙伴；据林富士研究，宋徽宗时还曾下令禁止屠狗。“挂羊头卖狗肉”“狗肉不上席”等俗语，反映了狗肉地位的下降。", "place": "河南开封（北宋东京）", "lng": 114.31, "lat": 34.80, "src": [WG, LFS]},
  {"year": 2020, "when": "2020年", "title": "不再列为家畜", "text": "2020年4月，农业农村部公布《国家畜禽遗传资源目录（征求意见稿）》，说明狗已从传统家畜“特化”为伴侣动物，国际上普遍不作为畜禽，我国不宜列入畜禽管理；5月正式公布的目录明确了33种家养畜禽，狗未列入。农业农村部工作人员解释，目录针对的是农业上的畜禽管理，狗不列入是不作为农业畜牧管理，与能否养狗并无关联。也有学者撰文反对，认为狗自古就是“六畜”之一。", "place": "北京", "lng": 116.40, "lat": 39.90, "src": [S("澎湃新闻：伴侣动物与《国家畜禽遗传资源目录》征求意见稿", "https://m.thepaper.cn/newsDetail_forward_6948979"), S("澎湃新闻：畜禽养殖正面清单公布，狗不在列但仍可以养", "https://www.thepaper.cn/newsDetail_forward_7644672"), S("观察者网：农业农村部首次明确33种家养畜禽，不包含狗", "https://www.guancha.cn/politics/2020_05_29_552182.shtml"), S("儒家网（杨丁宇）：反对把狗移出畜类的意见", "https://www.rujiazg.com/article/18534")]}]}
h = [a for a in h if a["slug"] != "dog"] + [dog]
P.write_text(json.dumps(h, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("animals", len(h))
