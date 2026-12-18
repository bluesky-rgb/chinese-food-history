#!/usr/bin/env python3
"""第五十七次复核：马料、牛刍两条换用带简号的释文和侯旭东研究作出处，并补悬泉诏书的后续变化。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
A = {a["animal"]: a for a in H}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
XFJ = S("新法家：张家山汉简《二年律令》释文（带简号：金布律421—425）", "https://www.xinfajia.net/503.html")
HOU = S("侯旭东：汉代律令与传舍管理（搜狐转载；引《金布律》简425与悬泉置诏书）", "https://www.sohu.com/a/585623617_121124388")
def ms(animal, title):
    for m in A[animal]["milestones"]:
        if m["title"] == title: return m
    raise KeyError(title)
m = ms("马", "汉律定马料")
m["text"] = "《二年律令·金布律》规定官马的饲料定量：“马日匹二斗粟，一斗菽”，即每匹马每天粟二斗、豆一斗；驿站的传马、使马和都城马厩的马“日匹菽一斗半斗”。张家山汉简《算数书》里也有计算传马草料分配的算题。马吃粮食加豆类的精料，说明官府养马不只靠放牧和草料。到西汉后期，敦煌悬泉置出土的诏书引述的“令”把未央厩、大厩马和驿站传马的标准改为每天粟一斗一升、菽一升，走要道的传马还另加粟，饲料种类和数量都与汉初不同。"
m["src"] = [XFJ, HOU]
n = ms("牛", "汉律定牛草料")
n["text"] = "《二年律令·金布律》规定由官府喂养的牛马的草料：“犙以上牛”每天刍二钧八斤；拉车的“仆牛日刍三钧六斤，犊半之”，小牛减半，从冬季十一月开始发放，到第二年三月停止，正是没有青草可放牧的季节。因公务不能放牧的，也按冬季标准的一半供给。"
n["src"] = [XFJ]
P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
