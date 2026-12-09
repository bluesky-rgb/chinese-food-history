#!/usr/bin/env python3
"""第九次扩充：西北、闽、瑶族饮食与中餐申遗（每条附出处）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "维吾尔族抓饭", "cat": "主食", "era": "改革开放以来", "year": 1990, "when": "新疆传统宴席主食", "origin": "本土",
  "place": "新疆乌鲁木齐", "lng": 87.62, "lat": 43.83,
  "text": "维吾尔语叫polu。先用羊油或植物油炒洋葱和带骨羊肉，再放切成条的黄胡萝卜和红胡萝卜，加水后把大米铺在上面小火焖熟，有的还加葡萄干、杏干。乌鲁木齐的老饭馆通常一天只焖一大锅，卖完为止；抓饭也是新疆宴席上的招牌主食。",
  "note": "起源年代没有可靠文献，年份只用于在时间轴上排序。",
  "src": [S("澎湃新闻：别再说“新疆手抓饭”了", "https://m.thepaper.cn/newsDetail_forward_32313366"),
          S("维基百科：抓饭", "https://zh.wikipedia-on-ipfs.org/wiki/%E6%8A%93%E9%A5%AD")]},
 {"name": "沙湾大盘鸡", "cat": "名菜与小吃", "era": "改革开放以来", "year": 1987, "when": "1987年", "origin": "本土",
  "place": "新疆沙湾", "lng": 85.62, "lat": 44.33,
  "text": "312国道穿过沙湾县城，往来伊犁、塔城的长途司机在这里吃午饭。1987年厨师李士林在沙湾开饭店，一次把炒好的鸡块用醒面的大托盘端上桌，客人跟着要“一大盘子鸡”，叫久了就成了大盘鸡。它用鸡块、土豆、干辣皮子炒炖，配皮带面，后来沿国道传遍全国，又衍生出大盘鱼、大盘肚等“大盘”系列。",
  "note": "“谁最先做出大盘鸡”有多种说法，李士林是被报道最多的一位。",
  "src": [S("新华网：新疆大盘鸡的故事，要从40多年前说起", "https://www.news.cn/ci/20250210/0d7989c0c1d04f8fa58dea36202e2389/c.html"),
          S("中新社：新疆公路边江湖菜“草鸡变凤凰”", "https://china.huanqiu.com/article/48bfPoJbcR7")]},
 {"name": "沙县小吃", "cat": "名菜与小吃", "era": "改革开放以来", "year": 1997, "when": "1980年代外出开店，1997年县里扶持成产业", "origin": "本土",
  "place": "福建三明沙县", "lng": 117.79, "lat": 26.40,
  "text": "1980年代起，沙县农民挑着木槌和锅到福州、厦门开小吃店，卖拌面、扁肉、炖罐。1997年5月沙县召开专题会议，把小吃定为支柱产业，成立小吃办和同业公会、注册商标，按“一乡一城”组团外出。2004年上海门店已超千家；到2026年国内门店近10万家，年营业额超550亿元，还在海外开了240多家店。",
  "src": [S("人民日报：沙县小吃里的大学问", "https://www.peopleapp.com/column/30052393345-500007545741"),
          S("澎湃新闻：沙县小吃的逆袭记", "https://m.thepaper.cn/baijiahao_10417002"),
          S("新华网：沙县小吃制作技艺飘香走世界", "https://www.news.cn/photo/20261202/070d8a0a2eff4fc29f2061dfd728477a/c.html")]},
 {"name": "瑶族油茶", "cat": "饮品", "era": "改革开放以来", "year": 2022, "when": "2021年国家级非遗，2022年入人类非遗名录", "origin": "本土",
  "place": "广西桂林恭城", "lng": 110.83, "lat": 24.83,
  "text": "南岭山区潮湿多瘴气，瑶族把茶叶、生姜、大蒜放进铁锅反复捶打，再加热水熬煮，叫“打油茶”，配炒米、花生、葱花吃，用来驱湿暖身。恭城人常说喝一碗油茶才算一天开始。瑶族油茶习俗2021年列入国家级非遗，2022年作为“中国传统制茶技艺及其相关习俗”的一部分列入联合国教科文组织人类非遗代表作名录。",
  "note": "当地说恭城打油茶始于唐代，这是地方说法，没有找到原始文献。",
  "src": [S("中国非物质文化遗产网：茶俗（瑶族油茶习俗）", "https://www.ihchina.cn/project_details/23894.html"),
          S("湖南日报新媒体：瑶族油茶", "https://m.voc.com.cn/xhn/news/202502/27432292.html"),
          S("人民政协网：广西恭城一碗油茶的非遗体验", "https://www.rmzxw.com.cn/c/2020-09-21/2672658.shtml")]},
 {"name": "“中餐”列入人类非遗", "cat": "器具与习惯", "era": "改革开放以来", "year": 2026, "when": "2026年12月1日", "origin": "本土",
  "place": "福建厦门", "lng": 118.09, "lat": 24.48,
  "text": "2026年12月1日，在厦门召开的联合国教科文组织保护非遗政府间委员会第21届常会上，中国申报的“中餐——中国人关于食物烹饪及享用的知识和实践”列入人类非遗代表作名录。这个项目涵盖食材选择、加工、组配、烹调和享用，贯穿一日三餐、节庆和人生礼仪。至此中国共有46个项目列入联合国教科文组织非遗名录、名册。",
  "src": [S("人民日报：“中餐”列入人类非遗代表作名录", "https://cpc.people.com.cn/n1/2026/1202/c64387-40844198.html"),
          S("新华网：中餐，“舌尖上”的中华文脉", "https://www.news.cn/politics/20261202/0a5e2a5e24794c5ca2de55348afcd2e2/c.html")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
