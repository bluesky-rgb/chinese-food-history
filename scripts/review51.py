#!/usr/bin/env python3
"""为畜牧“关键技术”补出处（家禽、鱼与水产），并删改无出处的说法。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
h = json.loads(P.read_text(encoding="utf-8"))
A = {a["animal"]: a for a in h}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
def ms(animal, prefix):
    for m in A[animal]["milestones"]:
        for s in m["src"]:
            if s["title"].startswith(prefix): return s
    raise KeyError(prefix)
def tech(animal, *titles):
    for t in A[animal]["techniques"]:
        if t["title"] in titles: return t
    raise KeyError(titles)
# —— 家禽 ——
tech("家禽","人工孵化").update(text="中国很早就发展出大规模人工孵化，用炕孵、缸孵等方法控温，一处孵坊可孵数万枚蛋，温度全凭师傅的经验掌握。", src=[ms("家禽","俄克拉何马")])
tech("家禽","稻田养鸭").update(text="在稻田里放鸭，鸭子吃虫除草、粪便肥田。这种稻鸭共养约600年前已见于中国记载，苏南、珠三角等稻区一直延续，今天的“稻鸭共作”由此发展而来。", src=[ms("家禽","National Geographic")])
tech("家禽","放鸭与鸭行","放鸭与鸭鱼混养").update(title="放鸭与鸭鱼混养", text="鸭子在水多的地方格外多，中国是养鸭最多的国家之一；稻子收割后，成群的鸭子被赶到田里拾食。华东地区还形成了把养鸭和养鱼结合在一起的“鸭鱼混养”系统，是小农综合养殖的典型。", src=[S("FAO：Livestock Systems—Ducks（鸭群被运到收割后的稻田）", "https://www.fao.org/livestock-systems/global-distributions/ducks/en/"), S("FAO（缪为民）：Distribution and Characteristics of Duck-Fish Farming Systems in Eastern China（2010）", "https://www.fao.org/docrep/013/al672e/al672e00.pdf")])
tech("家禽","填鸭").update(text="出栏前把饲料团直接填进鸭子嘴里，让鸭子快速长膘、皮下脂肪均匀，烤出来皮脆肉嫩。北京鸭就是在京郊用这种方法育成的专用品种，后来远渡欧美，又以樱桃谷鸭的名字“回家”。", src=[ms("家禽","北京旅游网"), ms("家禽","中新网"), ms("家禽","中国社会科学网")])
# —— 鱼与水产 ——
tech("鱼与水产","四大家鱼混养").update(text="青鱼、草鱼、鲢鱼、鳙鱼食性和栖息习性不同：鲢、鳙滤食水中的浮游生物，草鱼吃草，青鱼栖息在水的中下层、主要吃螺蛳和蚌蚬。四种鱼放在一个塘里，能充分利用天然饵料和水域空间，因此成了中国传统的养殖鱼类。", src=[S("买购网：中国四大家鱼（食性与栖息习性不同，适合混养）", "https://www.maigoo.com/top/416998.html"), S("养殖与饲料：池塘主养鳙（鳙滤食浮游生物）", "https://chinayzsl.hzau.edu.cn/__local/2/F6/AB/EE9D05B95656AF1A31A35FF889A_C3843326_75BD9.pdf?e=..pdf")])
tech("鱼与水产","捞苗与鱼苗业")["src"] = [ms("鱼与水产","周密"), ms("鱼与水产","刘筠"), ms("鱼与水产","FAO：中国1958")]
tech("鱼与水产","桑基鱼塘").update(text="挖塘养鱼，塘泥堆在塘边作基种桑；桑叶喂蚕，蚕沙喂鱼，塘泥又肥桑，形成循环。珠三角的桑基鱼塘兴起于明初、盛于清中叶，太湖南岸的湖州也有悠久传统。", src=[ms("鱼与水产","吴建新")])
tech("鱼与水产","鸬鹚捕鱼").update(text="杜甫在夔州写下“家家养乌鬼，顿顿食黄鱼”，后人多把“乌鬼”解释为鸬鹚。渔民在鸬鹚脖子上套环，让它捉了鱼吞不下，再从它嘴里取鱼。", src=[ms("鱼与水产","杜甫")])
tech("鱼与水产","筏式养殖与稻渔共生").update(text="20世纪50年代，中国在海上用浮筏吊养海带，掀起第一次海水养殖浪潮；在稻田里同时种稻、养小龙虾的“稻虾共作”，2018年已占小龙虾养殖面积的四分之三。一块水面或田地同时产出粮食和水产。", src=[ms("鱼与水产","创新与融合"), ms("鱼与水产","现代食品科技：2018")])
P.write_text(json.dumps(h, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
