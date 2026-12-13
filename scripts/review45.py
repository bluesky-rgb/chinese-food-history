#!/usr/bin/env python3
"""第四十五轮：合并重复条目“豉”与“豆豉”（第二十九次扩充误增），保留原“豉”并改名“豆豉（豉）”。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
old = next((f for f in foods if f["name"] in ("豉", "豆豉（豉）")), None)
dup = next((f for f in foods if f["name"] == "豆豉"), None)
if old:
    old["name"] = "豆豉（豉）"
    old["text"] = ("豉就是今天说的豆豉，是用黄豆或黑豆煮熟后靠霉菌发酵、再加盐制成的调味品，是中国最古老的发酵豆制品之一。"
                   "《史记·货殖列传》把“糵曲盐豉千荅”列为可比千乘之家的大宗买卖。湖南长沙马王堆一号汉墓出土过一罐“豆豉姜”；"
                   "汉墓还出土过专门盛盐和豉的双口陶壶，刻着“齐盐”“鲁豉”，说明山东的盐和豆豉当时最有名，也说明盐和豉在汉代都是生活必需的调料。"
                   "西晋陆机对王济夸江南“千里莼羹，未下盐豉”，这里的盐豉是豉汁；杜甫也写过“豉化莼丝熟”。豉汁后来演变出酱油。"
                   "今天广东阳江豆豉的酿制技艺是省级非物质文化遗产，豆豉鲮鱼、豉汁蒸排骨都离不开它，用豆豉、蒜和酱油调成的蒜蓉豆豉酱在中餐里也很常见。")
    have = {s.get("url") for s in old["src"]}
    for s in [S("Wikipedia：Douchi（豆豉）", "https://en.wikipedia.org/wiki/Douchi"),
              S("Shurtleff & Aoyagi：History of Fermented Black Soybeans (165 B.C. to 2011)", "http://www.soyinfocenter.com/pdf/150/FBS.pdf")]:
        if s["url"] not in have:
            old["src"].append(s)
if dup:
    foods.remove(dup)
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("merged" if dup else "already merged", "total", len(foods))
