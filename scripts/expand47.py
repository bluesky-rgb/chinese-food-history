#!/usr/bin/env python3
"""第四十七次扩充：乌龙茶（青茶，福建）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "乌龙茶（青茶）", "cat": "饮品", "era": "清", "year": 1725, "when": "康熙年间王草堂《茶说》已记武夷茶“半青半红”；《安溪县志》称乌龙茶创制于1725—1735年", "origin": "本土",
  "place": "福建武夷山与安溪", "lng": 118.03, "lat": 27.72,
  "text": "乌龙茶又叫青茶，是半发酵茶：介于不发酵的绿茶和全发酵的红茶之间。它的关键工序是“做青”——用筛子摇晃茶青、让叶片互相碰撞（摇青），再摊晾静置，如此反复，叶缘破损处发生氧化而泛红，叶心仍保持青绿，形成“绿叶红镶边”和浓郁的花果香；然后高温杀青、揉捻、烘焙。武夷茶在元代大德六年（1302年）设御茶园成为贡茶，明洪武二十四年（1391年）朱元璋下诏罢造饼茶、改贡叶茶后一度衰落。清初康熙年间，王草堂《茶说》记载武夷茶“炒焙兼施”，冲泡后“半青半红”，说明当时半发酵的做法已经成熟。另一说认为乌龙茶源于闽南安溪，《福建安溪县志》称乌龙茶由安溪茶农创制于1725—1735年。此后乌龙茶形成闽北（武夷岩茶）、闽南（铁观音）、广东（凤凰单丛）、台湾四大流派，潮汕工夫茶喝的主要就是乌龙茶。武夷岩茶讲究“岩韵”，传统工艺有复式萎凋、看青做青、双炒双揉、低温久烘等十道工序；武夷岩茶（大红袍）制作技艺2006年、铁观音制作技艺2008年先后列入国家级非遗，后来又随“中国传统制茶技艺及其相关习俗”列入联合国教科文组织人类非遗代表作名录。",
  "note": "乌龙茶起源于武夷山还是安溪，至今有争论；“乌龙”得名有茶农苏龙（乌龙）发现做青的传说，也有得名于“乌龙”茶树品种之说，均未采用为正文。",
  "src": [S("界面新闻：乌龙茶的制作工艺解读（《福建安溪县志》1725—1735年创制、四大派别）", "https://www.jiemian.com/article/1304067.html"),
          S("中国非物质文化遗产网：“中国传统制茶技艺及其相关习俗”福建篇（大红袍2006、铁观音2008）", "https://www.ihchina.cn/art/detail/id/28511.html"),
          S("人民日报：奇山秀水一杯茶（岩韵、十道工序、人类非遗）", "https://paper.people.com.cn/rmrbwap/html/2024-03/20/nw.D110000renmrb_20240320_1-20.htm"),
          S("齐鲁晚报：殷应寅与武夷茶（1302年御茶园、1391年罢造饼茶）", "https://epaper.qlwb.com.cn/qlwb/PDF/20251217/A10.pdf"),
          S("豆瓣（读者笔记）：摇青与王草堂《茶说》“半青半红”", "https://www.douban.com/note/842389689"),
          S("广岛大学学术库（刘嫦云）：潮州工夫茶研究（以乌龙茶为主要用茶）", "https://ir.lib.hiroshima-u.ac.jp/53587/files/45476")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
