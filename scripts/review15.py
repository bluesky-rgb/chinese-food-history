#!/usr/bin/env python3
"""第十五轮复查：畜牧栏剩余节点。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
NW = S("西北农林科技大学中国农业历史博物馆：牛耕", "https://ch.nwsuaf.edu.cn/gnxw/xsyjgnx/nyycgnx/334918.htm")
YAK = S("陈顺港等：青藏高原牦牛驯化的考古学与遗传学研究进展（科学通报2024）", "https://www.sciengine.com/doi/pdf/E58E86FD0DBB4E9F911019CA3622197C")
fix = {
 ("猪", "“家”字屋下有猪"): dict(src=[S("许慎《说文解字》")]),
 ("猪", "两头乌与火腿"): dict(text="金华一带用本地“两头乌”猪的后腿腌制火腿。两头乌头颈和臀尾黑、中间白，骨细皮薄、肥瘦适度；金华火腿明代列为贡品，闻名全国。",
     src=[S("中国非物质文化遗产网：火腿制作技艺（金华火腿腌制技艺）", "https://www.ihchina.cn/project_details/14654.html")]),
 ("猪", "太湖猪等地方品种形成"): dict(when="宋代起，至迟清代成型",
     text="太湖流域新石器时代已养猪，南宋初嘉兴已有人一庄养猪数百头；至迟到清代形成了以多产著称的本地猪种。二花脸、梅山、枫泾等猪1974年起统称“太湖猪”，一窝最多可达二十头，平均约十四头活仔，是世界上产仔最多的猪种之一。",
     src=[S("买购网：太湖猪的来历", "https://m.maigoo.com/citiao/277754.html"),
          S("Wikipedia：Taihu pig", "https://en.wikipedia.org/wiki/Taihu_pig")]),
 ("牛", "牦牛驯养"): dict(src=[YAK]),
 ("牛", "“牢”中养牛"): dict(src=[NW]),
 ("牛", "牦牛、黄牛、犏牛同养"): dict(
     note="另有古基因组研究显示，青藏高原黄牛与牦牛的基因交流可早到约3200年前。",
     src=[S("Science Advances 2023：邦嘎遗址的黄牛、牦牛与犏牛", "https://pure.mpg.de/pubman/item/item_3557996_2/component/file_3557997/gea0154.pdf"),
          S("新华社：青藏高原黄牛与牦牛基因交流可追溯至3200年前", "https://china.huanqiu.com/article/4R9xb1e3UKp")]),
 ("牛", "铁犁牛耕兴起"): dict(src=[NW, S("北京科技大学：铁犁铧首先出现于春秋，两汉普遍推广", "https://bkds.ustb.edu.cn/article/id/7c0892c5-db7a-470d-a91c-4cd3672a7cf8")]),
 ("牛", "牛耕推广全国"): dict(src=[S("北京科技大学：铁犁铧首先出现于春秋，两汉普遍推广", "https://bkds.ustb.edu.cn/article/id/7c0892c5-db7a-470d-a91c-4cd3672a7cf8"), NW]),
 ("牛", "一牛一犁"): dict(src=[S("新华社：魏晋时期牛耕从“二牛抬杠”到“一犁一牛”", "https://m.huanqiu.com/article/9CaKrnK3w99")]),
 ("马", "马车与厩"): dict(src=[NW]),

 ("家禽", "稻田养鸭"): dict(text="在稻田里放鸭，鸭子吃虫除草，粪便肥田。这种稻鸭共养约600年前已见于中国记载，苏南、珠三角等稻区一直延续；今天的“稻鸭共作”就是在此基础上发展起来的。",
     src=[S("National Geographic：稻鸭共养约600年前已见于中国记载", "https://www.nationalgeographic.com/culture/article/want-cleaner-rice-paddies--consider-ducks")]),
 ("鱼与水产", "捕鱼为生"): dict(text="河姆渡文化（约7000—6000年前）的先民“饭稻羹鱼”。田螺山遗址出土大量鱼骨，乌鳢等多捕自村旁湿地；更早的余姚井头山遗址（约8300—7800年前）有成筐的海贝和海鱼骨，还有木桨和芦苇编的鱼罩，是中国沿海最早的渔民。",
     src=[S("第四纪研究2021：田螺山遗址的动物资源利用", "https://html.rhhz.net/DSJYJ/20210127.htm"),
          S("新华网：走进余姚井头山遗址", "https://www.news.cn/culture/20251225/d1193960febb43a595a0956d18ba33b0/c.html")]),
}
n = 0
for a in H:
    for m in a["milestones"]:
        d = fix.get((a["animal"], m["title"]))
        if not d: continue
        d = dict(d); src = d.pop("src")
        have = {x["title"] for x in m.get("src", [])}
        m["src"] = m.get("src", []) + [x for x in src if x["title"] not in have]
        m.update(d); n += 1
P.write_text(json.dumps(H, ensure_ascii=False, indent=1), encoding="utf-8")
print("updated", n)
