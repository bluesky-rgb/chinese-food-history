#!/usr/bin/env python3
"""第五十二次扩充：灶（从火塘到汉代陶灶、铜灶）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "灶（从火塘到汉代陶灶）", "cat": "器具与习惯", "era": "秦汉", "year": 50, "when": "新石器时代室内火塘；汉代陶灶、铜灶明器大量随葬", "origin": "本土",
  "place": "内蒙古呼和浩特格尔图村（龙首青铜灶出土地）", "lng": 111.65, "lat": 40.80,
  "text": "新石器时代，人们由狩猎采集转向农耕定居，原本露天烧烤、取暖的火堆被搬进屋里：仰韶文化的居民常在房屋中心挖一个小坑，四周垒上砖石，在中间生火取暖、做饭，这就是火塘。火塘多呈圆形、方形或瓢形，一般正对门道，既便于进气助燃，又能挡住寒风。到了汉代，厚葬成风，墓里大量随葬陶灶、铜灶等炊具模型（明器），让我们得以看到两千年前厨房的样子：从陕西、河南到湖南长沙、广东广州，各地汉墓都出土了陶灶。汉代的灶由过去的单眼灶发展出双眼、三眼灶，灶面上模印着勺、叉、碗、瓢等炊具，以及鱼和蔬菜等食材，有的灶门前还塑着跪坐烧火的仆人。内蒙古博物院收藏的汉代龙首青铜灶出土于呼和浩特格尔图村，整体像一条船，灶门开在船尾，龙首作烟囱，有三个火眼，配三釜一甑，可以同时蒸、煮多种食物，灶身长、灶门窄、烟囱高，都是为了让火烧得更旺、更充分地利用热量；河南中牟出土的龟形铜灶也有烟囱、火门、火眼和釜、甑。密歇根大学艺术博物馆的说明指出，类似的炊具在一些农村地区至今仍在使用。灶在中国人生活中的地位还体现在信仰上：《礼记》把祭灶列为“七祀”之一，后来又有腊月祭灶王的习俗。",
  "note": "汉代明器是按真实灶具缩小制作的模型，铜灶等多为贵族墓随葬品，未必反映普通人家的灶。",
  "src": [S("海峡都市报：取暖与火塘（仰韶文化房屋中心的火塘）", "https://hxdsb.fjdaily.com/pc/att/202311/17/e84ebf49-da33-4e83-a11e-009a9f903f69.pdf"),
          S("中国故事：龙首青铜灶——2000年前的厨房黑科技（内蒙古博物院）", "https://www.ourchinastory.com/cn/16754"),
          S("郑州晚报：龟形铜灶的故事（汉代厚葬，随葬陶灶铜灶甚多）", "https://zzwb.zynews.cn/page/2/2020-06/12/Z08/20200612Z08_pdf.pdf"),
          S("Google艺术与文化（宝鸡青铜器博物院）：汉代灰陶灶（单灶发展为双灶、三灶）", "https://artsandculture.google.com/asset/han-dynasty-grey-pottery-stove-baoji-bronze-museum/SwEsaQkf-9lRaQ"),
          S("密歇根大学艺术博物馆：Cooking Stove（汉代陶灶明器）", "https://umma.umich.edu/objects/cooking-stove-1974-1-174"),
          S("京都大学：漢代明器泥象と生活様式（长沙、广州、贵县汉墓的陶灶等明器）", "https://repository.kulib.kyoto-u.ac.jp/dspace/bitstream/2433/249400/1/shirin_042_2_191.pdf"),
          S("凤凰网：灶神信仰（《礼记》以祭灶为七祀之一）", "https://news.ifeng.com/c/7fpIV6EIboV")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
