#!/usr/bin/env python3
"""第一百七十六次扩充：哈尼族长街宴、土家族社饭与合渣。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "哈尼族长街宴与红河梯田", "cat": "器具与习惯", "era": "改革开放以来", "year": 2026, "when": "哈尼“十月年”的传统宴席；2026年绿春长街古宴计划摆宴3600桌", "origin": "本土",
  "place": "云南红河（元阳、红河、绿春）", "lng": 102.83, "lat": 23.16,
  "text": "约1300年前，哈尼族先民辗转迁徙到哀牢山，依山开出层层梯田，形成“森林在上、村寨居中、梯田在下，水流穿梭其中”的农业生态系统；红河哈尼稻作梯田如今是全国首个同时列入全球重要农业文化遗产和世界文化遗产的“双遗产”地，当地还推广在梯田里养鱼养鸭的“稻鱼鸭”综合种养。长街宴是梯田上的丰收宴：哈尼族以农历十月为岁首，过“十月年”时，各家把一年收获做成的菜肴端到村寨街巷，一桌接一桌连成长席，全村人和来客一起享用，同时祭祀寨神、祈福纳祥。云南大学教授马翀炜指出，元阳哈尼梯田本是哈尼、彝、壮、傣、汉等多个民族共同创造的，长街宴也是丰收后同寨各族群众共享劳动成果的仪式。如今长街宴已成为节庆盛事：2026年绿春县的“长街古宴”计划在县城主街摆宴3600桌、约3800米，“一户一桌，千户连席”，每桌16至20种菜，有哈尼蘸水鸡、糯米血肠、烟熏干巴、山茅野菜等，被称为“天下最长宴席”（参见“稻”“傣族香竹饭”“彝族坨坨肉”）。",
  "note": "长街宴起源的具体年代未见可靠记载，“千年传承”为地方说法；年份按当代活动示意。",
  "src": [S("新浪财经（2026）：绿春“十月年”与马翀炜谈长街宴", "https://finance.sina.cn/2026-11-26/detail-inkaapnx1330706.d.html"), S("网易（云南红河发布）：2026年绿春长街古宴3600桌", "https://c.m.163.com/news/a/LBF0VT3J0550OTXF.html"), S("环球网：哈尼梯田1300多年与“稻鱼鸭”", "https://china.huanqiu.com/article/4JgaYeYMmRD"), S("环球网：红河哈尼梯田的保护传承与发展", "https://xy.huanqiu.com/article/4NKOszfFghQ"), S("Yunnan Exploration：Long Street Banquet and Shiyuenian Festival", "https://www.yunnanexploration.com/?p=30489")]},
 {"name": "土家族社饭、合渣与油茶汤", "cat": "名菜与小吃", "era": "清", "year": 1900, "when": "土家族传统节令食品，年代示意；“过社”吃社饭，“辣椒当盐，合渣过年”", "origin": "本土",
  "place": "湖北恩施（武陵山区）", "lng": 109.49, "lat": 30.27,
  "text": "武陵山区的土家人有几样代表性的家常吃食。社饭是“过社”（祭土地神的社日）时的节令饭：把田边、溪边、山坡上的鲜嫩社蒿（香蒿、青蒿）采回来洗净剁碎，揉尽苦水焙干，与野葱、地米菜、腊豆干、腊肉丁等拌进糯米里蒸或焖熟，芳香松软；土家人做社饭不只自家吃，还送亲友，民谚说“送完了自家的，吃不完别家的”。古人写社日的诗，如唐诗“桑柘影斜春社散，家家扶得醉人归”，清代竹枝词“万家年后炊烟起，白米青蒿社饭香”，常被拿来形容这种热闹。合渣又叫“懒豆腐”：黄豆泡胀后连豆带水在石磨上磨成浆，煮开后放入切碎的萝卜菜叶，成一锅乳白带绿的粗豆浆菜；兵荒马乱、粮食奇缺的年月，它救过不少人，于是有“辣椒当盐，合渣过年”的说法，如今已是餐馆的特色菜。油茶汤是待客的热饮：先用油把茶叶炸到蜡黄，加水和姜、葱、蒜、胡椒，水一开就舀进碗里，再撒上炒米花、玉米花、豆腐果、核桃仁、花生米、黄豆等“泡货”。恩施土家人还特别爱酸辣，用鲜红辣椒和玉米面腌成鲊广椒，有“三日不吃酸和辣，心里就像猫儿抓”的民谚；讲究邻里互助的“刨汤”宴，近年也成了恩施乡村旅游的招牌（参见“瑶族油茶”“豆腐”“湘西腊肉”）。",
  "note": "社日本是汉族与南方多民族共有的节日，所引唐诗、清竹枝词并非专写土家族；年份仅为示意。",
  "src": [S("凤凰网：天赐佳肴——恩施州十大名吃（社饭、油茶汤、鲊广椒）", "https://i.ifeng.com/c/81tSqt86shn"), S("携程游记：恩施社饭与建始大饼", "https://gs.ctrip.com/html5/you/travels/487/4043353.html"), S("中国数字时代（转载）：吃在恩施——合渣", "https://chinadigitaltimes.net/chinese/112870.html"), S("湖北日报（2026）：恩施刨汤与特色乡村", "https://epaper.hubeidaily.net/pc/attachment/202601/21/fd619a0d-6c9f-4ebd-a179-dd971f598af0.pdf")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
