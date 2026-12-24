#!/usr/bin/env python3
"""第一百二十六次扩充：《岭表录异》里的岭南食物、唐代茶叶入吐蕃。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "《岭表录异》里的岭南食物", "cat": "肉食与水产", "era": "隋唐", "year": 895, "when": "唐昭宗时期（成书约889—904年）", "origin": "本土",
  "place": "广州", "lng": 113.26, "lat": 23.13,
  "text": "《岭表录异》是唐昭宗时广州司马刘恂记录岭南风物的书，原书已散佚，明代修《永乐大典》时辑录了一部分，才得以流传。刘恂是北方人，到了珠江三角洲，最先感受到的是五花八门的海鲜水产。书中记载了鲎：腹中的卵像绿豆，南方人把它的肉和脚捣碎和成酱来吃；还写到鳙鱼、鳟鱼、比目鱼，以及潮水满时张开壳的生蚝，可以腌制，也可以炙烤。蜈蚣、水母、蜜蜂、两头蛇之类，也被当时的北方人视为岭南的怪异食物。书中还有一条常被人引用：容州一带的人爱吃肥美的水牛肉，或烤或炙，吃完后要喝一种用盐、酪、姜、桂等调和的“齑”，而这种齑指的竟是牛肠胃中已消化的草料。在此之前，韩愈819年被贬潮州时作诗，也描写了初到岭南见到的各种海味，以及用咸、酸调味，佐以花椒、橙子的南方吃法（参见“蚝与蚝油”）。这些北方文人的记录，既是唐代岭南饮食的珍贵史料，也带着中原人看“异域”的猎奇眼光。",
  "note": "《岭表录异》今本为辑佚本，条目文字与原书可能有出入；“齑”为牛胃中草料一条，系据今人转述，宜核对原文。",
  "src": [S("中国作家网（北京晚报，2024）：《岭表录异》——唐代岭南的怪异食材", "https://www.chinawriter.com.cn/n1/2024/0305/c442005-40189216.html"), S("澎湃新闻（张金贞）：饮食唐朝——容南人食水牛与“齑”", "https://www.thepaper.cn/newsDetail_forward_3334486"), S("Wikipedia: List of sources of Chinese culinary history（《岭表录异》成书年代）", "https://en.wikipedia.org/wiki/List_of_sources_of_Chinese_culinary_history"), S("莱顿大学学位论文：Sea Changes（韩愈819年潮州南食诗）", "https://scholarlypublications.universiteitleiden.nl/access/item%3A3239187/view")]},
 {"name": "唐代茶叶入吐蕃", "cat": "饮品", "era": "隋唐", "year": 780, "when": "唐代（7—9世纪），分阶段输入", "origin": "本土",
  "place": "逻些（今西藏拉萨）", "lng": 91.13, "lat": 29.65,
  "text": "汉藏之间的饮食交流由来已久：早在新石器时代，中原的粟作农业就曾出现在雅鲁藏布江中下游；唐代以后，文成公主入藏、僧侣朝贡和茶马贸易等人员往来，让内地食物不断进入藏地。研究者认为，唐代茶叶输入吐蕃大致分三个阶段：起初数量有限；后来输入量已相当大；到晚期，可以相互印证的文献明显增多，吐蕃社会用茶已较普遍，用量也大。除了民间往来，吐蕃还以官方形式从南诏获取茶叶，形成以“铁桥”为主的茶叶通道，后来逐渐从官方主导转为民间主导。吐蕃人还嗜酒好盐，聚会、盟誓、迎送、庆贺乃至起兵聚众，都离不开酒。青稞是吐蕃以来藏族最主要的粮食作物，炒熟磨粉做成的糌粑便于游牧携带；后来与酥油、茶一起，构成了藏族饮食的核心（参见“糌粑”“酥油茶”“茶马互市”）。",
  "note": "民间流传文成公主带茶入藏的说法，本条所据资料未予证实；茶叶输入吐蕃的分期为研究者的归纳。",
  "src": [S("中国知网（茶叶输入吐蕃的阶段性研究，摘要）", "https://nose.cbpt.cnki.net/portal/journal/portal/client/paper/90efb23a0b13898daf4fc820f9d72b89"), S("中原文化研究（2023）：吐蕃人的饮茶、嗜酒好盐与宋代茶马贸易", "https://zywhyj.cn/Uploads/PdfFile/2023-11-27/656411eed0c87.pdf"), S("爱思想（励轩、臧正）：川菜入藏——汉藏饮食文化的交流与互动", "https://www.aisixiang.com/data/150591.html"), S("扬州大学：青稞、糌粑与藏族饮食文化", "https://lyxy.yzu.edu.cn/__local/A/66/FA/EEDFA0EC2EACC1BAAE2E09828F1_2C7D32A3_26CC7.pdf?e=.pdf")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
