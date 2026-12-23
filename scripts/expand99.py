#!/usr/bin/env python3
"""第九十九次扩充：泉州湾宋代海船——一船香料、悦宾饭馆——第一家个体饭馆。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "泉州湾宋代海船：一船香料", "cat": "调味", "era": "宋", "year": 1277, "when": "南宋末（约1277年沉没）；1973年发现，1974年发掘", "origin": "外来", "from": "南海诸国与印度洋", "route": "南海",
  "place": "福建泉州后渚港", "lng": 118.68, "lat": 24.90,
  "text": "宋代陆上通西域的道路受阻，对外交往主要靠海路，朝廷在泉州等沿海城市设“市舶司”管理外贸，类似今天的海关：进口货物先按10%到40%不等的税率缴税，才能公开出售。泉州后渚港古称“刺桐港”，是宋元泉州港的中心。1973年当地在海滩下发现一艘沉船，1974年发掘，出土14类69项遗物，其中数量最多的是香料药物，堪称一条“香料之船”：降真香和檀香各舱都有，未经加工的香木重4700多斤，还有沉香、乳香、龙涎香、槟榔，以及约5升胡椒。研究者认为这艘船建造于1271年以前，约在1277年前后沉没。过去学界多认为它是从苏门答腊的三佛齐返航，澳门大学杨斌根据香料产地（降真香来自南亚的印度黄檀，乳香、龙涎香只产于阿拉伯和印度洋）和船上的马尔代夫海贝，认为它更可能是往返印度洋的“泉舶”，沿途也停靠东南亚港口。2021年，“泉州：宋元中国的世界海洋商贸中心”列入《世界遗产名录》。",
  "note": "沉船的航线与沉没经过，学界有不同推断。",
  "src": [S("香港教育局：泉州湾宋代海船与宋代市舶司（进口税率10%—40%）", "https://www.edb.gov.hk/attachment/sc/curriculum-development/kla/pshe/references-and-resources/chinese-history/Microhistory/4_Song_sc.docx"), S("澎湃新闻（杨斌）：刺桐往事——一艘宋代泉州海船的印度洋之旅", "https://www.thepaper.cn/newsDetail_forward_13804111"), S("界面新闻：泉州申遗成功与宋元泉州港", "https://www.jiemian.com/article/6400997.html"), S("Springer：宋代南海两种贸易模式（南海I号与泉州湾沉船）", "https://link.springer.com/doi/10.1007/s41826-020-00029-z")]},
 {"name": "悦宾饭馆：第一家个体饭馆", "cat": "器具与习惯", "era": "改革开放以来", "year": 1980, "when": "1980年9月30日试营业", "origin": "本土",
  "place": "北京东城区翠花胡同", "lng": 116.41, "lat": 39.92,
  "text": "1979年国务院首次提出恢复和发展个体经济，但当时个体执照多发给修理、服务和手工业，还没有发过餐饮执照的先例。北京内燃机厂厨师郭培基和在别人家做保姆做饭的妻子刘桂仙，月收入合起来不到100元，几个孩子待业在家，便想开饭馆过日子。刘桂仙一个月里天天去东城区工商局问执照的事，工商局副局长上门家访后特批了一张3个月的临时餐饮执照。夫妇俩把自家3间平房中的一间改成饭馆，1980年9月30日试营业，以鸭子为主打，有香酥鸭、麻辣鸭、八宝鸭等7款菜，1元一份，第一天营业额就超过50元，接近夫妻俩一个月的工资，翠花胡同挤满了看热闹的街坊。《北京晚报》报道了这家“本城区第一家个体经营的”饭馆。这家店至今仍在原址营业，保留着手写菜单，招牌菜有蒜泥肘子、锅烧鸭等。",
  "src": [S("新京报：北京首家个体经营餐馆悦宾饭馆（1979年恢复个体经济、营业执照、招牌菜）", "https://m.bjnews.com.cn/detail/166755609414815.html"), S("我们的中国故事：悦宾餐厅诞生记（郭培基夫妇、试营业、7款鸭菜、首日营业额）", "https://www.ourchinastory.com/cn/11780"), S("我们的中国故事：改革开放第一间民营餐厅（临时执照、《北京晚报》报道）", "https://www.ourchinastory.com/zh/1947/%E6%94%B9%E9%9D%A9%E9%96%8B%E6%94%BE%E7%AC%AC%E4%B8%80%E9%96%93%E6%B0%91%E7%87%9F%E9%A4%90%E5%BB%B3-%E7%94%B1%E5%90%83%E4%B8%8D%E9%A3%BD%E5%88%B0%E7%BE%8E%E9%A3%9F%E5%A4%A7%E5%9C%8B-"), S("环球网：改革开放40年餐饮业（悦宾饭馆开业时翠花胡同挤满街坊）", "https://finance.huanqiu.com/roll/2018-08/12620923.html"), S("上海日报：China's first private restaurant", "https://archive.shine.cn/feature/ideal/Chinas-first-private-restaurant/shdaily.shtml")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
