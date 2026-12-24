#!/usr/bin/env python3
"""第九十八次复查：全库参见名称校验，修正“唐代茶叶入吐蕃”中不存在的参见“糌粑”。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
for f in foods:
    if f["name"] == "唐代茶叶入吐蕃":
        f["text"] = f["text"].replace("（参见“糌粑”“酥油茶”", "（参见“青稞与糌粑”“酥油茶”")
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("ok")
