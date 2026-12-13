#!/usr/bin/env python3
"""第二十六次扩充：烧卖、粉蒸肉、锅盔（每条附出处）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "烧卖（稍麦）", "cat": "名菜与小吃", "era": "元明", "year": 1350, "when": "元代高丽汉语课本《朴通事》首见“稍麦”，明清传遍南北", "origin": "本土（元大都一带）",
  "place": "元大都（今北京）、呼和浩特", "lng": 116.40, "lat": 39.90,
  "text": "目前所知关于烧卖最早的记载，出自元代高丽人编的汉语课本《朴通事》。这本书用汉语介绍元大都的市井生活，其中提到街头有卖“素酸馅稍麦”的，注释说它是用面擀成薄皮、包上肉馅蒸熟，就着汤吃，顶上捏成花蕊的样子，方言叫“稍麦”。拿它和今天的烧卖比，可以看出是同一种东西：用不发酵的面做皮，顶部不封口。到了明清，“稍麦”的叫法还在，“烧卖”“烧麦”也出现了，《金瓶梅词话》写到“桃花烧卖”，《儒林外史》的席面上有一盘猪肉馅烧卖。清代菜谱《调鼎集》收了荤馅、豆沙、油糖等多种烧卖。1937年完成的《绥远通志稿》说，归化（今呼和浩特）的烧卖向来远近闻名，因为是茶馆附带卖的，所以叫“捎卖”。如今北方多做羊肉大葱馅，南京、芜湖一带有鸭油烧卖，扬州有糯米烧卖、翡翠烧卖，广州早茶里的烧卖与虾饺、叉烧包、蛋挞并称“四大天王”。",
  "note": "“茶馆捎着卖所以叫捎卖”是《绥远通志稿》的说法，“起源于蒙古草原、元代由蒙古人带入中原”只是推测；《朴通事》的成书年代一般认为在元末（约14世纪）。",
  "src": [S("澎湃新闻（呼和浩特政务号）：烧麦的起源与传说（《朴通事》“素酸馅稍麦”、明清文献）", "https://www.thepaper.cn/newsDetail_forward_10385922"),
          S("虎嗅：烧麦的历史与南北变体（《金瓶梅词话》《调鼎集》）", "https://m.huxiu.com/article/3667147.html"),
          S("腾讯新闻：《绥远通志稿》中的归化烧卖", "https://news.qq.com/rain/a/20241110A04NET00"),
          S("扬州团体标准T/YZPX 004—2018：淮扬面点 烧卖制作技艺", "https://www.ttbz.org.cn/Home/PdfFileStreamGet/c3QsMjUyMDA(eq)"),
          S("Wikipedia：Siumai（广式早茶“四大天王”）", "https://en.wikipedia.org/wiki/Siumai")]},
 {"name": "粉蒸肉", "cat": "名菜与小吃", "era": "清", "year": 1792, "when": "袁枚《随园食单》记为江西菜，今南方多省都有", "origin": "本土",
  "place": "江西南昌", "lng": 115.86, "lat": 28.68,
  "text": "粉蒸肉是把带皮五花肉切片，拌上酱料腌过，再裹上炒香磨碎的米粉（常用糯米和大米混合）上笼蒸透的菜。清代袁枚的《随园食单》收录了这道菜，明确说它是江西人的菜，做法是用肥瘦各半的肉，把米粉炒成黄色，拌上面酱一起蒸，底下垫白菜；还特别指出蒸的时候不加水，所以味道全在肉里。这是关于江西粉蒸肉较早也较可靠的文字记载。米粉在蒸的过程中吸收肉里渗出的油脂，所以粉蒸肉吃起来肥而不腻。今天粉蒸肉流行于江西、湖北、湖南、四川、浙江、福建等南方多地，常在底下垫土豆、红薯、南瓜或荷叶，口味有咸鲜的，也有麻辣的。江西有立夏吃粉蒸肉的习俗，民间说吃了不长痱子。",
  "note": "有说法称粉蒸肉起源于宋代，缺乏可靠文献；“立夏吃了不长痱子”是民间说法。",
  "src": [S("Chinatripedia：江西粉蒸肉（引《随园食单》）", "https://chinatripedia.com/?p=41764"),
          S("Travel China Guide：粉蒸肉流行地区与江西立夏习俗", "https://www.travelchinaguide.com/tour/food/chinese-cooking/steamed-pork.htm"),
          S("谢碧秀等：加工过程中粉蒸肉脂肪酸变化的研究，《食品科学》2009年第11期", "https://www.sciengine.com/doi/pdfView/0F6B5C84B21D40E98042CB26FF23BC6F")]},
 {"name": "锅盔", "cat": "主食", "era": "清", "year": 1850, "when": "起源众说纷纭，今陕西、四川、湖北各有名品", "origin": "本土",
  "place": "陕西关中、四川彭州、湖北荆州", "lng": 108.71, "lat": 34.33,
  "text": "锅盔（也写作锅魁）是一类在锅里或炉里烙烤的厚面饼，不同地方的锅盔差别很大。陕西关中的锅盔又大又圆又厚，面硬耐放，被列为“关中八大怪”中的“烙馍像锅盖”，常加茴香、芝麻，耐嚼耐放。四川彭州的军屯锅盔又叫酥油千层饼，是把面皮抹油卷上肉馅，拉薄甩开后先油煎、再进炉烘烤，层多酥脆、椒麻味重，已列入四川省非物质文化遗产；据不完全统计，2023年彭州军屯锅盔的产值已超过3亿元，有4000多人在全国各地以做军屯锅盔为业。湖北荆州的锅盔也很有名，有红豆沙等甜馅。这些锅盔名字相同，做法却各成一派，也反映出面食在各地的不同发展。",
  "note": "“锅盔本是秦军干粮”“用头盔烙饼”“军屯锅盔源于三国诸葛亮屯兵”等说法都属于传说，缺少文献依据。",
  "src": [S("川观新闻：军屯锅盔（省级非遗、2023年产值超3亿元、团体标准）", "https://cbgc.scol.com.cn/news/5327000"),
          S("Wikipedia：Guokui（锅盔的地方类型）", "https://en.wikipedia.org/wiki/Guokui")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
