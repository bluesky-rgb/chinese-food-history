#!/usr/bin/env python3
"""第六十八次扩充（清代食书）：《醒园录》。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "《醒园录》", "cat": "器具与习惯", "era": "清", "year": 1770, "when": "清乾隆年间（李化楠撰，其子李调元整理编刊）", "origin": "本土",
  "place": "四川罗江（李化楠、李调元父子故乡）", "lng": 104.51, "lat": 31.32,
  "text": "《醒园录》是四川罗江人李化楠在浙江做地方官时收集的饮食资料，由儿子李调元（1734—1803）整理刊行。李调元是乾隆年间进士，1782年得罪权相和珅被流放伊犁，后以母老赎归，在家乡刻书、藏书十万卷，编成大型丛书《函海》，也编刊了父亲的《醒园录》。全书分上下两卷，共121则，涉及调味品、菜肴、糕点小吃、腌腊食品、饮料和食品贮藏，所收菜点以江南风味为主，也有四川本地风味、少数北京风味和西洋品种，腌菜的种类尤其多。书里有“煮鱼翅法”，也有“做满洲饽饽法”：外皮用白面配猪油、滚水揉匀，内面用白面配猪油揉熟，两块合起来卷成小块，包核桃肉等馅，下炉烙熟。因为作者和刊刻者都是四川人，书里又记了腌卤等做法，四川学者把它称为第一本川菜菜谱，川菜界也据它复原过不少菜式。",
  "note": "“第一本川菜菜谱”“李调元是川菜之父”是四川学者的评价；书中菜点实际以江南风味为主。",
  "src": [S("Simplelits：醒园录（上下2卷121则、江南风味为主兼有四川、北京、西洋品种）", "https://simplelits.com/books/classical/classical-04793-醒园录"), S("川观新闻：李调元——编刊《醒园录》、“川菜之父”之说、《函海》", "https://cbgc.scol.com.cn/news/299854"), S("澎湃新闻（方志四川）：王国平《李调元：贯通古今的巴蜀大才》（1734—1803、1782年流放伊犁）", "https://m.thepaper.cn/newsDetail_forward_10414807"), S("澎湃新闻：清代菜单里的“白面饽饽”（引《醒园录》做满洲饽饽法）", "https://www.thepaper.cn/newsDetail_forward_6454432")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
