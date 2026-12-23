#!/usr/bin/env python3
"""第九十七次扩充（餐桌卫生）：伍连德“卫生餐台”与公筷公勺、2020年公筷行动。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "卫生餐台：转盘与公筷公勺", "cat": "器具与习惯", "era": "民国", "year": 1915, "when": "1915年前后伍连德提出“卫生餐台”；1934年起新生活运动提倡公共筷子", "origin": "本土",
  "place": "哈尔滨、天津等地", "lng": 126.63, "lat": 45.75,
  "text": "先秦到汉代，中国人席地而坐、一人一案，基本是分餐；唐宋以后围桌合食逐渐普及，到明清成了今天熟悉的样子。民国初年，主持扑灭1910年东北肺鼠疫的公共卫生专家伍连德，又把目光投向合餐的卫生问题。据说1915年一次医学会议上，一位美国医生问他怎样能让吃中餐更卫生，九个月后他在一份新创刊的医学杂志创刊号上发表《中国的卫生餐台》：在厚圆木板底部中央嵌入铁柱，架在转轴上，板子可以随意转动；板上放大圆盘盛菜，每道菜旁放一份公用筷匙，先夹到自己碗碟里再吃。这就是今天酒席桌上转盘和公筷公勺的由来。当时他针对的主要是肺结核，按今天的认识，肺结核主要经飞沫和空气传播，基本不经食器传染，但这套设计改变了人们对共餐卫生的感受。1934年蒋介石在南昌发起“新生活运动”，以“规矩、清洁”为目标，订出《新生活须知》95条，天津南开大学的学生也被要求使用“公共筷子”。",
  "note": "伍连德发表“卫生餐台”的具体年份，资料有1915年、1916年等说法；也有报道把转盘公筷与1910年东北鼠疫直接联系起来。有文章只称伍连德“宣称”发明了这种转盘。",
  "src": [S("关键评论网：伍连德与“卫生餐台”（1915年医学讨论会、针对肺结核）", "https://www.thenewslens.com/article/19538"), S("儒家网：分餐古已有之——伍连德“卫生餐台”原文描述", "https://www.rujiazg.com/article/18355"), S("新华网：伍连德与1910年东北鼠疫、旋转餐盘与公筷公勺", "https://www.xinhuanet.com/politics/2020-03/27/c_1125774087.htm"), S("天下杂志·微笑台湾：百年前防疫与餐桌转盘（雷祥麟研究）", "https://smiletaiwan.cw.com.tw/article/4446"), S("世界日报：中国并非自古合餐——从一人一案到民国公筷运动", "https://www.worldjournal.com/wj/amp/story/125050/9826879"), S("澎湃新闻（深町英夫）：民国时期的新生活运动（规矩清洁、《新生活须知》95条）", "https://www.thepaper.cn/newsDetail_forward_1894634"), S("中研院近史所（雷祥麟）：习惯成四维——新生活运动与南开学生使用公共筷子", "https://www.mh.sinica.edu.tw/MHDocument/PublicationDetail/PublicationDetail_1430.pdf")]},
 {"name": "公筷公勺行动（2020）", "cat": "器具与习惯", "era": "改革开放以来", "year": 2020, "when": "2020年新冠疫情期间", "origin": "本土",
  "place": "浙江杭州等地", "lng": 120.15, "lat": 30.28,
  "text": "2020年新冠疫情暴发后，许多地方重新倡导吃饭使用公筷公勺，媒体纷纷回顾伍连德当年的“卫生餐台”。杭州市疾控中心的11名专家做了一个小实验：6道菜分两组交替食用，一组用公筷、一组不用，约40分钟后采样检测。结果不用公筷的一组菌落总数全部更高，凉拌黄瓜相差3倍，咸菜八爪鱼相差250倍；专家解释，不用公筷既会把口腔细菌带到菜上，也会造成不同菜品之间的交叉污染。研究者认为，公筷不破坏围桌共餐的氛围，又用工具隔出一道卫生边界，是合餐制较容易被接受的改良。",
  "src": [S("中央社：杭州疾控公筷实验，落菌最多相差250倍", "https://www.cna.com.tw/news/acn/202005050086.aspx"), S("世界日报：疫情催生公筷（陈勇谈公筷是合餐制的改良）", "https://www.worldjournal.com/wj/amp/story/125050/9826879"), S("新华网（2020-03-27）：疫情中回顾伍连德与公筷公勺", "https://www.xinhuanet.com/politics/2020-03/27/c_1125774087.htm")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
