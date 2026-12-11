#!/usr/bin/env python3
"""第二十轮：饺子条目补写名称演变和“过年吃饺子”的来历，并归入节令“过年”。可重复运行。"""
import json, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
P = R / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
for f in foods:
    if f["name"] != "饺子": continue
    f["when"] = "唐代已有实物，明代成为北方过年食品"
    f["text"] = ("新疆吐鲁番阿斯塔那唐墓出土过饺子实物，形状和今天几乎一样，说明唐代饺子已传到西域。"
                 "名称几经变化：唐代还常叫“馄饨”“牢丸”，宋代叫“角儿”“角子”，元明叫“扁食”，明代开始出现“饺儿”的写法。"
                 "过年吃饺子至迟在明代已成北方习俗：万历年间沈榜《宛署杂记》记北京“元旦拜年，作匾食”；"
                 "天启年间太监刘若愚《酌中志》记宫中正月初一五更起，饮椒柏酒，“吃水点心，即扁食也”，有的还暗包一两枚银钱，吃到的人占一年吉兆。"
                 "清代讲究除夕守岁时包、子时吃，取“更岁交子”之意，“每年初一，无论贫富贵贱，皆以白面做饺食之”。")
    f["note"] = "饺子由东汉张仲景“祛寒娇耳汤”而来的说法是民间传说，没有早期文献依据。"
    have = {s.get("url") for s in f["src"]}
    for s in [S("中国作家网（北京青年报）：饺子是怎么诞生的（《酌中志》正月初一吃扁食）", "https://www.chinawriter.com.cn/n1/2024/0205/c442005-40173797.html"),
              S("中新网（中国国学网）：角儿、扁食与《宛署杂记》“元旦拜年，作匾食”", "https://www.chinanews.com.cn/hwjy/2010/11-26/2684267.shtml"),
              S("湖南日报新湖南：饺子的千年史", "https://m.voc.com.cn/xhn/news/202506/29599757.html")]:
        if s["url"] not in have: f["src"].append(s)
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
# 归入节令“过年”
fs = R / "scripts" / "festivals.py"
t = fs.read_text(encoding="utf-8")
if '"年糕", "屠苏酒", "杀猪菜"]' in t:
    fs.write_text(t.replace('"年糕", "屠苏酒", "杀猪菜"]', '"饺子", "年糕", "屠苏酒", "杀猪菜"]'), encoding="utf-8")
subprocess.run([sys.executable, str(fs)], check=True)
print("done")
