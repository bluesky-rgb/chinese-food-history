#!/usr/bin/env python3
"""第五十八次复核（畜牧·里耶秦简）：猪、家禽补里耶秦简所见的县官养畜。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
A = {a["animal"]: a for a in H}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
XH = S("新华网：千年简牍揭秘秦朝兴衰（里耶一号井出土3.6万余枚秦简、“更名诏书”猪称彘）", "http://www.news.cn/local/20240416/64d07a2bd70549f58804614aed52a8c9/c.html")
ZH = S("知乎日报：里耶秦简8-461“毋敢曰猪，曰彘”与扬雄《方言》", "https://daily.zhihu.com/story/9763312")
LIU = S("丝绸之路网：刘自稳《试析里耶秦简的所属机构》（8-495仓课志、8-490+8-501畜官课志）", "https://www.silkroads.org.cn/portal.php?mod=view&aid=54457")
RUC = S("中国人民大学文学院：里耶秦简所见田官与畜官（引王彦辉论“仓课志”畜彘鸡狗、畜鴈产子）", "http://wenxueyuan.ruc.edu.cn/UploadFile/20170330/20170330095832163022.pdf")
BSM = S("武汉大学简帛研究中心：《里耶秦简（叁）》选释（三）（少内畜员牝彘、雌雄鸡及其值）", "https://m.bsm.org.cn/?qinjian%2F9586.html=")
LIYE = {"place": "湖南龙山里耶（秦迁陵县）", "lng": 109.47, "lat": 28.78}
add = {
 "猪": [dict(year=-220, when="秦统一后（里耶秦简8-461“更名方”）", title="“毋敢曰猪，曰彘”", **LIYE,
   text="2002年湖南龙山里耶古城一号井出土3.6万余枚秦简，多是秦洞庭郡迁陵县的官府档案。其中8-461号木牍记录秦统一后改定的名称，有一条“毋敢曰猪，曰彘”：不准叫“猪”，要按秦地习惯叫“彘”。扬雄《方言》说关东、关西有的叫彘、有的叫豕，南楚叫豨，可见当时各地对猪的叫法很不统一。同批简里，县仓的考核项目“仓课志”就包括饲养彘、鸡、狗、鴈和它们的产仔、死亡，县少内的“畜员”账上也记有母猪（牝彘）的数目，说明秦代县级官府自己就养猪。",
   src=[XH, ZH, LIU, RUC, BSM])],
 "家禽": [dict(year=-220, when="秦统一后（里耶秦简“仓课志”与第10层畜簿）", title="县仓养鸡鴈", **LIYE,
   text="里耶秦简8-495号“仓课志”是迁陵县对仓的考核项目，其中除了管理刑徒，还要考核仓里饲养的彘、鸡、狗、鴈四类禽畜，包括“畜鴈产子”和死亡的数目；马、牛、羊则归“畜官”管理，另有“畜官课志”。研究者认为县仓养鸡、猪、狗是副业。第10层简还有一些畜簿，逐项登记雌鸡、雄鸡的只数，并注“少”，有一枚记“雄鸡一，直（值）三”“雌鸡一，直二”，给鸡标了价值。",
   src=[LIU, RUC, BSM])],
}
for k, ms in add.items():
    have = {m["title"] for m in A[k]["milestones"]}
    for m in ms:
        if m["title"] not in have:
            A[k]["milestones"].append(m)
    A[k]["milestones"].sort(key=lambda m: m["year"])
P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
