#!/usr/bin/env python3
"""第十七次扩充：节令食俗（每条附出处）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "寒食冷食与青团", "cat": "器具与习惯", "era": "秦汉", "year": 140, "when": "东汉已见于山西，唐宋最盛，清代并入清明", "origin": "本土",
  "place": "山西太原（青团在江浙）", "lng": 112.55, "lat": 37.87,
  "text": "清明前一两天是寒食节，家家禁火，只吃事先做好的冷食，是唯一以饮食习俗命名的传统节日。东汉时太原一带甚至冬天一个月不举火，刺史周举劝改为三天。唐代寒食最盛，吃饧、杏粥、麦粥、熟鸡蛋，清明再由宫中赐新火；北方做枣糕、“子推燕”，江浙用艾草或蓬蒿汁揉米粉做青团。清代以后寒食逐渐融入清明。",
  "note": "寒食纪念介子推的说法流传很广，但多数学者认为禁火冷食源于更古老的春季“改火”习俗，介子推故事是后来附会的。",
  "src": [S("文汇报（中国作家网）：寒食与清明，两节融并一节的历史流变", "https://www.chinawriter.com.cn/n1/2024/0403/c442005-40209337.html"),
          S("人民日报：节气清明是怎么和扫墓祭祖联系上的", "https://www.peopleapp.com/column/30051820504-500007428575"),
          S("中新网：清明的节令食物", "https://www.chinanews.com.cn/life/2022/04-02/9718038.shtml"),
          S("关键评论网：寒食节是唯一以饮食习俗命名的节日", "https://www.thenewslens.com/article/124351"),
          S("网易：寒食节的饮食习俗（唐代饧、杏粥、麦粥、鸡蛋）", "https://m.163.com/dy/article/JS70CN8C0521DQOP.html")]},
 {"name": "腊八粥", "cat": "主食", "era": "宋", "year": 1110, "when": "北宋已见记载，明清宫廷民间普遍", "origin": "本土",
  "place": "河南开封、浙江杭州", "lng": 114.31, "lat": 34.8,
  "text": "腊月初八原是“腊祭”之日，南朝《荆楚岁时记》已定为十二月八日。佛教又以这天为成道日，《东京梦华录》记北宋开封各大寺院这天作浴佛会，送“七宝五味粥”给门徒，叫腊八粥，城里人家也用果子杂料煮粥。南宋临安寺院和人家用胡桃、松子、柿、栗等煮粥，邻里互赠；清代雍和宫用大锅熬粥分送王公大臣。各地口味不同，江苏还有甜咸两种。",
  "src": [S("中国非物质文化遗产网：腊八节俗与腊八粥", "https://www.ihchina.cn/luntan_details/26401.html"),
          S("杭州网：走在申遗路上的腊八粥", "https://hznews.hangzhou.com.cn/chengshi/content/2018-01/19/content_6777365_2.htm"),
          S("新华网（北京晚报）：古代诗人怎么过腊八节", "https://www.news.cn/edu/20250107/fa0090d8b3cc41148a4c8e56ebbb7278/c.html")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
