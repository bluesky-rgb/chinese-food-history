#!/usr/bin/env python3
"""第九十七次复查：畜牧“羊”补南江黄羊里程碑。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
M = {"year": 1998, "when": "1950年起选育，1973年定名，1998年认定", "title": "南江黄羊：首个自主选育的肉用山羊",
     "text": "四川巴中南江县本地山羊体型小、长得慢。1950年起，以王维春为代表的畜牧科技工作者把成都麻羊、金堂黑山羊的优良性状导入本地山羊，没有仪器就用刻了刻度的拐杖当测杖。1973年南江黄羊正式定名；1997年种公羊接连死亡，团队没有放弃，也没有改用波尔山羊导血。1998年经原农业部认定，它成为中国首个自主选育成功的肉用山羊品种。另一例是四川简阳：20世纪三四十年代引进努比亚奶山羊与本地山羊杂交，选育出简州大耳羊，2025年首次出口乌干达。",
     "place": "四川巴中南江县", "lng": 106.84, "lat": 32.35,
     "src": [{"title": "川观新闻：南江黄羊——跨越四十余年的育种长征", "url": "https://cbgc.scol.com.cn/news/8246998"}, {"title": "川观新闻：王维春与南江黄羊", "url": "https://cbgc.scol.com.cn/news/8219206"}, {"title": "川观新闻：简州大耳羊与出口乌干达", "url": "https://cbgc.scol.com.cn/news/8123307"}]}
for a in H:
    if a["animal"] == "羊" and not any(m["title"] == M["title"] for m in a["milestones"]):
        a["milestones"].append(M)
        a["milestones"].sort(key=lambda m: m["year"])
P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
