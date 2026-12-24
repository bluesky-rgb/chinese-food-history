#!/usr/bin/env python3
"""第八十六次复查：转基因条目改名，标题与正文一致（正文未涉及抗虫棉）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
OLD, NEW = "转基因作物：从抗虫棉到玉米大豆产业化", "转基因作物：从安全证书到玉米大豆产业化"
for f in foods:
    if f["name"] == OLD:
        f["name"] = NEW
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("ok")
