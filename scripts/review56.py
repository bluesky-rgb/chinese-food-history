#!/usr/bin/env python3
"""第五十六次复核（畜牧·秦汉律令）：马、牛、鱼补秦汉简牍里的饲料定量、马祭与禁渔期。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
A = {a["animal"]: a for a in H}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
ZJS = S("新浪博客：张家山汉简《二年律令》释文（六）（马牛饲料条）", "https://blog.sina.com.cn/s/blog_1882dcae00102zeml.html")
MAMEI = S("清华大学出土文献研究与保护中心《出土文献》第四辑：河西汉简“清酒”与睡虎地秦简《日书》“马禖”祝辞", "https://www.ctwx.tsinghua.edu.cn/__local/9/73/53/18E862781539AD75405F3DB15E4_9F8B6C37_C9E4A.pdf?e=.pdf")
TIANLV = S("清华大学出土文献研究与保护中心：李家浩《谈睡虎地秦简“夜草为灰”的“夜”》（《田律》4—7简）", "https://www.ctwx.tsinghua.edu.cn/__local/F/DB/DF/7DAC9F5F3E041D38F3C5FC500C1_CBC2F913_97DD4.pdf?e=.pdf")
add = {
 "马": [
  {"year": -217, "when": "睡虎地秦简《日书》甲种（墓葬年代前217年）", "title": "秦简里的马祭“马禖”", "place": "湖北云梦睡虎地", "lng": 113.76, "lat": 31.02,
   "text": "睡虎地秦简《日书》甲种有一篇“马禖”祝辞，是给马祈福的仪式：在马厩祭祀“先牧”和马神，供上“肥豚清酒美白粱”，祝马“鼻能嗅香，耳聪目明”，“腹为百草囊，四足善行”。从祝辞能看出秦人对一匹好马的期望：能吃草料、脚力好、少生病。", "src": [MAMEI]},
  {"year": -186, "when": "张家山汉简《二年律令》（一般认为是吕后二年，前186年）", "title": "汉律定马料", "place": "湖北江陵张家山（竹简出土地）", "lng": 112.18, "lat": 30.35,
   "text": "《二年律令》规定官马的饲料定量：“马日匹二斗粟，一斗菽”，即每匹马每天粟二斗、豆一斗；驿站的传马、使马和都城马厩的马“日匹菽一斗半斗”。马吃粮食加豆类的精料，说明官府养马不只靠放牧和草料。", "src": [ZJS]},
 ],
 "牛": [
  {"year": -186, "when": "张家山汉简《二年律令》（一般认为是吕后二年，前186年）", "title": "汉律定牛草料", "place": "湖北江陵张家山（竹简出土地）", "lng": 112.18, "lat": 30.35,
   "text": "《二年律令》规定官府拉车的牛冬季喂草的定量：“仆牛日刍三钧六斤，犊半之”，小牛减半；从十一月开始发放，到第二年三月停止，正是没有青草可放牧的季节。因公务不能放牧的，县里也按冬季标准的一半供给。", "src": [ZJS]},
 ],
 "鱼与水产": [
  {"year": -217, "when": "睡虎地秦简《秦律十八种·田律》（墓葬年代前217年）", "title": "秦律的禁渔期", "place": "湖北云梦睡虎地", "lng": 113.76, "lat": 31.02,
   "text": "睡虎地秦简《田律》规定，从春季二月起，不准砍伐山林、堵塞水道；不到夏季，不准烧草作肥、采摘刚发芽的植物、捕捉幼兽、掏取鸟卵，也不准“毒鱼鳖”或设置陷阱、网罟，“到七月而纵之”才解禁。这是在草木生长、鱼兽繁殖的季节保护资源的法律。", "src": [TIANLV]},
 ],
}
for k, ms in add.items():
    have = {m["title"] for m in A[k]["milestones"]}
    for m in ms:
        if m["title"] not in have:
            A[k]["milestones"].append(m)
    A[k]["milestones"].sort(key=lambda m: m["year"])
P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
