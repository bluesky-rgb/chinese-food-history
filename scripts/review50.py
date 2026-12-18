#!/usr/bin/env python3
"""为畜牧“关键技术”补出处（羊、马），并删改无出处的说法。可重复运行。"""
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
def tech(animal, title):
    for t in A[animal]["techniques"]:
        if t["title"] == title: return t
    raise KeyError(title)
# —— 羊 ——
tech("羊","草原放牧").update(text="绵羊、山羊作为畜牧经济的一部分从西亚经西北传入，在北方草原逐水草放牧，羊成为游牧民族的主要牲畜，宋代时“西北品味，止以羊为贵”。近年为遏制草原退化，国家实施“退牧还草”，部分草场围栏休牧或禁牧，牧民转向圈舍饲养。", src=[ms("羊","贵阳日报"), S("杭州网：湖羊，一只从北方来到江南的绵羊", "https://hznews.hangzhou.com.cn/content/2025-07/28/content_9048608.htm"), ms("羊","中外对话")])
tech("羊","南方舍饲").update(text="太湖南部一带的自然环境并不适合放牧绵羊，湖羊只能圈养；饲养的主要目的是贩卖小羊，费孝通1939年的《江村经济》对此有专门记述。湖州历来有“种桑养蚕，枯桑叶喂羊，养羊积肥增粮”的传统，桑叶喂羊、羊粪肥田，与蚕桑业互相支撑。", src=[S("菅丰著、陆薇薇译：费孝通眼中的羊——印刻在家畜体内的江南农业发展史", "https://www.ioc.u-tokyo.ac.jp/~suga/papers/Yutaka_Suga_2019_%e8%8f%85%e4%b8%b0_%e8%b4%b9%e5%ad%9d%e9%80%9a%e7%9c%bc%e4%b8%ad%e7%9a%84%e7%be%8a.pdf"), S("养殖与饲料（2016年第8期）：湖州规模羊场引种杂交桑试验（“枯桑叶喂羊，养羊积肥增粮”）", "https://chinayzsl.hzau.edu.cn/__local/D/B5/D2/E4ACDB1AF288C47AC6532371A15_F92F8756_AB5F1.pdf?e=..pdf")])
tech("羊","多胎选育").update(text="湖羊以一胎多羔著称。对两万多只绵羊的检测显示，湖羊群体中多羔主效基因FecB的有利等位基因频率超过0.90，在各群体中最高；用湖羊作母本与杜泊羊等杂交，或把湖羊的多胎基因导入新疆哈萨克羊等本地品种，可以提高产羔数，鲁中肉羊等新品种也是利用湖羊培育的。", src=[S("国家科技图书文献中心：不同绵羊群体多羔主效基因FecB的检测（2024）", "https://search.napstic.cn/literature/periodical/010zgcsdw202402007"), S("黑龙江畜牧兽医（2017）：湖羊多胎基因导入对新疆湖哈杂交羊的影响", "https://aminer.org/pub/604b44ed6f90b7f6caff5a30")])
# —— 马 ——
tech("马","厩养")["src"] = [ms("马","西北农林科技大学")]
tech("马","苜蓿饲马").update(text="汉武帝求大宛良马，汉使把苜蓿和葡萄的种子带回来，种在离宫旁，苜蓿成了喂马的重要饲料。", src=[ms("马","《汉书")])
tech("马","官营牧监").update(text="唐朝在陇右等地设立监牧，由官府大规模养马，唐初马政尤为兴盛。", src=[ms("马","《新唐书")])
tech("马","以茶换马")["src"] = [ms("马","《宋史")]
tech("马","中兽医").update(text="唐代李石编撰的《司牧安骥集》是现存最早的马医专书；明代喻仁、喻杰兄弟编成《元亨疗马集》，附《疗牛集》，配图112幅，是中兽医最有影响的著作之一，汇集了相马和诊治马牛疾病的经验。", src=[ms("马","李石"), ms("马","喻仁")])
P.write_text(json.dumps(h, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
