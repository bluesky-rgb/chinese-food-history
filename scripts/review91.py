#!/usr/bin/env python3
"""第九十一次复查：蜜蜂节点中“刘诜”的汉字写法未经核实，改为按来源原文的拼写表述。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
OLD = "刘诜（1269—1351）的《蜂赋》是古代篇幅最长的咏蜂赋"
NEW = "元初文人Liu Shen（1269—1351，来源只给出拼音）所作《蜂赋》，是古代篇幅最长的咏蜂赋"
for h in H:
    for m in h["milestones"]:
        if OLD in m["text"]:
            m["text"] = m["text"].replace(OLD, NEW)
P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
