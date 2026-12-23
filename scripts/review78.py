#!/usr/bin/env python3
"""第七十八次复查：核对第102—110次扩充的18个条目；给正定条补遗址背景出处。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
for f in foods:
    if f["name"] == "正定遗址里的宋金之变：从小麦到粟":
        f["place"] = "河北正定开元寺南广场遗址"
        a = "考古发掘显示，这处遗址的文化层厚3至6米，晚唐、五代、北宋、金、元、明、清7个时期连续叠压。"
        if "连续叠压" not in f["text"]:
            f["text"] = f["text"].replace("遗址中宋、金两层文化堆积清晰。", "遗址中宋、金两层文化堆积清晰。" + a)
        u = "https://cn.chinadaily.com.cn/a/201910/28/WS5db69510a31099ab995e83e7.html"
        if u not in {s.get("url") for s in f["src"]}:
            f["src"].append({"title": "中国日报网（北京青年报）：正定开元寺南广场遗址——7个时期文化层连续叠压", "url": u})
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("ok")
