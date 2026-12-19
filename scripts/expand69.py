#!/usr/bin/env python3
"""第六十九次扩充（近代食品工业）：机器面粉厂、冠生园。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "机器面粉厂", "cat": "主食", "era": "清", "year": 1900, "when": "1898年上海阜丰面粉厂创办、1900年投产；一战期间进入“黄金时代”", "origin": "外来", "from": "美国（进口磨粉机器）", "route": "海路",
  "place": "上海", "lng": 121.47, "lat": 31.25,
  "text": "石磨磨面延续了两千年，到清末，机器磨粉随着通商口岸进入中国。1898年，孙多鑫、孙多森兄弟在上海创办阜丰面粉厂，1900年开工，机器从美国密尔沃基的艾利斯公司进口，被看作中国第一家现代化面粉厂，它的“自行车”牌面粉行销四十年。无锡荣宗敬、荣德生兄弟也从面粉起家，创办茂新、福新等面粉厂，把面粉和棉纱都做成了大产业；他们“办一家厂就去银行贷款，再办第二家”的“滚雪球”扩张法很有名。1914年第一次世界大战爆发，欧洲面粉对华倾销减少，国产机制面粉从预购到抢购，阜丰不但在济宁、新乡开分厂，还在上海、无锡租办多家面粉厂，销路扩大到江苏、河南、安徽、山东、河北和东北。1921年上海面粉交易所开业，规定以茂新厂“绿兵船”面粉为标准粉，只有阜丰的“自行车”粉可以与之并立。",
  "note": "天津1878年有轮船招商局会办朱其昂创办的“贻来牟机器磨坊”，一般称为中国第一家机器磨面的工厂；“第一家现代面粉厂”的说法因标准不同而有差异。",
  "src": [S("Industrial History of Hong Kong Group：孙多森与阜丰面粉厂（1898年创办、1900年投产、美国Allis机器、自行车牌）", "https://industrialhistoryhk.org/?p=40017"), S("新浪财经：阜丰面粉厂的黄金时代（一战、分厂、1921年面粉交易所“绿兵船”标准粉与“自行车”粉）", "https://finance.sina.cn/2022-02-01/detail-ikyamrmz8560998.d.html?vt=4"), S("凤凰网：荣氏家族，做大了面粉和棉纱（“滚雪球”扩张）", "https://news.ifeng.com/c/7fmvmyMSazi"), S("可可诗词网（历史大事）：中国第一家机器磨坊开办（1878年天津贻来牟）", "https://kekeshici.com/lishi/lishidashi/94783.html")]},
 {"name": "冠生园", "cat": "名菜与小吃", "era": "民国", "year": 1915, "when": "1915年创立于上海；1918年改组为冠生园股份有限公司", "origin": "本土",
  "place": "上海老城厢（九亩地露香园路）", "lng": 121.49, "lat": 31.23,
  "text": "冠生园是近代上海由小摊做成的食品工业企业。创办人冼冠生1887年生于广东佛山，15岁到上海宵夜馆当学徒学烹调和糕点，后来在城隍庙一带摆摊卖鱼生粥、广东馄饨，又开“冠香”小店提篮卖蜜饯、陈皮梅、牛肉干。1910年《申报》上就有冠香号中秋月饼的广告，还接受“函购”。他与戏院名角合伙集资，改良陈皮梅制法，1915年在老城厢九亩地开店，1918年改名冠生园并成立股份有限公司，几年间发展到十五家工厂门店、一千多名员工，产品扩大到饼干、糖果、罐头，与老牌的泰康、梅林三足鼎立。冠生园用“科学炉焙”做月饼，打进天津等外埠市场；1934年请电影明星胡蝶代言，“唯中国有此明星，唯冠生园有此月饼”的广告语红遍全国。今天上海冠生园生产的大白兔奶糖，是许多人的童年记忆。",
  "note": "大白兔奶糖的起始年份说法不一：英文维基百科称1943年起生产，冠生园2025年称“大白兔正值诞生66周年”，即1959年。",
  "src": [S("上观新闻（文汇报）：110岁冠生园（1915年创立于九亩地、1934年胡蝶代言广告）", "https://www.shobserver.cn/wx/detail.do?id=995262"), S("CNPP品牌网：冼冠生生平（佛山、学徒、冠香、1918年成立股份公司、与泰康梅林鼎立）", "https://www.cnpp.cn/focus/3509075.html"), S("中国作家网：冠生园的月饼生意（1910年《申报》冠香号月饼广告、1931年天津“科学炉焙”月饼）", "https://www.chinawriter.com.cn/n1/2023/0928/c442005-40087000.html"), S("Wikipedia：White Rabbit (candy)（1943年起生产）", "https://en.wikipedia.org/wiki/White_Rabbit_(candy)")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
