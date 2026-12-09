#!/usr/bin/env python3
"""第十六次扩充：港澳台与海外华人饮食（每条附出处）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "美式杂碎（Chop Suey）", "cat": "名菜与小吃", "era": "清", "year": 1886, "when": "1880年代美国华人餐馆", "origin": "本土",
  "place": "美国纽约、旧金山（地图标在移民故乡广东）", "lng": 113.26, "lat": 23.13,
  "text": "19世纪后期赴美的华南移民在唐人街开餐馆，把肉丝、豆芽、芹菜等用酱汁炒成一盘“杂碎”。1880年代它已出现在纽约，1886年有记者形容它是一道美味的炖菜，1890年代美国家政杂志刊出菜谱。1896年李鸿章访美后，报纸渲染他爱吃杂碎，掀起了美国人第一次大规模下中餐馆的热潮。",
  "note": "“李鸿章的厨师在1896年发明杂碎”是流行传说，学者认为不实——杂碎在此之前已经存在，餐馆和报纸只是借李鸿章的名气做宣传。",
  "src": [S("Smithsonian Magazine：Chop Suey, An American Classic", "https://www.smithsonianmag.com/smart-news/chop-suey-american-classic-180964610/"),
          S("History Today：A History of Chop Suey", "https://www.historytoday.com/node/54294"),
          S("美国国会图书馆（AIT中译）：“杂碎”被发明，是事实还是谎言？", "https://web-archive-2017.ait.org.tw/zhtw/american_story/category/page/jb/progress/suey_3.htm")]},
 {"name": "台湾牛肉面", "cat": "主食", "era": "计划经济时期", "year": 1950, "when": "1949年后台湾眷村", "origin": "本土",
  "place": "台湾高雄冈山、台北", "lng": 120.3, "lat": 22.79,
  "text": "台湾早年以米为主食，农家敬牛，多不吃牛肉。1949年后大批军人和眷属迁台，住进眷村；据逯耀东研究，高雄冈山空军眷村的四川眷属用豆瓣酱红烧牛肉下面，蚕豆不够就用黄豆做豆瓣酱，“川味红烧牛肉面”由此而来，其实四川本地并没有这道面。1960年前后台北永康街、桃源街一带牛肉面摊兴起，后来又有清炖等流派。",
  "note": "也有人认为最早出现在台北中华路一带眷村。",
  "src": [S("TVBS食尚玩家：台湾牛肉面的身世之谜", "https://supertaste.tvbs.com.tw/food/304528"),
          S("今周刊：焦桐谈川味红烧牛肉面", "https://www.businesstoday.com.tw/article/category/154686/post/200908270012/"),
          S("澎湃新闻：评《“台湾菜”的文化史》", "https://m.thepaper.cn/newsDetail_forward_10693703")]},
 {"name": "左宗棠鸡", "cat": "名菜与小吃", "era": "计划经济时期", "year": 1952, "when": "1950年代初台湾，1973年传到纽约", "origin": "本土",
  "place": "台湾台北（后传至美国纽约）", "lng": 121.56, "lat": 25.04,
  "text": "湖南厨师彭长贵1949年到台湾，负责宴席。美军第七舰队司令雷德福访台时，他用去骨鸡腿肉炸过再以姜蒜、辣椒、酱油、醋炒成新菜，借湖南同乡左宗棠之名命名。1973年彭长贵在纽约开彭园，基辛格等人常去，美国厨师又把它改得更甜更脆，成了美式中餐的招牌菜；湖南本地反而没有这道菜。",
  "note": "彭长贵自述为1952年，但美国外交档案记雷德福访台在1953年6月；纽约彭园和顺利园（T. T. Wang，1972年）也有“谁先在美国推出”之争。",
  "src": [S("光明网：美媒揭秘“左宗棠鸡”", "https://m.gmw.cn/toutiao/2024-08/16/content_1303823286.htm"),
          S("关键评论网：彭园与左宗棠鸡", "https://www.thenewslens.com/article/111757"),
          S("Wikipedia：General Tso's chicken", "https://en.wikipedia.com/wiki/General_Tso%27s_Chicken")]},
 {"name": "葡式蛋挞", "cat": "名菜与小吃", "era": "改革开放以来", "year": 1989, "when": "1989年澳门路环，2004年随快餐进入内地", "origin": "外来", "from": "葡萄牙蛋挞经英国人改良",
  "place": "澳门路环", "lng": 113.56, "lat": 22.12, "route": "海路",
  "text": "1989年英国药剂师安德鲁（Andrew Stow）在澳门路环开饼店，参考葡萄牙的pastel de nata，用英式奶黄馅加酥皮做出表面焦糖的蛋挞。澳门人为与茶楼里的港式蛋挞区分，叫它“葡挞”。他的前妻玛嘉烈另开蛋挞店，把配方卖给肯德基，2004年葡挞随肯德基走进内地，成了全国人熟悉的甜点。",
  "note": "安德鲁开店之前，澳门凯悦酒店的葡籍厨师已做过正宗葡式蛋挞。",
  "src": [S("中时新闻网：澳门路环安德鲁饼店与葡挞", "https://www.chinatimes.com/cn/opinion/20260723001780-262110"),
          S("Macao News：澳门葡挞与葡国pastel de nata有何不同", "https://macaonews.org/partner-features/zh-bites-of-heritage-how-do-macaos-egg-tarts-differ-from-portuguese-pastel-de-nata/")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
