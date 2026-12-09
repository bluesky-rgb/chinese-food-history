#!/usr/bin/env python3
"""第十三轮复查：人工孵化、北京填鸭、引进西方蜜蜂。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
fix = {
 ("家禽", "人工孵化"): dict(when="战国末至秦",
     text="中国很早发展出大规模人工孵化，用炕孵、缸孵等方法控温，一处孵坊可孵数万枚蛋，温度全凭经验掌握。",
     note="西方家禽学资料常说中国“至迟在公元前246年”已有人工孵化，具体出处不明，年代仅供参考。",
     src=[S("俄克拉何马州立大学推广站：Artificial Incubation", "https://extension.okstate.edu/fact-sheets/artificial-incubation.html")]),
 ("家禽", "北京填鸭"): dict(year=1850, when="清代",
     text="北京鸭的来历有两说：一说明初随漕运从南方带来白色湖鸭，在京东潮白河一带繁殖，叫“白河蒲鸭”；一说源自潮白河畔农户驯养的“小白眼鸭”。后来在京西玉泉山一带放养。清代京郊的“鸭子房”选种育种、人工填喂，育成北京填鸭，专供烤鸭，最后十几天一天填喂四次。",
     src=[S("北京旅游网：北京鸭与填鸭", "https://www.visitbeijing.com.cn/article/47QmQqD8TlB"),
          S("中新网：全聚德与北京鸭的来历", "https://www.chinanews.com/sh/2025/09-08/10478488.shtml")]),
 ("蜜蜂", "引进西方蜜蜂"): dict(year=1912, when="1912—1913年",
     text="1912年安徽有人从美国带回5群意大利蜜蜂饲养，1913年福建张品南从日本引进西方蜜蜂，这是中国饲养西方蜜蜂的开端。1917—1931年间进口了约30万群，活框蜂箱、摇蜜机等新式蜂具也随之普及。",
     src=[S("徐祖荫等：中国养蜂的历史（玉川大学，1994）", "https://tamagawa.repo.nii.ac.jp/record/995/files/15-1_1994_025-028_Xu.pdf")]),

 ("猪", "猪圈与厕所相连"): dict(src=[S("氾胜之《氾胜之书》")]),
 ("猪", "《齐民要术》养猪篇"): dict(src=[S("贾思勰《齐民要术》卷六")]),
 ("猪", "猪肉走进寻常百姓家"): dict(src=[S("苏轼《猪肉颂》")]),
 ("牛", "曲辕犁"): dict(src=[S("陆龟蒙《耒耜经》")]),
 ("羊", "少牢用羊"): dict(src=[S("《仪礼·少牢馈食礼》")]),
 ("羊", "御厨止用羊肉"): dict(src=[S("《续资治通鉴长编》（吕大防语）")]),
 ("羊", "胡羊南迁成湖羊"): dict(src=[S("《嘉泰吴兴志》")]),
 ("马", "监牧养马"): dict(src=[S("《新唐书·兵志》")]),
 ("马", "《司牧安骥集》"): dict(src=[S("李石《司牧安骥集》")]),
 ("马", "茶马互市"): dict(src=[S("《宋史·食货志》")]),
 ("鱼与水产", "范蠡《养鱼经》"): dict(src=[S("贾思勰《齐民要术》卷六引《陶朱公养鱼经》")]),
 ("鱼与水产", "捞苗养家鱼"): dict(src=[S("周密《癸辛杂识》")]),
 ("蜜蜂", "养蜂见于记载"): dict(src=[S("张华《博物志》"), S("皇甫谧《高士传》")]),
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
    a["milestones"].sort(key=lambda m: m["year"])
P.write_text(json.dumps(H, ensure_ascii=False, indent=1), encoding="utf-8")
print("updated", n)
