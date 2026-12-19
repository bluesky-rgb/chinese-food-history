#!/usr/bin/env python3
"""第七十四次复核（畜牧·蜜蜂、驴、蚕、水牛 补证）：姜岐养蜂、给家驴寻祖、《天工开物》养蚕法传到欧洲、渭河流域的野生水牛。可重复运行。"""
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

m = ms("蜜蜂", "姜岐养蜂")
m["text"] = "东汉的姜岐在今甘肃天水收集野生蜂群，放在山中固定的地方成群饲养，是有文献记载的第一位中国养蜂人，被称为“中国养蜂鼻祖”；他还收徒传授，徒弟最多时有三百多人。这标志着人工养蜂技术的萌芽。"
add(m, S("科技日报 2024-12-13：东汉姜岐是有文献记载的“第一名中华养蜂者”", "https://digitalpaper.stdaily.com/http_www.kjrb.com/kjwzb/images/2024-12/13/03/KJWZB2024121303.pdf"))

m = ms("驴", "给家驴“寻祖”")
add(m, S("Wang et al. 2020, Nature Communications：Donkey genomes provide new insights into domestication and selection for coat color", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7723042"))

m = ms("蚕", "《天工开物》养蚕法传到欧洲")
s = m["text"]
a = "当年就有意大利文、德文译本，次年又有英文、俄文译本。"
if a in s:
    m["text"] = s.replace(a, "此后三年内陆续出了意大利文、德文、英文、俄文译本。")
add(m, S("马普科学史研究所：Western scholars’ study of science and technology of silk in China（儒莲1837年《桑蚕辑要》法译、三年内四种译本、达尔文视为权威）", "https://mpiwg-berlin.mpg.de/research/projects/western-scholars%E2%80%99-study-science-and-technology-silk-china"),
       S("Internet Archive：儒莲《Résumé des principaux traités chinois sur la culture des mûriers et l'éducation des vers à soie》（巴黎，1837）", "https://archive.org/details/rsumdesprinc1837juli"))

m = ms("水牛", "渭河流域的野生水牛")
m["text"] = "陕西渭河流域7处考古遗址出土的水牛骨骼，年代在距今8000至3600年之间。2008年发表的古DNA研究显示，这些古代水牛与现代家水牛并没有直接的祖先关系，说明中国古代曾生活着一种如今已灭绝的本土野生水牛——短角的圣水牛。它在新石器时代和青铜时代从云南到河南北部都有分布，可能一直存活到公元前1200年前后；2025年殷墟王陵区祭祀坑里还清理出圣水牛骨骼，同坑的野生动物有的挂着铜铃，研究者认为是商王园囿中饲养的。"
add(m, S("Wikipedia：Bubalus mephistopheles（圣水牛分布与灭绝年代）", "https://en.wikipedia.org/wiki/Bubalus_mephistopheles"),
       S("环球网：殷墟王陵区发现我国最早人工饲养野生动物群（含圣水牛）", "https://tech.huanqiu.com/article/4PvLaIJYQoA"))

P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
