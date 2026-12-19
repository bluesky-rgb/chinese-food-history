#!/usr/bin/env python3
"""第七十五次复核（畜牧·蜜蜂、兔、鹿、水牛 补证）：引进西方蜜蜂、进口兔头、关中的可持续猎鹿、沼泽型与河流型的基因组。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
A = {a["animal"]: a for a in H}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
def ms(an, t):
    for m in A[an]["milestones"]:
        if m["title"] == t: return m
    raise KeyError(t)
def add(m, *ss):
    for s in ss:
        m["src"] = [x for x in m["src"] if x.get("url") != s["url"]] + [s]

m = ms("蜜蜂", "引进西方蜜蜂")
m["text"] = "1912年安徽有人从美国带回5群意大利蜜蜂饲养，1913年福建张品南从日本引进西方蜜蜂，这是中国饲养西方蜜蜂的开端。此后天津、北京的试验农场也相继引进，民国时期从日本等地进口了约30万群意大利蜜蜂，活框蜂箱、摇蜜机等新式蜂具和养蜂书刊随之普及。西方蜜蜂产蜜多，但在它密集的地方逐渐取代了本土的中华蜜蜂。"
m["note"] = "大规模进口的年代，徐祖荫等记为1917—1931年，《中国日报》记为1928—1932年。"
add(m, S("生物多样性相关研究：引进西方蜜蜂对中华蜜蜂的危害（中蜂分布区缩小）", "https://www.sciengine.com/doi/pdf/6ADC414F13C846C983E3A889C950C3EB"))
add(m, S("China Daily：Flight of the bumblebee（天津、北京试验农场引进西方蜜蜂，从日本进口近30万群意蜂）", "https://covid-19.chinadaily.com.cn/life/2012-02/27/content_14697875.htm"))

m = ms("兔", "进口兔头")
X = "据四川农村日报2023年报道，四川人一年吃掉2亿多只兔子、3亿个兔头，本省年出栏家兔约1.7亿只仍不够，每年还要从山东、河南、河北、江苏等省购进兔肉。"
if X not in m["text"]: m["text"] = m["text"].rstrip("。") + "。" + X
add(m, S("四川农村日报：四川年消费兔2亿只、兔头3亿个（2023）", "https://cbgc.scol.com.cn/news/3943488"))

m = ms("鹿", "关中的可持续猎鹿")
X = "长江下游的浙江余姚田螺山新石器遗址也发现了类似的策略：先民专挑体型较大的个体、多猎雄鹿，既能多得肉，又能让鹿群延续，梅花鹿在那里作为主要肉食维持了近千年。"
if X not in m["text"]: m["text"] = m["text"].rstrip("。") + "。" + X
add(m, S("Zhang et al. 2022, Frontiers in Earth Science：田螺山遗址梅花鹿的可持续狩猎策略", "https://www.frontiersin.org/articles/10.3389/feart.2021.812910/full"))

m = ms("水牛", "沼泽型与河流型的基因组")
add(m, S("Luo et al. 2020, National Science Review：Understanding divergent domestication traits from the whole-genome sequencing of swamp- and river-buffalo populations", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8289072"))

P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
