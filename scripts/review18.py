#!/usr/bin/env python3
"""第十八轮全站复查：替换失效/镜像链接，修正年代与时期不一致。可重复运行。"""
import json
from pathlib import Path
D = Path(__file__).resolve().parent.parent / "data"
REPL = {
 "https://covid-19.chinadaily.com.cn/m/shandong/yantai/2015-03/09/content_19791007.htm":
   ("中新社东西问：姜中武谈1871年倪维思在烟台毓璜顶建果园", "https://www.chinanews.com.cn/gn/2022/12-28/9923203.shtml"),
 "https://www.toutiao.com/zixun/7548640481803290687/":
   ("央视新闻（澎湃）：海昏侯墓蒸馏器复制品蒸馏实验成功（2024年12月）", "https://www.thepaper.cn/newsDetail_forward_29630948"),
 "https://en.wikipedia.com/wiki/General_Tso%27s_Chicken": (None, "https://en.wikipedia.org/wiki/General_Tso%27s_chicken"),
 "https://en.wikipedia.com/wiki/Jinhua_ham": (None, "https://en.wikipedia.org/wiki/Jinhua_ham"),
 "https://en.wikipedia-on-ipfs.org/wiki/Wenchang_chicken": (None, "https://en.wikipedia.org/wiki/Wenchang_chicken"),
 "https://zh.wikipedia-on-ipfs.org/wiki/%E6%8A%93%E9%A5%AD": (None, "https://zh.wikipedia.org/wiki/%E6%8A%93%E9%A5%AD"),
}
def fix_src(lst):
    n = 0
    for x in lst or []:
        if x.get("url") in REPL:
            t, u = REPL[x["url"]]
            if t: x["title"] = t
            x["url"] = u; n += 1
    return n
F = json.loads((D / "foods.json").read_text(encoding="utf-8"))
n = sum(fix_src(f.get("src")) for f in F)
for f in F:
    if f["name"] == "喇家面条": f["year"] = -2100          # 约4000年前，归入史前（夏以前）
    if f["name"] == "青稞与糌粑": f["era"] = "先秦"         # 约3500年前，按时间轴归入先秦段
    if f["name"] == "烧酒":
        f["note"] = "蒸馏酒的起源争论很大：有东汉、唐、宋、元多种说法。2024年郑州大学团队和江西考古研究院先后用海昏侯墓出土的西汉青铜蒸馏器仿制品做实验，都蒸出了酒，认为西汉已可能有蒸馏酒，但还不能说明当时普遍饮用。可以确定的是元代以后烧酒才普及。"
F.sort(key=lambda f: f["year"])
(D / "foods.json").write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in F) + "\n]\n", encoding="utf-8")
H = json.loads((D / "husbandry.json").read_text(encoding="utf-8"))
for a in H:
    for m in a["milestones"]: n += fix_src(m.get("src"))
(D / "husbandry.json").write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("links fixed", n)
