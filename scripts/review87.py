#!/usr/bin/env python3
"""第八十七次复查：畜牧“羊”专题补西汉卜式牧羊与《卜式养羊法》。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
M = {"year": -120, "when": "西汉武帝时（约前2世纪）", "title": "卜式牧羊",
     "text": "据《史记·平准书》，河南郡人卜式家以耕种畜牧为业，他分家时只取羊百余头，入山牧羊十余年，羊群繁衍到一千多头。汉武帝连年对匈奴用兵、财政吃紧，卜式主动上书愿捐出一半家产助边，后来被任为郎，官至御史大夫，成了从牧羊人到朝廷重臣的典型。《隋书·经籍志》注录梁代有《卜式养羊法》一卷，早已亡佚，清人马国翰《玉函山房辑佚书》辑出一卷，内容涉及羊的饲料、喂养、羊群管理、放牧、繁殖和羊圈修建清理，主张“起居以时，调其宜适”，并说“牧羊如治民，恶者辄去，毋令败群”，即及时淘汰劣羊以免影响整群，是中国现存最早的羊书之一。",
     "place": "河南郡（今河南洛阳一带）", "lng": 112.45, "lat": 34.62,
     "src": [{"title": "司马迁《史记·平准书》"},
             {"title": "腾讯新闻（2026）：从牧羊人到位列九卿的卜式", "url": "https://news.qq.com/rain/a/20260715A02TOM00"},
             {"title": "Simplelits：卜式《养羊法》解题（《隋书·经籍志》著录、马国翰辑本）", "url": "https://simplelits.com/books/classical/classical-05529-%E5%85%BB%E7%BE%8A%E6%B3%95"}]}
for h in H:
    if h["animal"] == "羊" and not any(m["title"] == M["title"] for m in h["milestones"]):
        h["milestones"].append(M)
        h["milestones"].sort(key=lambda m: m["year"])
P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
