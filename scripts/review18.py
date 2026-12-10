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
 "https://ui.adsabs.harvard.edu/abs/2012Sci...336.1696W/abstract":
   (None, "https://doi.org/10.1126/science.1218643"),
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
    if f["name"] == "番薯":
        f["text"] = f["text"].replace("四个月就收成", "当年就有收成")
        extra = [{"title": "人民政协网：陈振龙、金学曾与先薯亭", "url": "https://www.rmzxw.com.cn/c/2016-11-17/1152307.shtml"},
                 {"title": "新京报：《金薯传习录》载金学曾批“所呈地瓜，剖煮而食”", "url": "https://www.bjnews.com.cn/detail/1794539716169153.html"}]
        have = {x.get("url") for x in f["src"]}
        f["src"] += [x for x in extra if x["url"] not in have]
    if f["name"] == "马铃薯":
        f["when"] = "17世纪末至18世纪"
        f["text"] = "原产南美安第斯山区，经海路传入。英国人坎宁安1700年前后在浙江舟山的通信中提到过它；可靠的中文记载以乾隆五十三年（1788）湖北《房县志》的“洋芋”为最早。清代在缺粮的山区和北方逐渐推广，叫洋芋、山药蛋、土豆等。吴其濬1848年《植物名实图考》称“阳芋”，并记山西、陕西、云贵都有种植。"
        f["note"] = "常说的“马铃薯一词最早见于1700年福建《松溪县志》”有争议：有学者考证那里指的是本土的黄独，日本学者误认为马铃薯后引入日语，清末黄遵宪又把这个词从日语借回汉语。"
        extra = [{"title": "新京报：劳费尔论中国马铃薯（坎宁安、吴其濬《植物名实图考》）", "url": "https://www.bjnews.com.cn/detail/1779527473169840.html"},
                 {"title": "汉斯出版社：中国马铃薯历史的语文学考察（“马铃薯”是来自日语的回归借词）", "url": "https://www.hanspub.org/journal/paperinformation?paperid=25248"}]
        have = {x.get("url") for x in f["src"]}
        f["src"] += [x for x in extra if x["url"] not in have]
    if f["name"] == "烧酒":
        f["note"] = "蒸馏酒的起源争论很大：有东汉、唐、宋、元多种说法。2024年郑州大学团队和江西考古研究院先后用海昏侯墓出土的西汉青铜蒸馏器仿制品做实验，都蒸出了酒，认为西汉已可能有蒸馏酒，但还不能说明当时普遍饮用。可以确定的是元代以后烧酒才普及。"
F.sort(key=lambda f: f["year"])
(D / "foods.json").write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in F) + "\n]\n", encoding="utf-8")
H = json.loads((D / "husbandry.json").read_text(encoding="utf-8"))
EXTRA_H = {
 "小龙虾来到中国": {"title": "凤凰网：从日本到中国——小龙虾约1928—1929年经日本传到南京附近", "url": "https://finance.ifeng.com/a/20170824/15602933_0.shtml"},
 "稻虾共作": {"title": "半月谈（新浪）：2018年稻田养虾1261万亩，占小龙虾养殖面积75%，也带来“虾田种稻”问题", "url": "https://news.sina.com.cn/c/2020-08-06/doc-iivhuipn7075742.shtml"},
}
for a in H:
    for m in a["milestones"]:
        n += fix_src(m.get("src"))
        e = EXTRA_H.get(m["title"])
        if e and e["url"] not in {x.get("url") for x in m["src"]}: m["src"].append(e)
(D / "husbandry.json").write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("links fixed", n)
