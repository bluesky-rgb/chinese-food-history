#!/usr/bin/env python3
"""第五十九次复核（畜牧·当代育种）：牛补“中国荷斯坦牛”，家禽补“国产白羽肉鸡”。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
A = {a["animal"]: a for a in H}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
add = {
 "牛": [dict(year=1985, when="1985年作为品种审定命名，1992年改称“中国荷斯坦牛”", title="中国荷斯坦牛", place="北京（京郊奶牛场）", lng=116.40, lat=39.90,
   text="中国的主力奶牛是用进口的黑白花奶牛与本地牛杂交、长期选育而成的：体型大的一类主要来自美国、加拿大的荷斯坦牛，中型的来自日本、德国的黑白花牛，小型的是荷兰弗里斯兰公牛的后代，后来各类混杂，已分不清具体祖先。1979年农业部成立中国黑白花奶牛育种协作组，1983年建立良种登记簿，1985年这一品种通过审定，命名为“中国黑白花奶牛”，1992年改称“中国荷斯坦牛”。1982年估计27万头成年母牛平均每个泌乳期产奶4461公斤；1970年北京东郊农场一头母牛创下305天产奶16090公斤的纪录。到2011年，这一品种约占全国奶牛的八成，约1150万头。",
   src=[S("Wikipedia：Chinese Black and White（1979年育种协作组、1983年登记簿、1985年命名、1992年改称中国荷斯坦牛、2011年约占八成）", "https://en.wikipedia.org/wiki/Chinese_Black_and_White"), S("俄克拉何马州立大学家畜品种库：Chinese Black-and-White Cattle（大中小三型来源、产奶纪录）", "https://breeds.okstate.edu/cattle/chinese-black-and-white-cattle"), S("FAO：中国奶牛育种组织与1979年以来乳业发展", "https://www.fao.org/4/v0600t/v0600T07.htm")])],
 "家禽": [dict(year=2021, when="2021年12月三个国产白羽肉鸡品种通过国家审定", title="国产白羽肉鸡", place="福建光泽（“圣泽901”育种基地）", lng=117.34, lat=27.54,
   text="快餐店的炸鸡、超市的鸡胸鸡腿，大多来自生长快、料肉比低的白羽肉鸡，它占我国鸡肉产量的七成以上，年出栏约50亿只。但从2004年起，我国白羽肉鸡种源100%依赖进口，国际上两家育种公司占据全球九成以上的市场。2011年广东新广率先启动国产白羽肉鸡育种，其他企业和科研单位也陆续投入：福建圣农在武夷山区光泽县建全封闭核心育种场，2019年育成我国首个四系配套系“圣泽901”；中国农业科学院与广东新广等联合育成“广明2号”。2021年12月，“圣泽901”“广明2号”“沃德188”三个品种通过国家审定，结束了种源全部依赖进口的局面。2022年6月首批“圣泽901”父母代种鸡供应市场，此后国产种蛋、种鸡陆续出口巴基斯坦、中东等地；到2025年，国产种源在国内的市场占有率达到31%。",
   src=[S("人民日报：白羽肉鸡育种攻关记（2026年4月24日；占鸡肉产量七成以上、2025年国产种源占31%）", "https://paper.people.com.cn/rmrb/pc/content/202604/24/content_30152972.html"), S("人民日报客户端：圣泽901四系配套、2022年6月首批父母代供应、2024年出口", "https://www.peopleapp.com/column/30051979977-500007459433"), S("人民政协网：白羽肉鸡“国产化”（2004年起100%依赖进口、2021年12月3日公布三品种）", "https://www.rmzxw.com.cn/c/2021-12-09/3001351.shtml"), S("人民网：自主培育白羽肉鸡品种通过审定（年出栏50亿只）", "https://finance.people.com.cn/BIG5/n1/2021/1206/c1004-32300568.html"), S("界面新闻：白羽肉鸡种业（两家国际育种公司占全球九成以上）", "https://www.jiemian.com/article/7012780.html"), S("新华网：从0到25%的坚持（2011年新广启动育种）", "https://www.xinhuanet.com/20240607/4368e3b7f8804d02aae922fc2d5f131c/c.html")])],
}
for k, ms in add.items():
    have = {m["title"] for m in A[k]["milestones"]}
    for m in ms:
        if m["title"] not in have:
            A[k]["milestones"].append(m)
    A[k]["milestones"].sort(key=lambda m: m["year"])
P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
