#!/usr/bin/env python3
"""第八十次复查：唐代榷盐条目的时间表述改为与来源一致。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
for f in foods:
    if f["name"] == "唐代榷盐：第五琦与刘晏":
        f["when"] = "安史之乱期间第五琦行榷盐法（乾元二年即759年拜相）；宝应年间（762—763）刘晏主持盐法改革；贞元十六年（800）设两池榷盐使"
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("ok")
