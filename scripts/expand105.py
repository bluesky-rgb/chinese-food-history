#!/usr/bin/env python3
"""第一百零五次扩充（近代西点）：天津起士林、上海凯司令与海派西点。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "天津起士林", "cat": "名菜与小吃", "era": "清", "year": 1905, "when": "旧说1901年；据档案考证为光绪三十一年（1905）开办，1906年正式开店", "origin": "外来", "from": "德国", "route": "海路",
  "place": "天津（原法租界、今小白楼）", "lng": 117.21, "lat": 39.12,
  "text": "旧说起士林创办于1901年，创办人是随八国联军来津的德国宫廷厨师威廉·起士林。天津学者查阅档案后认为：创办人是德国人阿尔伯特·起士林（Albert Kiessling，1879年生），年轻时在远洋轮船上当厨师，1904年随船到香港，在德国人开的西餐店做厨师，1905年经德国驻京总领事建议来到天津，在法租界开了一家以自己名字命名的小西餐店，1906年正式开设起士林。当时租界里西方人很多，能吃到正宗西餐让他们有回家的感觉，生意红火。1913年他邀请擅长烤西点的德国朋友巴德来津合伙，店名改为“起士林·巴德”，1915年又在法租界开了分店；1934年由奥地利人陶必治等接手。起士林后来同时经营德式、俄式、法式菜，被视为天津乃至中国最早的西餐馆之一，奶油烤杂拌是招牌菜之一，老主顾们把芝士叫“起司”。",
  "note": "起士林的创办年份与创办人，有1901年“威廉·起士林随八国联军来津”与1905年“阿尔伯特·起士林”两说；“中国第一家西餐厅”之称亦有争议（广州太平馆、上海德大等创办更早）。",
  "src": [S("新浪（今晚报）：起士林始末——档案考证创办人与年份", "https://news.sina.cn/sa/2005-10-10/detail-ikkntiam4792259.d.html"), S("新浪：西餐老字号——太平馆1885、德大1897、起士林1901等", "https://sina.cn/detail/niktyyr0717684"), S("虎嗅：老牌国营西餐厅——起士林兼营德俄法餐、奶油烤杂拌", "https://m.huxiu.com/article/665151.html"), S("Wikipedia：Qishiling Restaurant（参考文献含《中国第一西餐品牌的争议史》）", "https://en.wikipedia.org/wiki/Qishiling_Restaurant")]},
 {"name": "凯司令与海派西点", "cat": "名菜与小吃", "era": "民国", "year": 1928, "when": "1928年凯司令开业；1937年老大昌创立", "origin": "外来", "from": "欧洲", "route": "海路",
  "place": "上海静安寺路（今南京西路茂名路口）", "lng": 121.46, "lat": 31.23,
  "text": "1920年代的上海，吃西餐成了身份的象征，但西餐馆都由外国人经营。1928年，中国商人林康民、邓宝山在静安寺路与慕尔鸣路（今南京西路、茂名路）路口开了一家西餐馆，被称为上海第一家中国人开的西餐馆，取名“凯司令”。半年后请来曾在德国餐馆以烤西点出名的凌庆祥，他和两个儿子擅长用奶油裱出花卉、动物和英文花体字，让凯司令的西点名声大振。店里一楼卖西点，楼上是西餐和咖啡座，招牌是栗子蛋糕：海绵蛋糕上堆满栗子蓉和“掼奶油”，此外还有哈斗、拿破仑、白脱蛋糕等。张爱玲常和好友炎樱来这里，后来把它写进了《色，戒》。1937年创立的老大昌以西番尼、哈斗、白脱蛋糕闻名；蝴蝶酥、别司忌、鲜奶小方等也成了上海人的童年甜味。",
  "note": "“凯司令”得名有三说：纪念北伐军凯旋；感谢帮忙租下门面的一位司令；或是天津“起士林”（Kiessling）的音译仿名。",
  "src": [S("中国日报（2014）：Pastry Commander——林康民、邓宝山、凌庆祥与凯司令", "https://www.chinadaily.com.cn/food/2014-11/15/content_18910596.htm"), S("澎湃新闻：92岁的“凯司令”（命名两说、张爱玲、各层经营、栗子蛋糕等）", "https://www.thepaper.cn/newsDetail_forward_9949860"), S("澎湃新闻：老大昌、凯司令等海派西点合集", "https://m.thepaper.cn/baijiahao_10158897"), S("Historic Shanghai：凯司令栗子蛋糕与起士林的渊源", "https://www.historic-shanghai.com/?p=5064")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
