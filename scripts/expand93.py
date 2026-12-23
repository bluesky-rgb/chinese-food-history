#!/usr/bin/env python3
"""第九十三次扩充（补史前）：柿子滩的冰期磨盘、橡子；并修正“炙”条孙琮墓出土年份。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "柿子滩：冰期里的磨盘", "cat": "主食", "era": "史前", "year": -20000, "when": "柿子滩第14地点，距今约23000—19500年（末次盛冰期）", "origin": "本土",
  "place": "山西吉县柿子滩", "lng": 110.68, "lat": 36.10,
  "text": "柿子滩遗址群分布在山西南部黄河支流清水河沿岸，出土的多是细小的打制石器和细石器，没有陶器、房址、墓葬和储藏设施，说明住在这里的是四处迁徙的狩猎采集者。研究者对第14地点三件距今约23000—19500年的磨盘做了使用痕迹和残留物分析。那时正值末次盛冰期，食物普遍稀缺，植物在食谱里可能越来越重要。结果显示，这些磨盘用来加工多种植物，包括小麦族和黍族的野生禾草、豇豆属豆类、薯蓣（山药）和栝楼根。研究者认为，长期密集利用某些植物，让旧石器时代的人熟悉了它们的特性，最终促成了驯化；这也说明华北在农业起源之前，就已有“广谱”的生计传统。",
  "src": [S("PNAS（2013）：Liu Li 等，华北末次盛冰期旧石器时代人类对植物性食物的利用（柿子滩第14地点磨盘）", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3619325"), S("Sigma-Aldrich 文献页：该论文摘要（加工小麦族、黍族、豇豆属、山药、栝楼根）", "https://www.sigmaaldrich.com/CZ/en/tech-docs/paper/312919"), S("NASA ADS：该论文摘要（广谱生计与驯化）", "https://ui.adsabs.harvard.edu/abs/2013PNAS..110.5380L")]},
 {"name": "橡子：从史前储藏坑到荒年口粮", "cat": "水果与坚果", "era": "史前", "year": -6000, "when": "井头山遗址（距今8300—7800年）已有橡子储藏坑；田螺山遗址距今6500—6000年采集橡子达到高峰", "origin": "本土",
  "place": "浙江余姚田螺山", "lng": 121.36, "lat": 30.02,
  "text": "橡子是栎属等树木的果实，富含淀粉，很早就是先民的食物。余姚井头山遗址发现了橡子储藏坑。北京平谷上宅遗址（距今7500—7000年）的磨盘磨棒上，能鉴定的淀粉粒以橡子为最多；新郑唐户遗址的磨盘上也有栎属淀粉粒。河姆渡文化的田螺山遗址既种稻，又采集橡子、南酸枣、桃、菱角、芡实，还发现大量橡子坑。专家推测，距今6500—6000年间海侵让稻田大幅缩小，水稻不够吃，先民便更多地采集橡子。进入历史时期，橡子成了荒年的口粮：《韩非子》把橡果、枣栗列为能救活百姓的东西，唐末皮日休有《橡媪叹》写老妇人拾橡子备作冬粮。2023年，余姚一处汉至南朝遗址的灰坑底部铺满了近半米厚的橡子。直到近代，山区缺粮时还把橡子做成橡子面、橡子豆腐，残渣用来喂猪。",
  "src": [S("中国日报网（新华每日电讯）：井头山遗址橡子储藏坑", "https://cn.chinadaily.com.cn/a/202006/19/WS5eec207fa31027ab2a8d100b.html"), S("中国科学D辑（2009）：北京平谷上宅遗址磨盘磨棒功能分析——橡子淀粉粒最多", "https://www.sciengine.com/doi/pdf/c0e8098d0c574c7284b7ed51a6c0b883"), S("中国科学：田螺山遗址的稻作与采集（橡子、南酸枣、菱角、芡实）", "https://www.sciengine.com/doi/pdfView/6d425a383aa14870a5b3dbc5f1a0363a"), S("人民日报（2024-04-27）：田螺山大量橡子坑，海侵时期加强橡子采集", "https://paper.people.com.cn/rmrbwap/html/2024-04/27/nw.D110000renmrb_20240427_2-07.htm"), S("湖南日报：别拿橡子不当干粮（《韩非子》、橡子面、橡子豆腐）", "https://m.voc.com.cn/xhn/news/202303/16188872.html"), S("36氪：皮日休《橡媪叹》与橡子", "https://www.36kr.com/p/1678131397797124"), S("南华早报：余姚汉代灰坑出土近半米厚橡子", "https://scmp.com/news/people-culture/environment/article/3238253/evidence-unearthed-school-playground-suggests-chinese-dined-acorns-2000-years-ago")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
# 修正：孙琮墓出土年份，来源有1967与1980两说
for f in foods:
    if f["name"] == "炙（汉代烤肉串）":
        f["text"] = f["text"].replace("1980年山东诸城前凉台东汉孙琮墓", "山东诸城前凉台东汉孙琮墓")
        n = "孙琮墓《庖厨图》的出土年份，诸城市博物馆称1967年，另有资料作1980年。"
        if n not in f.get("note", ""):
            f["note"] = (f.get("note", "") + n).strip()
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
