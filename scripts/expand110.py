#!/usr/bin/env python3
"""第一百一十次扩充（元代）：诈马宴与质孙服、《居家必用事类全集》里的“回回食品”。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "诈马宴（质孙宴）", "cat": "器具与习惯", "era": "元明", "year": 1300, "when": "元代宫廷大宴；质孙服制度始于成吉思汗时期", "origin": "本土",
  "place": "元上都（今内蒙古正蓝旗）与大都", "lng": 116.18, "lat": 42.36,
  "text": "诈马宴是元代宫廷集宴饮、议政、歌舞、娱乐于一身的盛大宴会。赴宴的人必须穿统一颜色的“质孙服”：“质孙”又写作只孙、济孙，来自蒙古语，意为“颜色”，《元史·舆服志》说“质孙，汉言一色服也，内庭大宴则服之”。窝阔台继位时，史书已记载全体官员穿着清一色的衣服；元朝建立后，质孙服成为宫廷礼仪的重要部分，用颜色一致来显示礼仪统一，也区别君臣尊卑。元人宫词说“诈马筵开醉绿醽，只孙盛服满宫廷”，马匹用雉尾、金鞍装饰，与只孙服相映。《元史·英宗纪》规定，凡参加宴飨都要穿质孙服侍候，拿质孙服去典当的要治罪；直到元末，这一制度仍严格执行。“诈马”一词，有学者认为就是波斯语“衣服”（jāma）的音译，与质孙服本是一回事。",
  "note": "诈马宴的具体菜品与宴期，常见“全羊”“马奶”“连宴三日”等说法，本条暂未找到可靠出处，未写入；“诈马”词源亦有不同解释（如韩儒林《元代诈马宴新探》）。",
  "src": [S("星岛教室：元代质孙服——一色服、诈马宴与元宫词", "https://www.stheadline.com/zh-hans/parenting-guide/3406831/%E5%85%83%E4%BB%A3%E8%B4%A8%E5%AD%99%E6%9C%8D%E6%98%9F%E5%B2%9B%E6%95%99%E5%AE%A4"), S("Wikipedia：Jisün（质孙服，又称诈玛，波斯语 jāma）", "https://en.wikipedia.org/wiki/Jis%C3%BCn"), S("浙江大学学报（2022）：参考文献中的韩儒林《元代诈马宴新探》等", "https://www.zjujournals.com/soc/EN/Y2022/V52/I5/29")]},
 {"name": "《居家必用事类全集》里的“回回食品”", "cat": "名菜与小吃", "era": "元明", "year": 1310, "when": "元代（书中“回回食品”约成文于13世纪）", "origin": "外来", "from": "阿拉伯、波斯与突厥地区", "route": "西域",
  "place": "福建建阳（书坊刻印）", "lng": 118.12, "lat": 27.33,
  "text": "与写给皇帝的《饮膳正要》（见该条）不同，《居家必用事类全集》是元代福建建阳书坊刻印的日用百科，汇集了持家的实用知识。它的饮食部分讲到酱、醋、豆豉、蔬菜、腌腊肉和鱼、面食与饼、奶制品，还专门列出了被认为属于穆斯林和女真人的做法。书中“回回食品”一节收了12种食物和简单做法，其中7种的名字是从阿拉伯语、波斯语或突厥语音译过来的：有波斯甜点 shakarbūra、突厥面食 ṭuṭumāj（即“秃秃麻食”，见该条）、阿拉伯的面粥 harīsa，以及 fālūdhaj、ḥalwā’、qurṣ、zalābīya 等阿拉伯甜食。研究者根据 ḥalwā’、ṭuṭumāj 最早见于13世纪阿拉伯文献，推断这部分内容大约写于13世纪。蒙古帝国把欧亚连成一片，伊斯兰世界的点心和面食也就这样进了元代中国的家常食谱。",
  "src": [S("CiNii：元代日用类书《居家必用事类全集》所见回回食品（Islamic Cuisine As Described in the Chüchia Piyung Shihlei）", "https://cir.nii.ac.jp/crid/1050282814029954816"), S("Ancient History Sites：Food, Cooking and Drink in Yuan China（建阳刻印的《居家必用》与其饮食门类）", "https://www.ancient-history-sites.com/?p=174115")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
