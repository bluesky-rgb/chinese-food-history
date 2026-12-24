#!/usr/bin/env python3
"""第一百五十七次扩充：武汉鸭脖与休闲卤味。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "武汉鸭脖与休闲卤味", "cat": "名菜与小吃", "era": "改革开放以来", "year": 1991, "when": "1991年前后汉口精武路兴起；2000年代成为全国性小吃；2012年、2016年煌上煌与周黑鸭先后上市", "origin": "本土",
  "place": "湖北武汉（汉口精武路）", "lng": 114.27, "lat": 30.59,
  "text": "卤鸭脖到处都有，但成为“武汉名片”，要从汉口精武路说起：据介绍，鸭脖源自重庆、四川一带的麻辣卤味配方，1991年这种生意在武汉精武路兴起，很快仅精武路一带就有十几家店，除了鸭脖，还卖鸭翅、鸭掌、鸭舌、卤藕等。让它红遍全国的推手之一是湖北作家池莉的中篇小说《生活秀》：小说以汉口吉庆街小饭馆为背景，把鸭脖子写成了夜市小吃，改编成电影后，鸭脖开始单独售卖，2004年有人到北京簋街开设鸭脖专营店。与此同时，一批休闲卤味企业从街边小店起家：1993年南昌下岗女工徐桂芬用一口锅、一个炉子、一辆三轮车创办煌上煌；1994年重庆人周富裕到武汉跟姐姐学做卤菜，结合家乡口味开了“富裕怪味鸭”，2005年注册“周黑鸭”商标；同年绝味鸭脖在长沙开出第一家店。煌上煌2012年在深交所上市，周黑鸭2016年在香港上市，与绝味并称“卤味三巨头”。鸭脖走红也和养殖业的账有关：鸭肉卖不上价，鸭脖、鸭锁骨、鸭舌等副产品单独定价，反而撑起了屠宰分割的利润（参见“潮汕卤鹅”）。",
  "note": "鸭脖“源自重庆卤味”“1991年起于精武路”等说法出自媒体介绍；小说影响一说为评论者观点。",
  "src": [S("关键评论网：武汉鸭脖与精武路、池莉《生活秀》", "https://www.thenewslens.com/article/153994"), S("36氪：卤味三巨头的崛起（煌上煌1993、周黑鸭、绝味）", "https://www.36kr.com/p/2957913648236037"), S("钛媒体：卤味行业品牌创立时间与休闲卤味、佐餐卤味", "https://www.tmtpost.com/6420298.html"), S("界面新闻：周黑鸭创始人1994年来武汉学做酱鸭", "https://m.jiemian.com/article/6402806.html"), S("网易：鸭脖与鸭子副产品定价", "https://c.m.163.com/news/a/LC7B8ED60543BDKX.html")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
