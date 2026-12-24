#!/usr/bin/env python3
"""第一百四十五次扩充：芥菜与涪陵榨菜。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "芥菜与涪陵榨菜", "cat": "蔬菜", "era": "清", "year": 1898, "when": "芥菜春秋战国已有记载；涪陵榨菜创制于光绪二十四年（1898）", "origin": "本土",
  "place": "重庆涪陵", "lng": 107.39, "lat": 29.70,
  "text": "芥菜原产亚洲，在中国种植历史悠久，春秋战国时已有记载，按食用部位可分为三大类，常被腌成酸菜、福菜和梅干菜。涪陵榨菜用的是茎用芥菜的膨大茎，当地叫“青菜头”，涪陵人原本就爱把它腌成酱菜佐餐。据1963年四川文史专家两个多月的调查，榨菜创始于1898年，创始人是涪陵人邱寿安：他在湖北宜昌开酱园“荣生昌”，把老家捎来的两坛腌青菜头送给朋友，大受欢迎，于是回涪陵办厂、改进工艺、加入压榨工序，取名“榨菜”。借着长江航运，邱家榨菜经宜昌远销上海乃至南洋，邱家对配方保密十多年，技术外泄后各家纷纷仿制。涪陵冬季平均气温约6℃、多雾少日照，青菜头9月播种、生长膨大100多天，组织致密、口感嫩脆；收获后搭起五米高的架子“风脱水”，再经“三清三洗、三腌三榨”制成榨菜。涪陵榨菜传统制作技艺2008年列入第二批国家级非遗，常与欧洲酸黄瓜、德国甜酸甘蓝并称“世界三大名腌菜”；2024年涪陵榨菜产业总产值超过155亿元，出口到80多个国家和地区（参见“东北酸菜”）。",
  "note": "“世界三大名腌菜”是国内常见的说法，并非国际公认的评选。",
  "src": [S("中国非物质文化遗产网：榨菜传统制作技艺（涪陵榨菜传统制作技艺）", "https://www.ihchina.cn/project_details/14641/"), S("投资界：榨菜江湖（1963年调查确定邱寿安1898年创制）", "https://news.pedaily.cn/202011/462108.shtml"), S("环球网（2025）：涪陵榨菜产业与出口", "https://city.huanqiu.com/article/4NM1XJNyCea"), S("环球网：涪陵青菜头的种植与“风脱水”", "https://china.huanqiu.com/article/4GPUa4sd2j8"), S("台湾农业部苗栗区农业改良场（2024）：芥菜（原产地与分类）", "https://fae.moa.gov.tw/files/topics/5021/A02_1.pdf")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
