#!/usr/bin/env python3
"""第一百七十一次扩充：新疆烤包子（萨木萨）、biángbiáng面（油泼扯面）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "新疆烤包子（萨木萨）", "cat": "名菜与小吃", "era": "改革开放以来", "year": 2016, "when": "传统馕坑小吃；2016年入选“中国金牌旅游小吃”和新疆非遗名录", "origin": "本土",
  "place": "新疆（和田、喀什等南疆城镇巴扎）", "lng": 79.92, "lat": 37.11,
  "text": "烤包子维吾尔语叫“萨木萨”（samsa），是新疆各民族都爱吃的小吃。馅料很简单：肥瘦相间的羊肉丁、羊尾油丁和大量皮牙子（洋葱），加盐、孜然和胡椒；面皮用未发酵的死面擀薄，把馅包成方块。关键在“贴”：师傅手蘸盐水，“啪”的一声把生坯贴在烧得滚烫的馕坑内壁上，十几分钟后用长铁钩取出，外皮金黄酥脆，羊尾油融化浸润面皮，咬开时滚烫的汤汁直往外冒，当地人常配一碗砖茶解腻。各地形状不同：多数地方是方形，和田的烤包子则是圆形；还有个头更小、皮更薄、一口一个的“一把抓”。2016年，烤包子入选“中国金牌旅游小吃”和新疆非物质文化遗产名录。类似的烤馅饼在中亚各国也很常见，同样用馕坑（tandyr）烤制，也常在街头当热点心卖；印度的油炸“萨莫萨”（samosa）名字相近，二者之间的关系，食物史学者也只是推测（参见“馕”“新疆拌面（拉条子）”）。",
  "note": "“萨木萨”与中亚 samsa、印度 samosa 的源流和传播方向，未见可靠考证，正文只作并列介绍；年份按入选名录示意。",
  "src": [S("澎湃新闻（2026）：新疆巴扎生存指南——烤包子与2016年入选非遗", "https://www.thepaper.cn/newsDetail_forward_33137286"), S("新京报：和田古街玉龙喀什烤包子店（圆形烤包子）", "https://www.bjnews.com.cn/detail/1797398948129565.html"), S("网易：新疆烤包子的馅与馕坑", "https://www.163.com/dy/article/L299SQ370556OAHB.html"), S("Wikipedia: Samsa (food)", "https://www.wikipedia.com/wiki/Samsy"), S("Dawn：samsa 与 samosa", "https://www.dawn.com/news/1768676")]},
 {"name": "biángbiáng面（油泼扯面）", "cat": "主食", "era": "改革开放以来", "year": 2020, "when": "关中传统宽面；“biáng”字来历不明，2020年3月收入 Unicode 13.0", "origin": "本土",
  "place": "陕西西安（关中）", "lng": 108.94, "lat": 34.26,
  "text": "biángbiáng面又叫油泼扯面、裤带面，是陕西关中的手工宽面：面条又长又宽又厚，像一条裤带，被列为“陕西八大怪”之一。做法是把醒好的面块扯开、摔打成宽条下锅，捞进事先放了调料和豆芽青菜的碗里，铺上辣椒面，再泼上一勺滚油。这道面很长时间里只是西安一带不起眼的本地吃食，是没工夫擀细面的劳动者的饭，“穷人的饭”。如今它出名，很大程度上靠那个写法极其复杂的“biáng”字：繁体标准写法多达58画，过去电脑无法输入，只能用图片、拼音或“彪彪面”“冰冰面”代替。关于这个字有多种说法：说是秦朝李斯所造，但《康熙字典》里并没有这个字，香港无线电视（TVB）2007年为拍剧求证时也没有证实，认为更可能是面馆造的字；流传最广的是穷秀才吃面付不起钱、当场造字抵账的传说；还有人说“biáng”是师傅把面摔在案板上的声音。为了记住这个字，陕西人还编了“一点戳上天，黄河两头弯……”的歌谣。2020年3月，“biáng”的繁、简两种字形作为 U+30EDE、U+30EDD 收入 Unicode 13.0 的中日韩统一表意文字扩展G区，终于能在电脑上打出来了（参见“刀削面”“岐山臊子面”“辣椒（番椒）”）。",
  "note": "“biáng”字的创造者与年代无可靠记载，李斯造字和秀才造字都属传说。",
  "src": [S("Wikipedia: Biangbiang noodles（Unicode 13.0、58画、来历诸说）", "https://en.wikipedia.org/wiki/Biangbiang_noodles"), S("搜狐：biangbiang面的来历及传说", "https://www.sohu.com/a/37564297_215833"), S("中餐通讯：最有文化的中餐拉面——Biang Biang面（歌谣）", "https://www.c-r-n.com/News/2/46479.html"), S("NTU blog：Hot Oil Noodle（poor man's meal 与李斯传说）", "https://blogs.ntu.edu.sg/hh2031-1920s1/?p=924")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
