#!/usr/bin/env python3
"""第一百零八次扩充（辽与西夏）：辽代四时捺钵与头鱼宴、西夏的多元饮食。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "辽代四时捺钵与头鱼宴", "cat": "肉食与水产", "era": "宋", "year": 1000, "when": "辽（907—1125）", "origin": "本土",
  "note": "鸭子河的位置采用今松花江一段的一般说法，地图坐标为示意。",
  "place": "春捺钵：鸭子河（今松花江一带）", "lng": 124.30, "lat": 45.20,
  "text": "契丹是“马牛到处即为家，一卓穹庐数乘车”的马背民族。辽朝虽有上京、东京、南京（今北京）、西京、中京五座都城，皇帝却很少常住，而是一年四季在各地行营之间流动，“捺钵”就是契丹语中皇帝行营的意思：春天到鸭子河，夏天进山避暑，秋天打猎，冬天避寒。春捺钵时捕得当年第一条鱼，要设“头鱼宴”；捕获第一只大雁，要设“头鹅宴”。这些宴会并非单纯吃喝玩乐：皇帝与各部族首领一起打猎、宴饮，接受地方贡品、赏赐别处特产，借此笼络部众，把松散的王朝串成一体；金、元、清各朝也多少继承了这套巡幸传统。契丹人崇尚豪饮，遇节日或贵客便大块吃肉、大碗喝酒，《新五代史》说辽世宗每见汉使“辄以酒肉困之”。辽朝重视农耕，得燕云十六州后农区扩大，大量粮食被用来酿酒，酒税由中央盐铁司直接征收，是一大财源。宋辽通使时，使臣从入境到出境要受赐约十次“御筵”。",
  "src": [S("澎湃新闻（2025）：大辽皇帝的“四时捺钵”与头鱼宴、头鹅宴", "https://www.thepaper.cn/newsDetail_forward_33628503"), S("人民政协网：首都博物馆“大辽五京”展——五京与四时捺钵", "https://www.rmzxw.com.cn/c/2018-10-19/2194909.shtml"), S("重庆工商大学学报：辽代的农业与酿酒业（豪饮、酒税归盐铁司）", "https://journal.ctbu.edu.cn/sk/cqgsSk/article/pdf/20090315"), S("京都大学《东洋史研究》：宋辽国信使的接待与御筵", "https://repository.kulib.kyoto-u.ac.jp/dspace/bitstream/2433/227433/1/JOR_73_2_217.pdf")]},
 {"name": "西夏的多元饮食", "cat": "器具与习惯", "era": "宋", "year": 1100, "when": "西夏（1038—1227）", "origin": "本土",
  "place": "兴庆府（今宁夏银川）", "lng": 106.23, "lat": 38.49,
  "text": "1038年党项人建立西夏，定都兴庆府（今银川），与两宋、辽、金并立，1227年被蒙古所灭。元朝没有为西夏修专史，西夏文又成了无人能解的“天书”，后人对西夏的了解多靠20世纪以来的出土文献。研究认为，党项人立国前的饮食以肉类和奶类为主；建国以后，原来单一的饮食结构逐渐改变，杂糅了党项、汉族、吐蕃、回鹘等民族的特点，形成多元的饮食结构，这是民族交往交流交融的结果。了解西夏日常生活的一把钥匙，是20世纪初在内蒙古额济纳旗黑水城遗址出土的《番汉合时掌中珠》：这本37页的西夏文与汉文双解词语集收录了1504个不重复的西夏字，是目前唯一的夏汉双解词典；它是民间坊刻本，刻工多为汉人，版式装帧都是宋代风格。",
  "note": "《掌中珠》所收饮食词语的具体名目，此处未逐一列出，待找到可靠出处后补充。",
  "src": [S("辽宁传媒学院学报（2024）：三交史视域下的西夏饮食结构的变迁（摘要）", "https://search.napstic.cn/literature/periodical/010lnczxb202403010"), S("新华网（2025）：这本小词典，见证千年前中华大地多民族交流——《番汉合时掌中珠》", "https://www.news.cn/politics/20251003/2031b3e9468644fb8d1c73f84dd82269/c.html"), S("西夏学（杜建录）：黑水城汉文文献综述", "https://www.sinoss.net/uploadfile/2010/1130/10729.pdf"), S("杜建录：西夏学的传承与发展（《掌中珠》与西夏文解读）", "https://www.sinoss.net/upload/resources/file/2023/04/10/31492.pdf")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
