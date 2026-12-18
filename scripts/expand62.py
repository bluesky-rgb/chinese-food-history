#!/usr/bin/env python3
"""第六十二次扩充（汉简）：张家山汉简《二年律令》里的赐食、赐酒与脯肉禁令。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "《二年律令》里的赐食、赐酒与脯肉禁令", "cat": "器具与习惯", "era": "秦汉", "year": -186, "when": "西汉初年，一般认为是吕后二年（前186年）施行的律令", "origin": "本土",
  "place": "湖北江陵张家山（竹简出土地）", "lng": 112.18, "lat": 30.35,
  "text": "张家山汉简《二年律令》共526枚竹简，抄有二十多种汉初律令，简文中有优待吕后之父吕宣王亲属的条文，所以一般认为是吕后二年的法律。其中几条直接管到吃喝。《赐律》规定朝廷赏赐酒食按官秩和爵位分等：给官吏赐酒食，大致“秩百石而肉十二斤、酒一斗”，斗食、令史肉十斤，佐史八斤、酒七升；没有爵位的平民，“饭一斗、肉五斤、酒大半斗、酱少半升”；司寇、徒隶则是饭一斗、肉三斤、酒少半斗。宴席上的饭食也分等：二千石的官吏糳米、粲米、糯米饭各一“盛”，醋、酱各二升，芥一升；千石到六百石的两盛，五百石以下一盛、酱半升，而“食一盛用米九升”。还有一条“赐酒者勿予食”，赏了酒就不再管饭。《传食律》接着秦律规定出差伙食：车大夫粺米半斗，“参食”（整理者释为一日三餐），随从吃粝米，酱、盐按分数升定量；使者路过不办事的县，“毋过再食”，停留超过十天的，就发米让他自己做饭；随从人数也按官秩限定。另有一条食品安全法：凡吃了干肉（脯肉）致人中毒、伤病的，剩下的要立刻全部烧掉，官府的脯肉也一样；该烧不烧的，主管官吏按盗窃论处。",
  "note": "“参食”释为一日三餐是整理者意见；也有学者按秦简“旦半夕参”把“参”理解为三分之一斗的分量。",
  "src": [S("武汉大学简帛研究中心：张家山汉简《二年律令》读记（订补稿，连载二）（赐律分等表）", "http://m.bsm.org.cn/?hanjian%2F4396.html="), S("新法家：张家山汉简《二年律令》释文（带简号：传食律232—237、赐律286—302）", "https://www.xinfajia.net/503.html"), S("知乎：张家山汉简《（吕后）二年律令》（含部分注释：526枚、吕宣王条文、脯肉条、参食注）", "https://zhuanlan.zhihu.com/p/622707601")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
