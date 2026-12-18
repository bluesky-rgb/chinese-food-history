#!/usr/bin/env python3
"""第六十一次扩充（秦简）：《传食律》里的公务伙食标准。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "《传食律》里的公务伙食标准", "cat": "器具与习惯", "era": "秦汉", "year": -216, "when": "睡虎地秦简《秦律十八种·传食律》（墓葬年代前217年）", "origin": "本土",
  "place": "秦都咸阳（邮驿体系的中心；简出湖北云梦）", "lng": 108.71, "lat": 34.33,
  "text": "秦代官员出差，在沿途邮驿“传舍”吃饭，伙食按身份写进了法律。睡虎地秦简《传食律》规定：御史派出的使者，“食粺米半斗，酱驷（四）分升一，采（菜）羹，给之韭葱”；有爵位的，官大夫以上按爵级供应；使者的随从吃粝米半斗，驾车的仆人只有三分之一斗。爵位在“不更”到“谋人”之间的，粺米一斗、酱半升、菜羹，另给马匹草料各半石；“上造”以下以及没有爵位的佐、史、卜、史等小吏，只有粝米一斗、菜羹，加盐二十二分之二升。“粝米”是粗米，“粺米”是加工较精的米，《说文解字注》称“米之率：粝十，粺九”；同批简里也有粟一石六斗大半斗舂为粝米一石、粝米一石再舂为九斗𥖹米的折算。可见主食的精粗、分量、给不给酱和葱韭，都随身份递减。西北政法大学闫晓君的研究指出，秦汉《传食律》主要从主食精粗、数量、佐料和饮食器具几方面作规定，张家山汉简、岳麓秦简也有类似条文；岳麓秦简中还有秦廷禁止低级军官向新入职军吏索要酒肉、“共分饮食”的法令，违者罚金。",
  "note": "“半斗”“一斗”是每餐还是每天的标准，整理者译为“每餐”，也有文章理解为每天，此处不作换算。",
  "src": [S("中研院史语所文物图象研究室：《睡虎地秦墓竹简》秦律十八种·传食律（179—182简）与粟米折算（41简）", "https://w9.ihp.sinica.edu.tw/wenwu/posts/320"), S("西北政法大学中华法系研究：闫晓君《秦汉行书律与帝国行政运作》（《传食律》分析）", "https://zhfx.nwupl.edu.cn/hsdt/100049.htm"), S("古诗文网：秦律十八种·传食第十四原文", "https://m.gushiwen.cn/guwen/bookv_a655fff6e027.aspx"), S("腾讯新闻（学林随笔）：湖北云梦睡虎地秦简廉政规定（岳麓秦简禁“共分饮食”）", "https://news.qq.com/rain/a/20250701A01RND00")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
