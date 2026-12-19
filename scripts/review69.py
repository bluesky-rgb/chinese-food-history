#!/usr/bin/env python3
"""第六十九次复核（畜牧·牛 早期节点补证）：黄牛传入、“牢”中养牛、曲辕犁。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
A = {a["animal"]: a for a in H}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
def ms(t):
    for m in A["牛"]["milestones"]:
        if m["title"] == t: return m
    raise KeyError(t)
m = ms("黄牛传入")
m["text"] = "与本土驯化的狗和猪不同，黄牛（普通牛）是作为畜牧经济的一部分从西方传入中国的。河南山台寺遗址有距今约4500年、中原最早的家养黄牛。动物考古学者综述认为，没有确切证据表明公元前3600年以前中国已有家牛，它们很可能在新石器时代晚期经由连接中亚的交流路线传入。2026年发表的古基因组研究显示，青藏高原东部卡若遗址的黄牛距今约4000年，是高原最早的家养黄牛；除了“从高原东北部传入”的路线，还有一条不晚于3200年前经新疆南部进入西藏西部的路线，黄牛与牦牛的基因交流也可追溯到3200年前。"
m["src"] = [S("贵阳日报：中国动物资源标本库（南庄头家犬、喇家绵羊、山台寺黄牛）", "https://rb.gywb.cn/epaper/gyrb/res/2026-01/29/A08/gyrbgyrb20260129A08.pdf"), S("袁靖：A Zooarchaeological Study on the Origins of Animal Domestication in Ancient China（《中国科技史杂志》英文版，2021）", "https://www.sciengine.com/doi/pdfView/F2CD949D48AB4536AB444FE27E852887"), S("CORE：中国家牛起源的动物考古与遗传学综述（公元前3600年前无确证、晚期新石器时代经中亚传入）", "https://core.ac.uk/download/286029827.pdf"), S("新华网：我国科研人员发现青藏高原黄牛与牦牛基因交流证据（2026年4月）", "https://www.news.cn/20260414/705079dd573140af86a9231b23eea085/c.html")]
m = ms("“牢”中养牛")
m["text"] = "甲骨文的“牢”字，里面是“牛”，外面像关养牲畜的栏圈，本义就是养牛马的圈。《说文解字》解释：“牢，闲，养牛马圈也。”《诗经·大雅·公刘》有“执豕于牢”，可见猪羊的圈也叫牢；甲骨文里还有“厩”等字。祭祀时，牛、羊、猪三牲齐备叫“太牢”，只有羊、猪叫“少牢”，“牢”又成了祭祀用牲的计量单位。“亡羊补牢”的牢，说的也是这种畜圈。"
m["src"] = [S("西北农林科技大学中国农业历史博物馆：牛耕", "https://ch.nwsuaf.edu.cn/gnxw/xsyjgnx/nyycgnx/334918.htm"), S("汉典：牢（甲骨文字形、《说文》“闲养牛马圈也”、太牢少牢）", "https://www.zdic.net/hans/牢")]
m = ms("曲辕犁")
m["text"] = "早期的耕犁是直辕犁，回转不便、起土费力。唐代出现了曲辕犁（又称江东犁）：犁辕由直变弯，并增加了犁壁（翻土）、犁评（调节耕深）和可以转动的犁盘（连接牛轭），轻巧柔便，便于回旋和深耕。约880年，陆龟蒙在《耒耜经》里逐一记下这种犁各个部件的名称和尺寸，详细到可以照着复原，后世农书讲犁大多沿用他的描述。曲辕犁一直沿用到清代，雍正时的《耕织图》里农夫扶的还是这种犁，被看作中国古代耕犁走向成熟的标志。"
m["src"] = [S("陆龟蒙《耒耜经》"), S("Wikipedia：The Classic of the Plough（约880年、各部件名称尺寸可供复原）", "https://en.wikipedia.org/wiki/The_Classic_of_the_Plough"), S("光明网：《胤禛耕织图》里的古代农业智慧（曲辕、犁壁、犁评、犁盘）", "https://m.gmw.cn/toutiao/2021-04/16/content_34768681.htm"), S("中国科学技术馆：耕犁（唐代出现曲辕犁）", "https://www.cdstm.cn/theme/nytd/nyjx/201702/t20170215_462023.html"), S("海德堡大学图书馆：Bray《The Plough in China》（《耒耜经》英译）", "https://digi.ub.uni-heidelberg.de/diglit/tools_tillage1976_1979/0245/text_ocr")]
P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
