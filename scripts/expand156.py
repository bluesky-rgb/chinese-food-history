#!/usr/bin/env python3
"""第一百五十六次扩充：醪糟（酒酿）、酪与酸奶。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "醪糟（酒酿）", "cat": "饮品", "era": "秦汉", "year": -100, "when": "四川大竹县志称“东柳醪糟”始于汉朝、盛于清朝；今以四川大竹、湖北孝感等地著名", "origin": "本土",
  "place": "四川大竹月华镇、湖北孝感", "lng": 107.2, "lat": 30.7,
  "text": "醪糟又叫甜酒、酒酿、江米酒，云南叫甜白酒，是用糯米浸泡、蒸熟、晾凉后拌入酒曲，在温暖处糖化发酵而成的连糟带汁的甜米酒。酒曲里的根霉菌先把糯米淀粉分解成葡萄糖、麦芽糖，带来甜味；酵母菌再把一部分糖转化成酒精，产生淡淡酒香（参见“酒曲（曲蘖）”）。家常做法是糯米泡一夜蒸熟，晾到30℃左右拌曲，压平后中间挖一个小坑，裹上棉布保温，一两天后出汁变甜；研究发现30℃发酵约72小时风味最好。四川达州大竹县月华镇以“东柳醪糟”著称，当地县志说它“始于汉朝，盛于清朝”，“甜酒亦以糯米酿成，和糟食用，故名醪糟”；过去镇上人挑着担子走街串巷叫卖，改革开放后发展成机械化生产，如今据称全球每10瓶醪糟就有4瓶出自大竹，相关产业年产值约70亿元。湖北孝感米酒与孝感麻糖并称，20世纪90年代曾因减料、低价竞争导致市场混乱，2004年起陆续出台地方标准整顿，《孝感麻糖米酒保护和发展条例》于2026年1月1日起施行。醪糟可直接吃，也可做酒酿圆子、醪糟鸡蛋、酒酿粥等。",
  "note": "“始于汉朝”出自大竹地方县志的说法，年份仅示意。",
  "src": [S("新华社（环球网转载）：大竹月华镇醪糟走向世界", "https://china.huanqiu.com/article/4LXI001UbzF"), S("中国新闻网（2025）：醪糟的制作原理与发酵时间", "https://www.chinanews.com/jk/2025/11-10/10513043.shtml"), S("湖北日报（2025）：孝感麻糖米酒的地方标准与保护条例", "https://epaper.hubeidaily.net/pc/attachment/202511/14/a19072ed-15e4-4a3d-874b-bc7c152ec047.pdf"), S("Wikipedia：Jiuniang（醪糟、江米酒、甜白酒等名称）", "https://www.wikipedia.org/wiki/Jiuniang")]},
 {"name": "酪与酸奶：从“醴酪”到瓷瓶老酸奶", "cat": "饮品", "era": "清", "year": 1880, "when": "先秦已有“醴酪”；清宫与北京街头卖“酪”；1911年上海开始机器生产酸奶；20世纪70—80年代瓷瓶酸奶流行", "origin": "本土",
  "place": "北京、上海", "lng": 116.4, "lat": 39.9,
  "text": "“酪”是中国古代对发酵乳制品的称呼。《礼记·礼运》有“以烹以炙，以为醴酪”，有学者认为这里的酪就是酸奶的前身；唐代孙思邈《备急千金要方》说酪能“补肺脏，利大肠”，孟诜《食疗本草》说它“主热毒，止渴”。但农耕为主的汉地并不以乳为常食，许多人还乳糖不耐受。清代宫廷却离不开奶：张家口外有一千六百多户牧民为朝廷放养一万只羊、两千四百头牛，每年向京城输送约八千公斤奶制品，宫中有专门的奶牛群，贵族爱吃用米酒发酵的奶酪。北京街头也卖“酪”，清末的北京小吃指南说，奶和糖在碗中凝成酪，冷着吃，小贩把碗放在木桶里挑着沿街叫卖；今天北京的奶酪仍用糯米酒点制，并有专用的“酪桶”。近代以后，北京出现俄国人开的酸奶铺，1911年英商在上海创办可的牛奶公司，用进口菌种机器发酵，开创国内机器生产酸奶的先河。新中国成立后酸奶长期短缺，20世纪70年代到80年代初，北京牛奶厂（三元的前身）、上海市牛奶公司、广州市牛奶公司等生产的大肚瓷瓶或玻璃瓶凝固型酸奶流行全国，用塑料纸和橡皮筋封口，这就是今天景区“老酸奶”的原型（参见“‘每天一杯奶’：乳品走进中国家庭”“蒙古族奶食（察干伊德）”）。",
  "note": "《礼记》中的“酪”是否等同于今天的酸奶，学界理解不一。年份取清末北京街头卖酪的记载，仅示意。",
  "src": [S("凤凰网（2024）：酸奶中国发展史（《礼记》醴酪、孙思邈、20世纪70—80年代瓷瓶酸奶）", "https://news.ifeng.com/c/8j3JgfXNuAM"), S("Berkshire Publishing：Milk and Dairy Products（清宫奶制品与北京街头的酪）", "https://www.berkshirepublishing.com/blog/milk-and-dairy-products/"), S("The World of Chinese（2025）：History of yogurt's rise in China", "https://www.theworldofchinese.com/2025/06/history-of-yogurts-rise-in-china/"), S("澎湃新闻（2020）：从可的牛奶公司到光明乳业", "https://m.thepaper.cn/newsDetail_forward_7481380"), S("Wikipedia：Nai lao（北京奶酪与酪桶）", "https://en.wikipedia.org/wiki/Nai_lao")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
