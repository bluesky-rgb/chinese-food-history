#!/usr/bin/env python3
"""第七十四次扩充（素食传统）：梁武帝断酒肉、素分茶与仿荤素菜。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "梁武帝断酒肉", "cat": "器具与习惯", "era": "魏晋南北朝", "year": 517, "when": "梁天监十六年（517年）发表《断酒肉文》；天监十八年（519年）起推广《梵网经》菩萨戒", "origin": "本土",
  "place": "建康（今南京）", "lng": 118.78, "lat": 32.06,
  "text": "佛教刚传入时，僧人并不一定吃素：印度僧团靠乞食为生，不能挑拣食物，律典里也记载施主供养的食物中有猪肉和鱼，早期佛教只要求吃“三净肉”。中国本土的素食，原本是居丧之礼和祭祀前斋戒的做法。南朝梁武帝萧衍笃信佛教，天监十六年（517年）发表《断酒肉文》，依据《大般涅槃经》等主张断肉的大乘经典，要求僧尼今后一律不准饮酒食肉，并表示自己也按佛家戒律不饮酒、不食肉。起初并不顺利：两次断酒肉会议上，有僧人质疑律典里并没有禁止吃肉的条文，拒不接受。大约一年后，梁武帝转而大力推广含有断酒肉规定的《梵网经》菩萨戒，获得成功，僧人吃素从此成为汉传佛教的特色并延续至今。寺院素斋由此发展起来，今天南京鸡鸣寺的素斋馆也把自己的技艺追溯到梁武帝在同泰寺推行的素食制度。",
  "note": "《梵网经》多被认为是在中国撰述的经典，具体成书年代有争议；有研究者推测它与梁武帝推行断肉有关，属一家之言。",
  "src": [S("徐立强：梁武帝制断酒肉之主张与中国佛教素食文化之关系（华梵大学硕士论文摘要，台大佛学数位图书馆）", "https://buddhism.lib.ntu.edu.tw/search/search_detail.jsp?seq=345102"), S("黄复彩、吕晨：菩萨皇帝梁武帝的传奇人生（《佛教文化》2012，天监十六年《断酒肉文》）", "https://buddhism.lib.ntu.edu.tw/en/search/search_detail.jsp?seq=550797"), S("台大佛学数位图书馆：印度僧团乞食与律典中的肉食记载", "https://buddhism.lib.ntu.edu.tw/FT/JA/622114.pdf"), S("环球网：中国素食文化（僧侣吃素始于南北朝梁武帝）", "https://humor.huanqiu.com/article/4EXBHoiv0Gk"), S("新浪：南京鸡鸣寺百味斋（技艺追溯至梁武帝同泰寺素食制度）", "https://sina.cn/detail/nikmcpt0121162")]},
 {"name": "素分茶与仿荤素菜", "cat": "名菜与小吃", "era": "宋", "year": 1120, "when": "北宋末汴京已有“素分茶”；南宋临安素食店菜品多达百种", "origin": "本土",
  "place": "汴京（今开封）、临安（今杭州）", "lng": 114.35, "lat": 34.79,
  "text": "北魏《齐民要术》已专设“素食”篇，记有十多种素菜做法。到宋代，吃素的人不少，素菜业初具规模。孟元老《东京梦华录》记载，北宋汴京的食店中有专门的“素分茶”，“如寺院斋食也”；南宋临安的素食店更多，《梦粱录》记载品种多达百种，其中有不少仿荤菜，如假炙鹅、假煎白肠、假煎乌鱼、假驴事件等，其中“假驴事件”后来随僧人和茶道传到了日本。光顾素食店的不全是佛教徒，也有想尝鲜的食客。宋代士大夫也讲究吃素，林洪《山家清供》、陈达叟《本心斋蔬食谱》都记录了不少清淡的蔬食，苏轼用蔬菜和米自制的“东坡羹”流传后世。明清时宫廷御膳房还设有素局，形成宫廷素菜、寺院素菜、市肆素菜三派。今天寺院素斋里的素鸡、素鸭、素火腿，仍延续着“素菜荤做、素质荤形”的手法。",
  "src": [S("香港大学 MMEA：Faux Meat: Before the Rise of Plant-based Meat（汴京素食分茶、南宋仿荤菜、假驴事件传入日本）", "https://mmea.hku.hk/?p=1836"), S("香港01：《东京梦华录》食店——“素分茶”以寺院斋食作比", "https://global.hk01.com/热爆话题/60399267/宋朝人外出用餐多讲究-汴京食客各点各的-店员送错菜可被扣工钱"), S("环球网：中国素食文化（《齐民要术》素食篇、《梦粱录》素菜百种、明清御膳房素局与三大派系）", "https://humor.huanqiu.com/article/4EXBHoiv0Gk"), S("食力 foodNEXT（李开周）：宋朝的素食分茶与仿荤素菜", "https://www.foodnext.net/science/machining/paper/4098791520"), S("网易：宋代士大夫重视素食与苏轼“东坡羹”", "https://m.163.com/dy/article/JCU74K5705505AV6.html"), S("华西都市报：宝光寺“素菜荤做、素质荤形”的仿荤素筵", "https://e.thecover.cn/shtml/hxdsb/20240903/217940.shtml")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
