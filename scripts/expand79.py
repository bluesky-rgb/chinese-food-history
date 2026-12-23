#!/usr/bin/env python3
"""第七十九次扩充（抗战时期的粮食）：田赋征实与粮食库券、1942年河南大饥荒。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "田赋征实与粮食库券", "cat": "器具与习惯", "era": "民国", "year": 1941, "when": "1940年8月成立全国粮食管理局；1941年起田赋改征实物，9月公布《粮食库券条例》", "origin": "本土",
  "place": "重庆（战时国民政府）及四川等大后方", "lng": 106.55, "lat": 29.56,
  "text": "全面抗战初期粮食还不算紧张，到1940年粮价飞涨、供求吃紧，军粮也难以买足：当年上半年军政部核定购粮四百多万大包，实际只买到约22%。1940年8月，国民政府成立全国粮食管理局，各省设粮食管理局，开始统一管理粮政。1941年起，田赋由征收货币改为直接征收稻谷、小麦等实物（“田赋征实”），并向粮户收购粮食以供应军粮、调剂民食。为支付收购粮款，财政部和粮食部发行粮食库券，规定自1943年起分五年、每年以面额五分之一抵缴田赋应征的实物。实际上库券多未按期如数偿还，到期后或在征粮中扣还，或由中央折价收购，偿还拖延到1940年代末。在一些地方，战区部队绕开粮政系统自行摊派军粮，激起民怨，也引发了军政之间的冲突。",
  "src": [S("澎湃新闻：从军政统计提要看战时国民政府的军粮统筹（1940年粮荒、全国粮食管理局成立、购粮率22%）", "https://www.thepaper.cn/newsDetail_forward_30906413"), S("维基文库：民国三十年粮食库券条例（1941年9月22日公布）", "https://zh.wikisource.org/zh-hans/%E6%B0%91%E5%9C%8B%E4%B8%89%E5%8D%81%E5%B9%B4%E7%B3%A7%E9%A3%9F%E5%BA%AB%E5%88%B8%E6%A2%9D%E4%BE%8B"), S("抗战时期国民政府粮政研究——粮食库券返还实况分析（库券以田赋征实所得实物为担保）", "https://m.mokecn.com/guoxue/info_16823.html"), S("澎湃新闻（陈默）：抗战时期第五战区与湖北省府之间的征粮缠斗", "https://www.thepaper.cn/newsDetail_forward_2775807")]},
 {"name": "1942年河南大饥荒", "cat": "器具与习惯", "era": "民国", "year": 1942, "when": "1942年夏至1943年春", "origin": "本土",
  "place": "河南（以豫中、豫西为甚）", "lng": 113.30, "lat": 33.74,
  "text": "抗战期间河南处在前线，三分之一的土地被日军占领，国民政府实际控制的主要是豫西。1942年春旱使小麦收成不足常年三分之一，接着夏秋连旱、蝗虫成灾，秋粮也几乎绝收；1938年花园口决堤留下的黄泛区、连年征兵和沉重的军粮征派，又让灾情雪上加霜。军粮配额虽有所核减，地方仍被督促足额完成。饥民以野菜、树叶、树皮、草根充饥，大批人扶老携幼沿陇海铁路西逃陕西。《大公报》记者张高峰深入叶县等地，写成通讯《豫灾实录》，1943年2月1日刊出；次日时任社长王芸生发表社评《看重庆，念中原！》，《大公报》随即被勒令停刊。美国《时代》周刊记者白修德也赴河南采访，1942年10月和1943年3月《时代》先后刊发相关报道，引起国际关注。死亡人数说法差异很大：较新的定量研究认为“远低于一百万”，约70万；也有学者估计为两三百万，国内常见“三百万”之说。作家刘震云的《温故一九四二》和据此改编的电影《一九四二》（2012）让这段历史重新为人熟知。",
  "note": "死亡人数：Anthony Garnaut（2013）估计约70万；Lloyd Eastman 估计二三百万；国内文章多称约300万。",
  "src": [S("Wikipedia：Chinese famine of 1942–1943（成因：旱、蝗、战争、1938年黄河决口、腐败与低效；死亡人数诸说）", "https://en.wikipedia.org/wiki/Chinese_famine_of_1942%E2%80%931943"), S("环球网：1942年河南大灾荒史实（张高峰《豫灾实录》、王芸生社评）", "https://china.huanqiu.com/article/9CaKrnJxZO2"), S("新京报（马勇）：河南1942——饥荒、战争与人祸（三分之一土地被占、国民党实际管辖豫西）", "https://m.bjnews.com.cn/detail/155145728114652.html"), S("中国数字时代转载：1942年河南大饥荒中的军粮征派与《大公报》停刊、《时代》周刊报道", "https://chinadigitaltimes.net/chinese/?p=266398"), S("中国数字时代转载：春旱使小麦收成不足三分之一、夏秋连旱", "https://chinadigitaltimes.net/chinese/?p=225770")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
