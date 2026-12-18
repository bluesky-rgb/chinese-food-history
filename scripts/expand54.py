#!/usr/bin/env python3
"""第五十四次扩充（东北）：冻梨与东北冻货。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "冻梨与东北冻货", "cat": "水果与坚果", "era": "改革开放以来", "year": 2024, "when": "东北冬季的传统储藏法，2020年代随冰雪旅游走红", "origin": "本土",
  "place": "辽宁沈阳（小河沿早市）", "lng": 123.43, "lat": 41.80,
  "text": "东北冬天气温能降到零下三四十度，整个户外就是一座“天然大冰箱”。为了在漫长的冬季保存食物，东北人发展出储菜窖、雪地埋肉等办法，也把水果放在屋外自然冷冻，做成“冻货”。冻梨、冻柿子、冻花红（冻海棠果）是常见的“冻果三件套”：冻梨黑得发亮，冻柿子挂着白霜。冻果不能直接吃，要先放进凉水里“缓一缓”，几分钟后表面结出一层脆冰壳，里面的果肉就软了。梨肉里原本有沙沙的“石细胞团”，冷冻后会变小，果肉变得细密绵软，可以小口咬开果皮，把果肉像果冻一样吸着吃；冻柿子则揭开蒂、插根吸管吸，或用勺子挖着吃；海棠果冻过后酸涩转为甘甜。在屋里烧得暖烘烘的年夜饭之后，吃个冰凉的冻梨“解腻”，是东北人的过年记忆。除了冻果，冬天的东北早市上还有冻豆腐、冻豆包、冻鸡、冻鱼等，被游客称为“冻物乐园”；近年冻梨还被切片摆盘、做成“冻梨拿铁”，成了冰雪旅游的招牌。",
  "src": [S("新华网：周末到东北｜逛“冻物乐园”，感受乡味与烟火（2024）", "https://www.news.cn/local/20241222/2fe085bbf5c14b729980adc9a7be5d82/c.html"),
          S("中国日报网：东北过大年——冰雪滋养出独有文化景观（户外冰箱、储菜窖、雪地埋肉）", "https://cn.chinadaily.com.cn/a/202501/08/WS677e372fa310b59111dace48.html"),
          S("中华网：东北“冻果三件套”与“缓一缓”", "https://news.china.com/socialgd/10000169/20260131/49212791.html"),
          S("澎湃新闻：东北冻梨的吃法与石细胞的变化（参考王文辉等《我国冻梨生产历史、产业现状与问题分析》）", "https://www.thepaper.cn/newsDetail_forward_26003205")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
