#!/usr/bin/env python3
"""第四十六轮：origin 字段统一为“本土”或“外来”；补全“烧酒”的来源地与“阿剌吉”文献及起源争议。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
n = 0
for f in foods:
    if f["origin"].startswith("本土") and f["origin"] != "本土":
        f["origin"] = "本土"; n += 1
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("normalized", n)

# 烧酒：标为“外来”但缺来源地，且正文未说明为何算外来。补“阿剌吉”的文献与争议。
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
for f in foods:
    if f["name"] != "烧酒":
        continue
    f["from"] = "西域或南洋（有争议）"
    add = ("元代文献中的蒸馏酒常用外来名称：《居家必用事类全集》有“南番烧酒法”，注“番名阿里乞”，被认为是最早记载蒸馏烧酒工艺的元代史料；"
           "太医忽思慧《饮膳正要》记载“阿剌吉酒”，“用好酒蒸熬取露”。“阿剌吉”一词被认为是从南洋、西域传来的，因此有烧酒或蒸馏技术随元代对外交流传入的说法。")
    if "阿剌吉" not in f["text"]:
        f["text"] = f["text"].replace("此前中国人喝的主要是度数较低的发酵酒，如黄酒、米酒。", "此前中国人喝的主要是度数较低的发酵酒，如黄酒、米酒。" + add, 1)
    f["note"] = ("蒸馏酒的起源争论很大：有东汉、唐、宋、金、元多种说法，本库按“随元代传入、元以后普及”的说法标为外来，但并无定论。"
                 "河北承德青龙县出土过一套金代铜烧酒锅，试验证明可以蒸酒；2024年郑州大学团队和江西考古研究院先后用海昏侯墓出土的西汉青铜蒸馏器仿制品做实验，都蒸出了酒，"
                 "但宋史学者李华瑞指出，汉代蒸馏器更多用于炼丹、萃取花露，没有文献证明被用来造饮用烧酒。可以确定的是元代以后烧酒才普及。")
    have = {s.get("url") for s in f["src"]}
    for s in [S("酿酒科技：白酒起源文献考辨（《居家必用事类全集》“南番烧酒法”、《饮膳正要》阿剌吉酒）", "https://www.chemalink.net/data/download/3a0383b584227cc6.html"),
              S("酿酒科技：中国白酒起源诸说（金代铜烧酒锅）", "https://www.chemalink.net/data/download/006d708327ce8529.html"),
              S("川观新闻：李华瑞谈蒸馏酒起源须考古与文献双重印证", "https://cbgc.scol.com.cn/news/7965000")]:
        if s["url"] not in have:
            f["src"].append(s)
    f["route"] = "西域"
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("烧酒 updated")
