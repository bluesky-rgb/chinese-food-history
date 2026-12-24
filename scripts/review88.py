#!/usr/bin/env python3
"""第八十八次复查：畜牧“牛”专题补明代禁宰耕牛。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
M = {"year": 1368, "when": "明初《大明令》《明律》", "title": "明律禁宰耕牛",
     "text": "牛对传统社会最重要的用途是耕田，历代法律多限制宰杀牛只。台湾学者连启元研究指出，明初的《大明令》和《明律》严格规定：因病而死的耕牛必须先向官府申报，才能开剥宰杀；私宰、误杀或故意杀牛都有相应惩处。但从明代中期起，地方上违禁杀牛的情形时有发生，京师尤其普遍，官府虽屡次重申禁令仍难禁绝。原因一方面在于各民族饮食习惯和市场需求不同，另一方面也与社会风气的变化有关。禁宰耕牛的法令与现实中的牛肉消费之间，始终存在拉锯。",
     "place": "南京（明初京师）", "lng": 118.8, "lat": 32.05,
     "src": [{"title": "明代研究（2015）：连启元《明代禁杀牛只的相关法令与社会风气变迁》", "url": "https://ming.cnhis.ncnu.edu.tw/wp-content/uploads/2015/06/ming24_03Lien_full.pdf"}]}
for h in H:
    if h["animal"] == "牛" and not any(m["title"] == M["title"] for m in h["milestones"]):
        h["milestones"].append(M)
        h["milestones"].sort(key=lambda m: m["year"])
P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
