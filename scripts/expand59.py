#!/usr/bin/env python3
"""第五十九次扩充（西北简牍）：居延汉简里的戍卒口粮。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "居延汉简里的戍卒口粮", "cat": "主食", "era": "秦汉", "year": -31, "when": "西汉中后期（简文有建始二年即前31年、永始三年即前14年等纪年）", "origin": "本土",
  "place": "甲渠候官（今内蒙古额济纳破城子）", "lng": 100.98, "lat": 41.77,
  "text": "居延汉简出自额济纳河流域的汉代烽燧遗址：1930—1931年西北科学考查团仅在甲渠候官（破城子）就发现约五千二百枚，甘肃居延考古队1972年调查、1973—1974年发掘破城子等处，又出土近两万枚。简中大量是边塞的物资账簿，让我们看到两千年前戍边士兵每天吃什么。按京都大学富谷至的研究，都尉府以下的吏卒按月领取谷物，叫作“廪”，以粟为主，也有麦、黍、粱米等，领取者不只吏卒，还包括戍卒的家属。据赵充国等人的奏议，汉代军粮标准大约每人每月1.8至2.66石；居延简还显示发放量随季节浮动，白昼长、农忙的五到十月略多，冬春略少，遇到“田卒剧作”（屯田士兵劳作繁重）时也会加量。盐同样由官府统一配给：简文“出盐二石一斗三升，给食戍卒七十一人”说明每名戍卒每月定量三升，盐平时存放在候官的仓阁里，各部每月派人去领，并登记在《盐出入簿》《廪盐名籍》上。研究者注意到这个食盐定量远高于今天营养学的标准。",
  "src": [S("清华大学出土文献研究与保护中心《出土文献》第二辑：居延汉简《盐出入簿》《廪盐名籍》与戍卒食盐", "https://www.ctwx.tsinghua.edu.cn/__local/0/70/95/C2D6CC66C1C47DD8A1946775B9B_4A9812ED_103DBA.pdf?e=.pdf"), S("冨谷至：漢代穀倉制度——エチナ川流域の食糧支給より（《东方学报》京都第68册，1996）", "https://repository.kulib.kyoto-u.ac.jp/dspace/bitstream/2433/66775/1/jic068_001.pdf"), S("永田英正：居延漢簡の集成三（《东方学报》京都第51册；1972—1974年调查与发掘）", "https://repository.kulib.kyoto-u.ac.jp/dspace/bitstream/2433/66561/1/jic051_461.pdf"), S("凤凰网：汉代军人的饮食供给标准（赵充国奏议、居延简季节浮动）", "https://news.ifeng.com/c/7l0vfAukpPQ"), S("刘增贵：居延汉简所见汉代边境饮食生活（《古今论衡》第3期，1999）", "https://www1.ihp.sinica.edu.tw/Publications/Disquisition/46/Article/419")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
