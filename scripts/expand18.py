#!/usr/bin/env python3
"""第十八次扩充：节令食俗（续）（每条附出处）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "重阳糕与菊花酒", "cat": "名菜与小吃", "era": "秦汉", "year": -100, "when": "西汉宫中已有，宋明以后民间普遍", "origin": "本土",
  "place": "陕西西安（汉长安）", "lng": 108.94, "lat": 34.34,
  "text": "《西京杂记》记西汉宫中九月九日佩茱萸、吃“蓬饵”、饮菊花酒，说能使人长寿。“饵”是米粉加水蒸成的黏糕，蓬饵掺了有香味的蓬草，就是后来重阳糕的前身。菊花酒是在菊花开时连茎叶掺进黍米酿造，到第二年重阳才喝。宋人重阳“饮新酒，泛萸簪菊”；明代宫中从九月初一起吃花糕。后来的重阳糕多用糯米粉，“糕”谐音“高”，讲究的做成九层宝塔形，上面捏两只小羊，取“重阳（羊）”之意。",
  "note": "《西京杂记》旧题刘歆撰，一说为东晋葛洪所辑，成书年代有争议。桓景随费长房登高避疫的故事出自南朝《续齐谐记》，属传说。",
  "src": [S("中国日报网（光明网）：九九重阳，重阳节的来历", "https://cn.chinadaily.com.cn/a/202210/04/WS6340e64ea310817f312f1345.html"),
          S("新京报：《西京杂记》中的重阳求寿与蓬饵", "https://www.bjnews.com.cn/detail/1792280924019914.html"),
          S("中国非物质文化遗产网：重阳酿菊花酒的习俗", "https://www.ihchina.cn/luntan_details/7311.html"),
          S("中新网：重阳糕有多讲究", "https://www.chinanews.com.cn/cul/2025/10-29/10506271.shtml"),
          S("新华网（中国民俗网）：重阳的源头与历史演变", "https://www.xinhuanet.com/politics/2016-10/09/c_129314540.htm")]},
 {"name": "春盘与春饼", "cat": "名菜与小吃", "era": "魏晋南北朝", "year": 300, "when": "东汉立春吃生菜，魏晋五辛盘，唐代春盘、春饼", "origin": "本土",
  "place": "各地（今以北方春饼最常见）", "lng": 116.4, "lat": 39.9,
  "text": "东汉《四民月令》已记立春吃生菜，取迎新之意，这里的“生菜”泛指可生吃的蔬菜。魏晋时元日要上“五辛盘”，用葱、蒜、韭、芸苔、胡荽等辛味菜，说能发散五脏之气、防春季疫病。唐代在此基础上加入萝卜、莴苣等新菜，叫“春盘”，用薄面饼卷着吃就是“春饼”，杜甫有“春日春盘细生菜”句。后来又演变出春卷，今天北方立春仍有用春饼卷合菜“咬春”的习惯。",
  "src": [S("新华网（人民日报海外版）：立春，一卷春饼“咬”住春天", "https://www.news.cn/20260204/5c2ed6029e1646cd894f1d2f75abd2f0/c.html"),
          S("人民日报海外版：从五辛盘到春盘，再到春饼卷合菜", "https://paper.people.com.cn/rmrbhwb/pc/content/202602/04/content_30138150.html"),
          S("爱思想（刘礼堂、熊燃）：唐代长江上中游地区的岁时节令（五辛盘与春盘）", "https://www.aisixiang.com/data/124138.html"),
          S("凤凰网：百年前的立春“春食”与春饼（杜甫“春日春盘细生菜”）", "https://news.ifeng.com/c/8N7pAD3G6n3")]},
 {"name": "屠苏酒", "cat": "饮品", "era": "魏晋南北朝", "year": 450, "when": "南朝已有酒方与元日饮用习俗，宋代最盛", "origin": "本土",
  "place": "湖北江陵（荆楚）", "lng": 112.2, "lat": 30.35,
  "text": "屠苏酒是过年喝的药酒。现存最早的酒方见于南朝刘宋陈延之《小品方》，用大黄、川椒、白术、桂、桔梗、乌头、菝葜切碎装进绢袋，除夕中午沉到井里，元旦一早取出泡酒。南朝《荆楚岁时记》记元日全家依次拜贺，进椒柏酒、桃汤、屠苏酒和胶牙饧，下五辛盘；喝屠苏要从年少的先喝，年长的最后喝，与平常饮酒次序相反，西晋董勋解释说小孩添岁所以先贺，老人失岁所以后饮。汉代过年则喝椒柏酒。宋代苏辙诗“年年最后饮屠苏”，说的就是这个规矩。这一习俗后来还传到日本。",
  "note": "《小品方》称屠苏酒是“华佗之法”，但华佗本人没有留下相关著作，无法证实，多认为是后人托名。",
  "src": [S("中国作家网：屠苏酒方与元日饮酒仪式", "https://www.chinawriter.com.cn/n1/2025/0117/c442005-40403993.html"),
          S("中新网：中国古代人过年都喝什么酒（椒柏酒、屠苏酒）", "https://www.chinanews.com.cn/hr/2011/02-11/2836232.shtml"),
          S("环球网：古人过年饮屠苏酒", "https://m.huanqiu.com/article/9CaKrnJI0tw"),
          S("中新网：屠苏酒中的中华文化", "https://www.chinanews.com.cn/gn/2022/02-01/9666746.shtml")]},
 {"name": "年糕", "cat": "主食", "era": "元明", "year": 1500, "when": "先秦已有米糕“粉餈”，明代始见“年糕”之名", "origin": "本土",
  "place": "江苏苏州、浙江宁波", "lng": 121.0, "lat": 30.6,
  "text": "把蒸熟的米捣成黏糕，先秦就有，《周礼》里的“粉餈”被认为是年糕的雏形；汉代叫“饵”“糍”，扬雄《方言》已出现“糕”字。唐代冯贽《云仙杂记》记洛阳人家正月十五吃“玉粱糕”。明嘉靖《姑苏志》有“二日食年糕”，崇祯年间《帝京景物略》记北京元旦吃黍糕，叫“年年高”。到清代，苏州过年用年糕祭神、供祖、送亲友。南方多用粳米、糯米，北方多用黄米；宁波慈城水磨年糕今为浙江省非物质文化遗产。",
  "src": [S("什么值得买：一篇读懂中国人的“年年高”（年糕历代文献）", "https://post.smzdm.com/p/a65xo460/"),
          S("澎湃新闻：慈城年糕与《桃源乡志》“良湖稻可做年糕”", "https://www.thepaper.cn/newsDetail_forward_11351362"),
          S("我们的中国故事：宁波慈城年糕", "https://www.ourchinastory.com/cn/7278")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
