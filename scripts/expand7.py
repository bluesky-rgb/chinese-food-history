#!/usr/bin/env python3
"""第七次扩充：地方与少数民族饮食（每条附出处）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "苗族酸汤与凯里酸汤鱼", "cat": "名菜与小吃", "era": "改革开放以来", "year": 1986, "when": "传统久远，1980年代走向市场", "origin": "本土",
  "place": "贵州凯里", "lng": 107.98, "lat": 26.58,
  "text": "黔东南远离海边又没有盐井，过去食盐昂贵，苗、侗等族用发酵的酸汤调味，“以酸代盐”，有“三天不吃酸，走路打蹿蹿”的俗话。白酸汤用糯米汤发酵五六天而成，红酸汤用番茄、辣椒发酵数月。1980年代凯里街头开始卖酸汤鱼，后来走向全国，凯里酸汤鱼制作技艺列入国家级非遗。",
  "note": "当地常说以酸代盐已有一千多年，具体起源年代缺少文献依据。",
  "src": [S("中国非物质文化遗产网：凯里酸汤鱼制作技艺", "https://www.ihchina.cn/project_details/23598.html"),
          S("人民日报海外版：凯里酸汤与以酸代盐", "https://paper.people.com.cn/rmrbhwb/html/2024-10/31/content_26088298.htm"),
          S("人民日报：这口千年酸汤如何做到25亿产值", "https://www.peopleapp.com/column/30049142121-500006273736")]},
 {"name": "壮族五色糯米饭", "cat": "主食", "era": "改革开放以来", "year": 2010, "when": "流传已久，2010年列入广西非遗", "origin": "本土",
  "place": "广西南宁武鸣", "lng": 108.27, "lat": 23.16,
  "text": "壮、布依、苗等族在农历三月三、清明等节日用植物汁把糯米染成黑、红、黄、紫、白五色：黑色来自枫叶，红、紫来自红蓝草和紫蕃藤，黄色来自密蒙花或栀子。广西方志《武缘县图经》记有三月三用枫叶汁染饭为黑色。2010年壮族五色糯米饭制作技艺列入广西自治区级非遗。",
  "src": [S("新华网：五色糯米饭，伴随广西“三月三”的岁月留香", "https://www.news.cn/local/20250330/281aaf14e7604e01a82428ff96f03565/c.html")]},
 {"name": "潮汕牛肉丸", "cat": "名菜与小吃", "era": "改革开放以来", "year": 2016, "when": "20世纪流行，2016年定地方标准", "origin": "本土",
  "place": "广东汕头", "lng": 116.68, "lat": 23.35,
  "text": "用当天宰杀的黄牛后腿肉，去筋膜后手工反复捶打成肉浆，再摔打起胶，用虎口挤成丸子在温水中定型，口感爽脆弹牙，分牛肉丸和包着牛筋的牛筋丸。2016年广东发布地方标准，牛肉含量大于90%才能叫“汕头牛肉丸”。",
  "src": [S("界面新闻：汕头牛肉丸的地方标准", "https://www.jiemian.com/article/8339118.html"),
          S("关键评论网：潮汕牛肉丸与沙茶火锅", "https://www.thenewslens.com/article/153659")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
