#!/usr/bin/env python3
"""第一百零三次扩充（宋代饮料与零食）：饮子、熟水与渴水；蜜煎与果子。并给“四司六局”补第二出处。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "宋代饮子、熟水与渴水", "cat": "饮品", "era": "宋", "year": 1100, "when": "北宋东京、南宋临安", "origin": "本土",
  "place": "开封（北宋东京）", "lng": 114.35, "lat": 34.80,
  "text": "宋人的日常饮料远不止茶和酒。张择端《清明上河图》里有些路边摊挂着“饮子”“香饮子”的招牌，卖的是用甘草、陈皮等药材煮出来的饮料，有点像今天的广东凉茶。“熟水”是把竹叶、稻叶或橘叶等稍炒，投入烧开的水里焖一会儿，捞出叶子加糖，装罐吊进深井里冰着；据元代《寿亲养老新书》记载，宋仁宗曾让御厨和医官评比熟水，紫苏熟水被评为第一。“渴水”则是把荔枝、杨梅、葡萄等多汁水果去皮去核，加水慢熬，滤渣后熬成黏稠的膏，封进小瓷罐，想喝时舀一点兑冰水。还有“点汤”：把茉莉、桂花、香橙、乌梅等花果盐腌、晒干、烘焙、碾粉密封，待客时冲泡，像今天冲速溶饮料。盛夏时东京和临安街头满是撑着青布伞卖冷饮的小摊，杨梅渴水、木瓜浆水、荔枝膏、冰雪甘草汤、冰雪冷元子、紫苏饮、绿豆水等加冰的冷饮，宋人统称“凉水”。",
  "note": "宋仁宗评熟水一事出自元代书籍的追记。",
  "src": [S("儒家网：宋朝的饮子、点汤与“凉水”", "https://www.rujiazg.com/article/20455"), S("食力foodNEXT：宋朝的渴水与熟水做法", "https://www.foodnext.net/science/scsource/paper/4470349787"), S("网易：宋代“熟水榜”与紫苏熟水（引《寿亲养老新书》）", "https://c.m.163.com/news/a/KSDFIS7P0556CWB7.html"), S("海峡都市报：古人的冷饮——浆水、饮子、熟水、冷元子、渴水", "https://hxdsb.fjdaily.com/pc/att/202306/20/bf4114d3-f2c1-4d39-a991-9535267df83f.pdf")]},
 {"name": "宋代的蜜煎与“果子”", "cat": "水果与坚果", "era": "宋", "year": 1150, "when": "北宋至南宋", "origin": "本土",
  "place": "杭州（南宋临安）", "lng": 120.17, "lat": 30.25,
  "text": "用蜜或糖渍果品由来已久：《礼记·内则》有“枣栗饴蜜以甘之”，《三国志》记吴主孙亮让宦官去库房取“蜜渍梅”。蜜饯原称“蜜煎”，是把花果放进糖蜜里煎熬，逼出水分，既增甜又耐存。唐代从印度学会熬蔗糖后，糖比蜂蜜更便于大量加工，到宋代蜜饯果脯品种大增：蔡襄《荔枝谱》讲到先榨去荔枝汁再蜜煮，《东京梦华录》有煎西京雪梨，《梦粱录》有“十色蜜饯”，《西湖老人繁胜录》有蜜金橘、蜜木瓜等。宋人所说的“果子”是生果、干果、凉果、蜜饯、饼食的总称，承办筵席的“四司六局”里既有果子局，又有蜜煎局。南宋宫廷还流行雕花蜜饯，如蜜冬瓜鱼、雕花金橘、青梅荷叶、雕花姜，小巧剔透；酒楼里也有小贩穿梭兜售杏、枣、李、橄榄、金橘、龙眼、荔枝等蜜渍果品。“糖霜玉蜂儿”其实是糖渍莲子。",
  "src": [S("北京旅游网：蜜饯果脯——甜蜜的非遗美食（《礼记》、孙亮蜜渍梅、蔗糖、宋代蜜饯）", "https://www.visitbeijing.com.cn/article/49l0FKk8gcJ"), S("京报网：宋代雕花蜜饯、果子与四司六局", "https://news.bjd.com.cn/2022/09/02/10142987.shtml"), S("网易：蜜饯原称“蜜煎”与宋代的十色蜜饯", "https://163.com/dy/article/GQ2MDE7R0543LPNW.html"), S("食力foodNEXT（《食在宋朝》）：糖霜玉蜂儿是蜜饯莲子", "https://www.foodnext.net/life/culture/paper/5593415273")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
for f in foods:
    if f["name"] == "四司六局":
        u = "https://news.bjd.com.cn/2022/09/02/10142987.shtml"
        if u not in {s.get("url") for s in f["src"]}:
            f["src"].append(S("京报网：宋代专司宴请的“四司六局”名目（果子局、蜜煎局）", u))
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
