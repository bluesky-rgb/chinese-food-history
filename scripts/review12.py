#!/usr/bin/env python3
"""第十二轮复查：畜牧与养殖的发展节点。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
NBS = S("国家统计局 魏锋华：2025年农业经济形势稳中向好", "https://www.stats.gov.cn/sj/sjjd/202601/t20260119_1962332.html")
ZOO = S("贵阳日报：中国动物资源标本库（南庄头家犬、喇家绵羊、山台寺黄牛）", "https://rb.gywb.cn/epaper/gyrb/res/2026-01/29/A08/gyrbgyrb20260129A08.pdf")
fix = {
 ("猪", "贾湖驯化家猪"): dict(src=[S("科技日报：袁靖、罗运兵确认中国最早家猪出自贾湖", "https://cssn.cn/kgxc/kgxc_kgsb/202207/t20220728_5431285.shtml")]),
 ("猪", "南北普遍养猪"): dict(src=[S("科技日报：袁靖、罗运兵确认中国最早家猪出自贾湖", "https://cssn.cn/kgxc/kgxc_kgsb/202207/t20220728_5431285.shtml")]),
 ("猪", "出现猪圈"): dict(src=[S("科技日报：5000年前已有猪圈", "https://cssn.cn/kgxc/kgxc_kgsb/202207/t20220728_5431285.shtml")]),
 ("猪", "梅山猪出口美国"): dict(text="美国农业部与伊利诺伊大学、艾奥瓦州立大学合作，从中国引进梅山猪、枫泾猪、民猪共144头，其中梅山猪99头，用于繁殖力研究。",
     src=[S("俄克拉何马州立大学家畜品种库：Meishan", "https://breeds.okstate.edu/swine/meishan-swine.html")]),
 ("猪", "年出栏约7.2亿头"): dict(src=[NBS]),
 ("牛", "黄牛传入"): dict(src=[ZOO]),
 ("牛", "从耕牛到肉牛奶牛"): dict(src=[NBS]),
 ("羊", "绵羊、山羊传入"): dict(src=[ZOO]),
 ("羊", "年出栏约3亿只"): dict(src=[NBS]),
 ("马", "马经草原传入"): dict(text="中亚波泰人约5500年前驯养过马，但那批马不是今天家马的祖先。古DNA研究表明，现代家马约4200年前起源于今俄罗斯南部伏尔加河—顿河一带的草原，随后迅速扩散到欧亚各地，约4000年前传入中国北方。",
     src=[S("关键评论网：家马起源于约4200年前的黑海—里海草原（Nature 2021）", "https://www.thenewslens.com/article/159174"),
          S("Science News：马可能被驯化过两次，只有一次延续下来", "https://www.sciencenews.org/article/horses-domesticated-mobility-timing")]),
 ("马", "天马与苜蓿"): dict(src=[S("《汉书·西域传》")]),
 ("马", "《元亨疗马集》"): dict(src=[S("喻仁、喻杰《元亨疗马集》")]),
 ("家禽", "田螺山驯雁为鹅"): dict(src=[S("Eda et al. 2022，PNAS：田螺山遗址7000年前已驯化鹅", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8944903")]),
 ("家禽", "殷墟家鸡"): dict(src=[S("Peters et al. 2022，PNAS：家鸡的起源与传播", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9214543")]),
 ("家禽", "舒凫与舒雁"): dict(src=[S("《尔雅·释鸟》")]),
 ("家禽", "年出栏183亿只"): dict(src=[NBS]),
 ("鱼与水产", "小龙虾来到中国"): dict(src=[S("现代食品科技：小龙虾20世纪30年代进入我国", "https://xdspkj.ijournals.cn/xdspkj/article/pdf/20200341")]),
 ("鱼与水产", "海带全人工养殖"): dict(src=[S("创新与融合：20世纪50年代中国海带养殖技术体系的建立", "https://search.napstic.cn/literature/periodical/010gjny202402001")]),
 ("鱼与水产", "对虾养殖热潮与病害"): dict(src=[S("刘瑞玉等：我国对虾养殖的现状、研究进展与存在的若干问题", "https://core.ac.uk/download/71567278.pdf")]),
 ("鱼与水产", "稻虾共作"): dict(src=[S("现代食品科技：2018年稻虾综合种养占小龙虾养殖面积75.1%", "https://xdspkj.ijournals.cn/xdspkj/article/pdf/20200341")]),
 ("蜜蜂", "姜岐养蜂"): dict(src=[S("皇甫谧《高士传》")]),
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
print("updated", n, "of", len(fix))
