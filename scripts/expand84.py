#!/usr/bin/env python3
"""第八十四次扩充（西晋的南与北）：《南方草木状》与黄猄蚁护柑、石崇王恺斗富。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "《南方草木状》与黄猄蚁护柑", "cat": "水果与坚果", "era": "魏晋南北朝", "year": 304, "when": "西晋永兴元年（304年）前后成书，题嵇含撰；南宋1273年首次刊印", "origin": "本土",
  "place": "岭南（南越、交趾，今广东及越南北部）", "lng": 113.26, "lat": 23.13,
  "text": "《南方草木状》题为西晋学者嵇含（263—307）所撰，记述南越、交趾（今华南和越南北部）的植物，是现存最早的亚热带植物志。书中最早记载了茉莉、胡椒等经济植物，也最早记下了几种农业技术，例如在水面浮筏上种菜。最著名的是用蚂蚁防治柑橘害虫：交趾人用草席袋装着蚂蚁连同蚁窝、枝叶一起在集市上卖，这种蚁赤黄色，比普通蚂蚁大；南方的柑树如果没有它，果实都会被虫蛀坏，没有一个完好。这种蚂蚁就是黄猄蚁（黄柑蚁），被认为是世界上最早的生物防治文字记录，西方类似的主张要晚一千多年。这一技术一直流传下来，直到近代，广东四会和福建闽南一些县的果农仍养黄猄蚁护柑橘园，还会在树干抹草木灰、在树基设水槽防止蚂蚁下地走失。",
  "note": "《南方草木状》的成书时代和作者，学界有人怀疑是后人托名；此处按通行说法题嵇含撰。",
  "src": [S("Wikipedia：Nanfang Caomu Zhuang（现存最早亚热带植物志、茉莉胡椒、黄猄蚁、浮田种菜、1273年首刊）", "https://en.wikipedia.org/wiki/Nanfang_Caomu_Zhuang"), S("Wikipedia：Biological pest control（《南方草木状》交趾人卖蚁护柑）", "https://en.wikipedia.org/wiki/Biological_pest_control"), S("中国科协期刊：以虫治虫的古代记载（《南方草木状》原文、比西方早一千多年）", "https://castjournals.cast.org.cn/joweb/kpcz/CN/PDF/1283857389795382260"), S("杨平世：害虫与天敌（《科学发展》2009，广东四会与闽南至今用黄猄蚁）", "https://student.hlc.edu.tw/action/file/309/20220723225156607.pdf"), S("中山大学学报：黄柑蚁生物学特性及防治柑橘害虫研究（草木灰与水槽防逸）", "https://xuebaozr.sysu.edu.cn/rc-pub/front/front-article/download/43654780/lowqualitypdf/%E9%BB%84%E6%9F%91%E8%9A%81%28Oecophylla%20smaragdina%20Fabr.%29%E7%94%9F%E7%89%A9%E5%AD%A6%E7%89%B9%E6%80%A7%E5%8F%8A%E5%85%B6%E7%94%A8%E4%BA%8E%E9%98%B2%E6%B2%BB%E6%9F%91%E6%A1%94%E5%AE%B3%E8%99%AB%E7%9A%84%E5%88%9D%E6%AD%A5%E7%A0%94%E7%A9%B6.pdf"), S("FAO AGRIS：A historical review of research on the weaver ant Oecophylla in biological control（304年为最早生物防治记录）", "https://agris.fao.org/search/ru/records/65deee85b766d82b18ff36c2")]},
 {"name": "石崇王恺斗富", "cat": "器具与习惯", "era": "魏晋南北朝", "year": 285, "when": "西晋武帝太康年间（280—289年）", "origin": "本土",
  "place": "洛阳", "lng": 112.45, "lat": 34.62,
  "text": "西晋灭吴统一后，晋武帝司马炎贪图享受，据说“日食万钱”，朝中奢侈成风。外戚王恺（晋武帝的舅舅）和靠在荆州任上劫掠商旅致富的石崇互相斗富，许多花样都出在吃上。《世说新语·汰侈》记载，王恺用麦芽糖和干饭擦锅，石崇就拿蜡烛当柴烧饭；王恺用紫丝布做四十里步障，石崇就做五十里锦步障。石崇请客，难煮的豆粥片刻就端上桌，冬天还能吃到韭菜做的齑，让王恺百思不解。晋武帝到王济（字武子）家，王济用琉璃器皿上菜，蒸小猪肥美异常，问起来，竟是用人乳喂的，武帝心中不快，没吃完就走了。王恺得皇帝相助，拿出两尺多高的珊瑚树炫耀，石崇当场把它砸碎，再搬出几十株三四尺高的珊瑚任他挑。这些故事后来成了奢侈的代名词，石崇最终获罪被杀、家产充公，民间留下“富过石崇”的说法。",
  "src": [S("维基文库：《世说新语·汰侈》（王君夫以饴糒澳釜、石季伦用蜡烛作炊、步障、王济人乳饮豚）", "https://zh.wikisource.org/zh-hans/%E4%B8%96%E8%AA%AA%E6%96%B0%E8%AA%9E/%E6%B1%B0%E4%BE%88"), S("中国经济时报（新浪财经）：石崇请客吃豆粥、冬天吃韭菜", "https://finance.sina.com.cn/roll/20060404/0853630627.shtml"), S("人民日报：晋武帝“日食万钱”与石王斗富", "https://paper.people.com.cn/fcyym/html/2013-11/15/content_1356747.htm"), S("关键评论网：王恺借武帝珊瑚树、石崇砸碎后任其挑选", "https://www.thenewslens.com/column/history/170304"), S("Our China Story：“富过石崇”（劫掠致富、获罪被诛）", "https://www.ourchinastory.com/cn/12634")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
