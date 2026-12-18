#!/usr/bin/env python3
"""第五十八次扩充（甘肃）：天水麻辣烫。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "天水麻辣烫", "cat": "名菜与小吃", "era": "改革开放以来", "year": 2024, "when": "2024年2月短视频走红，3月外地游客日均4万余人", "origin": "本土",
  "place": "甘肃天水", "lng": 105.72, "lat": 34.58,
  "text": "天水麻辣烫是短视频时代“一碗菜带火一座城”的典型。2024年2月，先后有美食博主发布天水街边麻辣烫的视频，其中2月13日一位大学生春节回家时随手拍的7秒视频播放量达8600万次；3月1日甘肃官方账号跟进，随后当地增开高铁和专线车、开设“麻辣烫一条街”、市场监管部门出台餐饮规范。3月中旬外地游客日均4万余人，有人排队5小时，相关话题播放量超过30亿次。它的底气在本地物产：“麻”是天水河谷的花椒，东汉《神农本草经》已有“秦椒”，北魏《齐民要术》说“蜀椒出武都，秦椒出天水”；“辣”是甘谷县的羊角辣椒，皮厚、色好、油分多，走红后每天约卖出2万斤；再配定西的手擀粉和张掖山丹的菜籽油，调料上泼滚油激出香气。",
  "src": [S("界面新闻：天水麻辣烫走红时间线、甘谷辣椒与客流数据（2024年3月25日）", "https://www.jiemian.com/article/10960489.html"), S("中国作家网（北京晚报）：麻辣烫之外看天水（7秒视频播放8600万次）", "https://www.chinawriter.com.cn/n1/2024/0328/c442005-40205033.html"), S("光明网（中国经济网）：麻辣烫背后，原来是这样的天水（《神农本草经》秦椒、《齐民要术》）", "https://m.gmw.cn/2024-03/23/content_1303693636.htm")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
