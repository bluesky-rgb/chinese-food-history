#!/usr/bin/env python3
"""第二轮复查：青稞、葵、汉唐条目。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
by = {f["name"]: f for f in foods}
def S(t, u): return {"title": t, "url": u}
TEA = S("Lu et al. 2016，Scientific Reports：汉阳陵与阿里故如甲木出土的最早茶叶", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4704058")
AST = S("中新社东西问：孙维国谈阿斯塔那出土的唐代月饼、胡饼", "https://www.chinanews.com.cn/dxw/2025/10-05/10494228.shtml")
fix = {
 "青稞与糌粑": dict(text="西藏阿里格布赛鲁墓地出土了约3500年前的裸大麦（青稞），是西藏目前最早的青稞实物；约3000年前山南邦嘎一带已形成以大麦为主的农业。高原气压低，煮饭费柴费时，把青稞炒熟磨粉做成糌粑，省燃料又便于游牧携带。",
     src=[S("Tang et al. 2025，Antiquity：阿里格布赛鲁墓地约3500年前的青稞", "https://discovery.ucl.ac.uk/id/eprint/10206464"),
          S("马普所：约3000年前藏中邦嘎已以大麦为主", "https://shh.mpg.de/1914795/barley-based-agriculture-in-central-tibet")]),
 "葵": dict(src=[S("贵州广播电视台：王祯《农书》称“葵为百菜之主”", "https://gzstv.com/a/4dac55f39adf4c399e488a0dd443782b")]),
 "茶": dict(note="实物证据比文字更早：陕西汉阳陵（汉景帝陵，约2100年前）陪葬坑里出土了茶叶。", src=[TEA]),
 "酥油茶": dict(src=[TEA]),
 "馕": dict(src=[AST]),
 "胡饼": dict(text="类似今天的芝麻烧饼，做法源自西域。长安街头随处可买，是唐代最流行的面食之一。白居易有“胡麻饼样学京都，面脆油香新出炉”，吐鲁番阿斯塔那唐墓出土过撒芝麻的小胡饼实物。", src=[AST]),

 "一日两餐": dict(text="秦汉以前普通人一般一天吃两顿：上午的朝食（饔）是主餐，下午的餔食（飧）常吃剩饭。贵族和帝王可以多吃，汉代皇帝有一日四食的规矩。",
     src=[S("澎湃：古代中国人每天吃两顿，为何后来变三顿了？", "https://www.thepaper.cn/newsDetail_forward_9656362")]),
 "一日三餐": dict(text="唐代士大夫已多有“中餐”，宋代城市生活丰富，夜市通宵营业，城里人一日三餐逐渐流行。但这只是城市和富裕人家，到明清，北方和许多农民仍是一日两餐。",
     src=[S("澎湃：古代中国人每天吃两顿，为何后来变三顿了？", "https://www.thepaper.cn/newsDetail_forward_9656362"),
          S("澎湃：古人的两餐与三餐，北方多两餐、南方多三餐", "https://www.thepaper.cn/newsDetail_forward_7768590")]),
}
for n, d in fix.items(): by[n].update(d)
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
M = json.loads((P.parent / "meta.json").read_text(encoding="utf-8"))
for m in M["myths"]:
    if m["claim"] == "古人一直一日三餐":
        m["fact"] = "秦汉以前普通人一般一日两餐。唐宋起城市里三餐逐渐流行，但直到明清，北方和许多农民仍是一日两餐，三餐全面普及是很晚近的事。"
(P.parent / "meta.json").write_text(json.dumps(M, ensure_ascii=False, indent=1), encoding="utf-8")
print("updated", len(fix))
