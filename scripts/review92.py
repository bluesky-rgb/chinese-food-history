#!/usr/bin/env python3
"""第九十二次复查：畜牧“蚕”补秦观《蚕书》，“鸽”补明代《鸽经》。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
ADD = {
 "蚕": {"year": 1085, "when": "北宋元丰年间（约1083—1085）", "title": "秦观《蚕书》",
        "text": "北宋词人秦观（1049—1100）是高邮人，家乡也是桑蚕之乡。他在科举失意之后，观察妻子和蚕农养蚕缫丝，写成《蚕书》，把原本只在蚕农口头流传的经验写成文字，内容覆盖蚕种选育、浴种、按时饲喂、蚕室搭建、煮茧火候、缫丝技法和缫车构造等家庭蚕丝生产的全过程，例如煮茧的锅要保持“汤如蟹眼”，即水面冒出蟹眼大小的气泡时温度最合适。它被认为是古代最精练、最系统的蚕桑实用典籍之一，书中记录的一些数据与现代蚕业科学的观察相当吻合。",
        "place": "江苏高邮", "lng": 119.45, "lat": 32.78,
        "src": [{"title": "中国作家网（2026）：秦观与《蚕书》", "url": "https://www.chinawriter.com.cn/n1/2026/1113/c442005-40833371.html"}]},
 "鸽": {"year": 1600, "when": "明代", "title": "《鸽经》",
        "text": "中国养鸽历史悠久，殷墟妇好墓出土的玉鸽嘴短头圆，已像是家养鸽而非野鸽；唐代起出现画鸽名家。到了明代，出现了世界上最早的鸽文化专著《鸽经》，书中详细描述了当时家鸽的花色品种和饲养技术，收集了有关鸽子的历史典故和诗词，并提出“凡家有不肥之叹者，当养斯禽”的建议，即家境不富裕的人家可以养鸽增加收入。清代宫廷画家又绘有四种工笔写真、彩绘极精的鸽谱，兼具科学价值和艺术价值。",
        "place": "明代中国", "lng": 116.4, "lat": 36.0,
        "src": [{"title": "新浪新闻（2016）：中国人在商代就开始饲养鸽子——从妇好墓玉鸽到《鸽经》与清宫鸽谱", "url": "https://news.sina.cn/2016-10-16/detail-ifxwviax9860739.d.html"}],
        "note": "《鸽经》作者与成书年代，来源只说“明代”，本条年份仅示意。"},
}
for h in H:
    m = ADD.get(h["animal"])
    if m and not any(x["title"] == m["title"] for x in h["milestones"]):
        h["milestones"].append(m)
        h["milestones"].sort(key=lambda x: x["year"])
P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
