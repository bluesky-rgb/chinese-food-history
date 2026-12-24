#!/usr/bin/env python3
"""第九十九次复查：畜牧“牦牛”补《吕氏春秋》与大通牦牛，“鹿”补1950年代鹿场与养鹿科研起步。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
ADD = {
 "牦牛": [
  {"year": -239, "when": "战国末年（约前239年）", "title": "“肉之美者，牦象之肉”",
   "text": "牦牛起源于中国，主要分布在以青藏高原为中心、阿尔泰山至喜马拉雅山诸山为骨架的西北、西南高原。战国末年成书的《吕氏春秋·本味》把牦牛肉列为美味：“肉之美者，牦象之肉。”今天中国有牦牛1400余万头，占世界总数的95%以上，牦牛肉以高蛋白、低脂肪、肉色深红著称。",
   "place": "青藏高原", "lng": 96.0, "lat": 34.5,
   "src": [{"title": "中国农业科学院北京畜牧兽医研究所：牦牛品种品质研究进展（肉类研究，2012）", "url": "https://www.sciengine.com/doi/pdf/3A0497E91B474AA684E4C653A70C33FF"}],
   "note": "引文转引自论文，未核原书；年份按《吕氏春秋》成书时间示意。"},
  {"year": 2005, "when": "1980年代起培育，2005年前后发表群体改良进展", "title": "大通牦牛：用野牦牛改良家牦牛",
   "text": "家牦牛长期由牧民自繁自养，缺少明确的育种目标。青海大通种牛场用人工授精的办法，让环湖牦牛与野牦牛杂交，在此基础上培育出“大通牦牛”。2005年前后发表的研究总结了此前十余年育种核心群的世代改良进展，强调种公牦牛的选择；如今大通牦牛已被当作中国肉牛遗传资源中的培育品种来评估其价值。联合国粮农组织的牦牛专著介绍它时说，因数量有限，当时尚未列为一个品种。",
   "place": "青海大通", "lng": 101.68, "lat": 36.93,
   "src": [{"title": "FAO：The Yak, Chapter 3（Datong yak）", "url": "https://www.fao.org/4/AD347E/ad347e06.htm"}, {"title": "中国草食动物（2005）：大通牦牛培育中种公牦牛的选择及群体世代改良进展", "url": "https://aminer.org/pub/604b45c16f90b7f6ca07475d"}, {"title": "国家农业科技文献：肉牛遗传资源培育品种价值评估体系构建——以大通牦牛为例", "url": "https://search.napstic.cn/literature/periodical/010zhonggnywz-xm202410011"}],
   "note": "大通牦牛正式审定为品种的年份，本轮来源未写明。"}],
 "鹿": [
  {"year": 1958, "when": "1958年前后各地鹿场建场，养鹿科研逐步展开", "title": "国营鹿场与养鹿科研起步",
   "text": "梅花鹿是中国驯养鹿类的主要品种。新中国成立后，养鹿逐步走向规模化：有鹿场记述，1958年建场之初只有公鹿48只，每只平均单产鹿茸8.3两，此后靠选种繁育逐步提高产量。1958—1997年间，全国养鹿科研项目有40余项，其中30余项在1978年以后获国家和省部级奖。吉林的“双阳型梅花鹿”后来成为常见的研究和养殖对象，2017年的研究测算显示，在当时条件下梅花鹿繁育是盈利的，公鹿收益主要受鹿茸价格、产量和饲料成本影响。",
   "place": "吉林双阳", "lng": 125.66, "lat": 43.52,
   "src": [{"title": "野生动物学报（1982）：梅花鹿的选种与繁育（1958年建场）", "url": "https://library.kab.ac.ug/Record/doaj-art-e230e1db8f7a4e39b33f06361d29ecc8"}, {"title": "野生动物学报（1999）：中国的茸鹿养殖业", "url": "https://agris.fao.org/search/en/records/6798bacdd6a63682f04510c7"}, {"title": "野生动物学报（2017）：梅花鹿驯养繁殖经济效益评价（双阳型梅花鹿）", "url": "https://doaj.org/article/a31ba6a1c06341b8ab7b5e2d2b5543e5"}],
   "note": "1958年建场的鹿场名称在摘要中未写明。"}],
}
for a in H:
    for m in ADD.get(a["animal"], []):
        if not any(x["title"] == m["title"] for x in a["milestones"]):
            a["milestones"].append(m)
    a["milestones"].sort(key=lambda m: m["year"])
P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
