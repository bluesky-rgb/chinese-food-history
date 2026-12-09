#!/usr/bin/env python3
"""第八次扩充：徽州、客家、傣族、彝族饮食（每条附出处）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "傣族香竹饭", "cat": "主食", "era": "改革开放以来", "year": 1995, "when": "傣家传统吃法，今为版纳名小吃", "origin": "本土",
  "place": "云南西双版纳景洪", "lng": 100.8, "lat": 22.0,
  "text": "傣族喜食糯米，西双版纳的傣家把泡过的糯米装进香竹筒，用芭蕉叶塞住筒口，放进火灰里焐或在炭火上烤，熟后用木锤敲开竹筒，饭柱外裹着一层竹膜，带竹香。每年11月到次年2月香竹内膜最香，做出的饭最好。哈尼族也用竹筒烹鸡，竹子在版纳各族饮食中用途很广。",
  "note": "起源年代没有文献记载，年份只用于在时间轴上排序。",
  "src": [S("西双版纳本地宝：香竹饭做法与时令", "https://m.bendibao.com/show417826_2.html"),
          S("中国科学院西双版纳热带植物园：生活因植物而精彩（傣家竹筒饭）", "https://ir.xtbg.ac.cn/bitstream/353005/2877/1/%e7%94%9f%e6%b4%bb%e5%9b%a0%e6%a4%8d%e7%89%a9%e8%80%8c%e7%b2%be%e5%bd%a9.pdf")]},
 {"name": "客家盐焗鸡", "cat": "名菜与小吃", "era": "改革开放以来", "year": 2011, "when": "流传已久，2011年惠州提议打造“东江盐焗鸡”品牌", "origin": "本土",
  "place": "广东惠州", "lng": 114.42, "lat": 23.11,
  "text": "客家招牌菜，流行于广东惠州、河源、梅州、深圳等地。整鸡用米酒、沙姜腌过，裹上抹油的玉扣纸，埋进炒到约130℃的粗盐里焗熟，皮爽肉滑。惠州酒家后来推出真空包装的“东江盐焗鸡”，地方政协委员提议把它做成城市特产品牌。",
  "note": "常见说法是客家先民迁徙时用盐腌鸡便于保存携带，这只是民间传说，没有找到文献依据。",
  "src": [S("澎湃新闻：这些盐焗菜的技术要点", "https://m.thepaper.cn/newsDetail_forward_25590066"),
          S("凤凰网：将“东江盐焗鸡”做成地方特色品牌", "https://news.ifeng.com/c/7fbZnSTrtjw")]},
 {"name": "彝族坨坨肉", "cat": "肉食与水产", "era": "改革开放以来", "year": 2016, "when": "彝家传统待客与过年肉食", "origin": "本土",
  "place": "四川凉山西昌", "lng": 102.27, "lat": 27.89,
  "text": "凉山彝族把猪、牛、羊、鸡连骨带肉砍成拳头或核桃大小的块，冷水下锅煮到刚熟就捞出，拌上盐、木姜子、辣椒等，用手抓着吃，常配一碗酸菜汤解腻。彝历新年杀年猪必做坨坨肉；待客时现宰牲畜，肉块越大越显主人好客，最尊贵的客人以“打牛”相待。",
  "note": "起源年代没有文献记载，年份只用于在时间轴上排序。",
  "src": [S("中国作家网：彝历新年与坨坨肉", "https://www.chinawriter.com.cn/n1/2016/1125/c404100-28896598.html"),
          S("买购网：坨坨肉与彝族待客习俗", "https://www.maigoo.com/citiao/154662.html")]},
 {"name": "徽州臭鳜鱼", "cat": "肉食与水产", "era": "改革开放以来", "year": 2025, "when": "相传约200年前，2025年注册集体商标", "origin": "本土",
  "place": "安徽黄山", "lng": 118.3, "lat": 29.7,
  "text": "当地又叫桶鲜鱼、腌鲜鱼。鲜鳜鱼抹盐或淋淡盐水，层层码进杉木桶，压上石头发酵，每天翻动，闻着臭、吃着香，再煎后配五花肉、笋红烧。2025年10月“徽州臭鳜鱼”集体商标获准注册，同年11月首批500公斤出口新加坡；黄山还在本地培育吃人工饲料的鳜鱼，改变过去靠外省供鱼的局面。",
  "note": "相传约200年前沿江鱼贩冬天用木桶装鳜鱼挑进徽州山区，途中洒淡盐水防腐，鱼到屯溪时已有特殊气味，这是民间传说。",
  "src": [S("澎湃新闻：臭鳜鱼的腌制工艺", "https://www.thepaper.cn/newsDetail_forward_12661707"),
          S("新京报：徽州臭鳜鱼集体商标与出口", "https://www.bjnews.com.cn/detail/1795246073189803.html"),
          S("买购网：臭鳜鱼的桶鱼传说", "https://m.maigoo.com/citiao/156432.html")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
