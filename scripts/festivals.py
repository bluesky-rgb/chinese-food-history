#!/usr/bin/env python3
"""把节令食俗条目按岁时顺序整理进 meta.json 的 festivals。只收正文里写明与该节日相关的条目。可重复运行。"""
import json
from pathlib import Path
R = Path(__file__).resolve().parent.parent
M = R / "data" / "meta.json"
meta = json.loads(M.read_text(encoding="utf-8"))
names = {f["name"] for f in json.loads((R / "data" / "foods.json").read_text(encoding="utf-8"))}
fests = [
 {"name": "过年", "date": "腊月至正月初", "foods": ["饺子", "年糕", "屠苏酒", "杀猪菜"]},
 {"name": "立春", "date": "公历2月4日前后", "foods": ["春盘与春饼"]},
 {"name": "元宵", "date": "正月十五", "foods": ["汤圆（浮元子）"]},
 {"name": "二月二", "date": "二月初二", "foods": ["二月二挑菜与“吃龙”"]},
 {"name": "寒食清明", "date": "公历4月5日前后", "foods": ["寒食冷食与青团"]},
 {"name": "端午", "date": "五月初五", "foods": ["粽子（角黍）", "菖蒲酒与雄黄酒"]},
 {"name": "七夕", "date": "七月初七", "foods": ["巧果"]},
 {"name": "中秋", "date": "八月十五", "foods": ["月饼"]},
 {"name": "重阳", "date": "九月初九", "foods": ["重阳糕与菊花酒"]},
 {"name": "冬至", "date": "公历12月22日前后", "foods": ["冬至馄饨与冬至团"]},
 {"name": "腊八", "date": "腊月初八", "foods": ["腊八粥"]},
]
miss = [n for f in fests for n in f["foods"] if n not in names]
assert not miss, miss
meta["festivals"] = fests
M.write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("festivals", len(fests), "foods", sum(len(f["foods"]) for f in fests))
