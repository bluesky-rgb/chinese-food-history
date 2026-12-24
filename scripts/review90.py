#!/usr/bin/env python3
"""第九十次复查：畜牧“蜜蜂”专题补宋元养蜂记载。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
M = {"year": 1180, "when": "北宋至元代（10—14世纪）", "title": "宋元文献里的养蜂",
     "text": "宋代以后，蜜蜂和养蜂越来越多地进入文人笔下。英国学者David Pattinson梳理指出：北宋王禹偁（954—1001）写《记蜂》，记录他与僧人谈论“蜂王”和蜂群的对话；苏辙有诗写老人收捕蜂群，可作宋代养蜂的证据；陆佃《埤雅》描述蜂群的等级；南宋罗愿（1136—1184）《尔雅翼》第一次把蜜蜂单独列为一类，并记述当时的养蜂做法。元代养蜂被正式写进《农桑辑要》等官修农书，元初文人Liu Shen（1269—1351，来源只给出拼音）所作《蜂赋》，是古代篇幅最长的咏蜂赋。在这些文字里，工蜂常被比作勤勉侍奉“蜂王”的官员，蜂群也被看作秩序与忠诚的象征。",
     "place": "宋元江南", "lng": 118.4, "lat": 29.9,
     "src": [{"title": "David Pattinson, Bees in China: A Brief Cultural History（白玫瑰大学联盟开放存档）", "url": "https://eprints.whiterose.ac.uk/140918/1/bees_in_china.pdf"},
             {"title": "Cambridge Core：同书章节（宋以前典籍未单独论及蜜蜂）", "url": "https://www.cambridge.org/core/product/identifier/9781108551571%23CN-BP-5/type/BOOK_PART"}],
     "note": "元末明初刘基《郁离子·灵丘丈人》以寓言描写专业蜂场的经营，常被引作古代养蜂技术的总结，但所见介绍多出自自媒体且有讹误，暂未写入。"}
for h in H:
    if h["animal"] == "蜜蜂" and not any(m["title"] == M["title"] for m in h["milestones"]):
        h["milestones"].append(M)
        h["milestones"].sort(key=lambda m: m["year"])
P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
