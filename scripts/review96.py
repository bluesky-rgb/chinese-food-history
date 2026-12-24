#!/usr/bin/env python3
"""第九十六次复查：新增“郫县豆瓣”后，在“回锅肉”中补上参见。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
OLD = "（参见“‘湖广填四川’与移民的餐桌”）"
NEW = "（参见“郫县豆瓣”“‘湖广填四川’与移民的餐桌”）"
for f in foods:
    if f["name"] == "回锅肉" and OLD in f["text"] and NEW not in f["text"]:
        f["text"] = f["text"].replace(OLD, NEW)
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("ok")
