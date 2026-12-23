#!/usr/bin/env python3
"""第一百一十二次扩充：高濂《遵生八笺·饮馔服食笺》、《扬州画舫录》里的家庖名菜。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "高濂《遵生八笺·饮馔服食笺》", "cat": "器具与习惯", "era": "元明", "year": 1591, "when": "万历十九年（1591）刊行", "origin": "本土",
  "place": "浙江钱塘（今杭州）", "lng": 120.16, "lat": 30.26,
  "text": "晚明出版发达，文人文集、笔记和日用类书大量转录养生方法，养生书的数量、形式和内容都超过前代。浙江钱塘人高濂（约1527—1603）自幼体弱、又患眼疾，因而热衷养生；他中年仕途不顺，晚年隐居西湖，家境富裕、藏书丰富，于万历十九年（1591年）完成《雅尚斋遵生八笺》。全书十九卷，分清修妙论、四时调摄、起居安乐、延年却病、燕闲清赏、饮馔服食等八笺，汇集导引、吐纳、食疗、药饵等养生法，也融入晚明流行的茶道、香道和品鉴趣味，被视为明代集养生学之大成的著作。其中《饮馔服食笺》专讲饮食：“茶泉类”论茶品与泉水，前半多取材明代《制茶新谱》，“论泉水”与田艺蘅《煮泉小品》几乎一致；书中评说杭州真龙井（龙泓）胜过天池茶，龙井山的茶园不过十几亩，附近多是冒充的龙井。好友屠隆为此书作序，屠隆的《考槃余事》也被认为是从《遵生八笺》节录整理而成。",
  "note": "成书年份有万历十八年（1590）、十九年（1591）两说；高濂生卒年无确切史籍记载，约1527—1603为学者推论。",
  "src": [S("台北故宫博物院（陈秀芬）：高濂《遵生八笺》与晚明文人养生", "https://www.npm.edu.tw/NewChineseArtDownload.ashx?bid=5250"), S("育达科大学报（2016）：高濂《遵生八笺》的茶道观（十九卷八笺）", "https://libap.nhu.edu.tw:8081/Ejournal/AG01004208.pdf"), S("Korea Science：《遵生八笺·饮馔服食笺》茶泉类的引用书籍", "https://koreascience.kr/article/JAKO201405458145210.pdf"), S("流通经济大学（日译）：《遵生八笺·饮馔服食笺·茶泉类》译注（龙井与天池）", "https://rku.repo.nii.ac.jp/record/6652/files/KJ00010099881.pdf")]},
 {"name": "《扬州画舫录》里的家庖名菜", "cat": "名菜与小吃", "era": "清", "year": 1795, "when": "乾隆六十年（1795）李斗《扬州画舫录》成书", "origin": "本土",
  "place": "江苏扬州", "lng": 119.42, "lat": 32.39,
  "text": "清代扬州是盐商聚集之地，宴饮之风极盛（参见“满汉席”）。李斗《扬州画舫录》卷十一说“烹饪之技，家庖最胜”，并一口气列出当时扬州各家的拿手菜：吴一山的炒豆腐、田雁门的走炸鸡、江郑堂的十样猪头、汪南溪的拌鲟鳇、施胖子的梨丝炒肉、张四回子的全羊、汪银山的没骨鱼，还有文思和尚的豆腐、小山和尚的马鞍乔，“风味皆臻绝胜”。可见当时的好菜不只出自酒楼，更出自私家厨房和寺院。扬州寺院的素斋也别具一格：袁枚《随园食单》多次提到扬州定慧庵，说那里的僧人能把木耳煨到二分厚、香蕈煨到三分厚，先用蘑菇熬汁做卤；定慧庵做的冬瓜“红如血珀，不用荤汤”，还用冬瓜做出拌“燕窝”、鱼、肉、鳗、鳝、火腿等假荤菜。",
  "note": "今天的淮扬名菜“文思豆腐”一般认为源自文思和尚，属通行说法；今天的切丝做法是否即当年原样，难以确证。",
  "src": [S("日本大学：《扬州画舫录》卷十一“烹饪之技，家庖最胜”原文引录", "https://www.ir.nihon-u.ac.jp/pdf/research/publication/03_38_07.pdf"), S("扬州大学《美食研究》：《随园食单》中的扬州定慧庵素菜", "https://lyxy.yzu.edu.cn/__local/5/88/5C/3629DF3308BDEB2D5759BC53B1A_1E110D74_16F53B.pdf?e=.pdf")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
