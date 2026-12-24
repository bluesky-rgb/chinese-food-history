#!/usr/bin/env python3
"""第一百零二次复查：畜牧“驯鹿”补1999年近交衰退与2013年种群调查。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
ADD = [
 {"year": 1999, "when": "1999年", "title": "种群闭锁与近交衰退",
  "text": "内蒙古大兴安岭北部的敖鲁古雅鄂温克民族乡，是驯鹿在中国唯一的栖息地，鄂温克人在这里散养驯鹿已有数百年。1999年发表在《野生动物学报》上的调查指出，由于种群闭锁，当时的904头驯鹿繁殖缓慢、活动范围缩小，近交衰退严重。",
  "place": "内蒙古根河敖鲁古雅", "lng": 121.52, "lat": 50.78,
  "src": [{"title": "野生动物学报（1999）：中国驯鹿的现状（印瑞学等）", "url": "https://library.kab.ac.ug/Record/doaj-art-4d74c959fd564cc593720f70b3ffb5a8"}]},
 {"year": 2013, "when": "2012—2013年调查", "title": "驯鹿减少与牧鹿人老龄化",
  "text": "中国人民大学研究人员通过访谈鄂温克牧民、查阅旧有数量记录，估计中国驯鹿只剩约770头，比1970年代减少约28%。研究认为驯鹿约两千年前随鄂温克人从西伯利亚迁来；鄂温克人并不完全驯化驯鹿，只给它们盐等补给，利用其肉、皮和奶。种群减少的首要原因是近亲繁殖，许多幼鹿先天畸形；此外还有为取鹿茸而来的盗猎，每年多达三分之一的幼鹿被熊、狼、猞猁捕食。2012年10月研究人员只统计到33名鄂温克牧鹿人，没有一个在30岁以下；有些人家把鹿群迁到靠近城镇、方便旅游的地方，那里的苔藓和清洁水源却不够。",
  "place": "内蒙古根河敖鲁古雅", "lng": 121.52, "lat": 50.78,
  "src": [{"title": "Science News：China’s reindeer are on the decline", "url": "https://www.sciencenews.org/?p=38922"}, {"title": "NBC News（Live Science）：Reindeer Populations Are Disappearing Worldwide", "url": "https://www.nbcnews.com/news/amp/wbna56647344"}],
  "note": "“两千年前随鄂温克人迁来”为该研究的说法，与“林木中百姓”等史料节点并列参看。"}]
for a in H:
    if a["animal"] == "驯鹿":
        for m in ADD:
            if not any(x["title"] == m["title"] for x in a["milestones"]):
                a["milestones"].append(m)
        a["milestones"].sort(key=lambda m: m["year"])
P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
