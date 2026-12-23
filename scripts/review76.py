#!/usr/bin/env python3
"""第七十六次复查：给仅有单一出处的“黍”“黄牛、绵羊、山羊”补第二出处并按新出处修订。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
def add(m, *ss):
    have = {s.get("url") for s in m["src"]}
    for s in ss:
        if s.get("url") not in have: m["src"].append(s); have.add(s.get("url"))
for f in foods:
    if f["name"] == "黍（黄米）":
        add(f, {"title": "Scientific Reports（2018）：华北9处遗址淀粉粒——气候变化与黍粟的选择驯化，早期驯化证据约在距今8700年", "url": "https://www.nature.com/articles/s41598-018-26218-6.pdf"})
    if f["name"] == "黄牛、绵羊、山羊":
        f["when"] = "绵羊距今5600—5000年；黄牛距今5000多年"; f["year"] = -3600
        f["text"] = ("动物考古显示，中国最早的家养动物是狗，绵羊和黄牛出现得晚得多，而且是从外面传进来的。"
                     "迄今能确认的最早家养绵羊，出在距今5600年至5000年的甘肃、青海一带：甘肃天水师赵村遗址的墓葬和青海民和核桃庄马家窑文化墓葬里都随葬了绵羊骨骼；"
                     "此后黄河中上游许多遗址都有绵羊骨，数量越来越多。DNA研究显示绵羊最早起源于西亚。"
                     "家养黄牛最早见于5000多年前的甘肃地区，研究者认为是从中亚传入；河南柘城山台寺遗址（距今4500—4000年）还发现9头黄牛集中埋在一起。"
                     "山羊出现得更晚。羊除了提供肉，也提供奶。到周代，牛、羊、猪三牲齐备称为“一牢”，用于祭祀和待客的礼制。")
        f["note"] = "原依据的报道称青海喇家遗址有距今约5000年的家养绵羊，与上述最早绵羊年代的表述不尽一致，暂不写入正文。"
        add(f, {"title": "澎湃新闻（袁靖）：“六畜兴旺”——中国古代六种家养动物何时出现？", "url": "https://www.thepaper.cn/newsDetail_forward_1404957"},
               {"title": "维基文库：《古今图书集成·官常典》第375卷（《周礼》宰夫“三牲牛羊豕具为一牢”）", "url": "https://zh.wikisource.org/wiki/%E6%AC%BD%E5%AE%9A%E5%8F%A4%E4%BB%8A%E5%9C%96%E6%9B%B8%E9%9B%86%E6%88%90/%E6%98%8E%E5%80%AB%E5%BD%99%E7%B7%A8/%E5%AE%98%E5%B8%B8%E5%85%B8/%E7%AC%AC375%E5%8D%B7"})
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("ok")
