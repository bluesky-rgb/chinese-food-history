#!/usr/bin/env python3
"""第七十一次复核（畜牧·羊、马 补证）：少牢用羊、天马与苜蓿、茶马互市。可重复运行。"""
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
m = ms("羊", "少牢用羊")
m["text"] = "周代祭祀用牲分等级：牛、羊、猪三牲齐备叫“太牢”，只用羊和猪叫“少牢”。《仪礼》末尾的《特牲馈食礼》《少牢馈食礼》《有司彻》三篇，就是士和大夫祭祀祖先的仪式手册。羊也进入了许多褒义字：《说文解字》说“美，甘也。从羊，从大。羊在六畜，主给膳也。美与善同意”，“善”“祥”“义”等字也都以羊构形；甲骨文的“羞”字画的是手捧羊，本义是进献的美食（后来写作“馐”）。"
m["note"] = "“羊大为美”是《说文》以来的传统解释；也有学者根据甲骨文、金文字形认为“美”像人头戴羊角或羽毛饰物，即“羊人为美”，两说并存。"
m["src"] = [S("《仪礼·少牢馈食礼》"), S("东京大学：池泽优《〈仪礼〉少牢馈食的祖先祭祀》", "https://repository.dl.itc.u-tokyo.ac.jp/record/51127/files/rel035001.pdf"), S("汉典：牢（太牢、少牢）", "https://www.zdic.net/hans/牢"), S("儒家网：黄玉顺《由善而美——汉字“美”的字源学考察》（《说文》原文与“羊人为美”之争）", "https://www.rujiazg.com/article/24419"), S("关键评论网：跟羊有关的文字（甲骨文“羞”手捧羊）", "https://www.thenewslens.com/article/13232")]
m = ms("马", "天马与苜蓿")
m["text"] = "汉武帝为得大宛良马（汗血马）发兵西征，得马后命名为“天马”。《史记·大宛列传》记大宛“马嗜苜蓿。汉使取其实来，于是天子始种苜蓿、蒲陶肥饶地。及天马多，外国使来众，则离宫别观旁尽种蒲陶、苜蓿极望”；《汉书·西域传》也说“汉使采蒲陶、目宿种归”。可见引种苜蓿首先是为了喂养天马。苜蓿原产伊朗高原一带，先在皇家苑囿试种，后来推广到宁夏、甘肃一带的农牧交错区，成为汉唐马政的重要保障，被称为“牧草之王”，也可以当蔬菜和肥田的轮作作物。"
m["src"] = [S("《汉书·西域传》"), S("澎湃新闻：牧草之王苜蓿的江南驯化史（《史记·大宛列传》原文、“苜蓿随天马”）", "https://m.thepaper.cn/newsDetail_forward_30762732"), S("新湖南（湖南日报）：历史上引入中国的农作物（苜蓿原产伊朗高原、成为汉唐马政保障）", "https://m.voc.com.cn/xhn/news/202504/28316372.html"), S("中国哲学书电子化计划：《汉书·西域传上》", "https://ctext.org/han-shu/xi-yu-zhuan-shang/zh")]
m = ms("马", "茶马互市")
m["text"] = "唐代已有与回纥等边疆民族以茶易马的交易。北宋战马紧缺，在成都、秦州（今甘肃天水）分设榷茶司和买马司，熙宁七年（1074）设茶马司，专管以川茶换取西北、西南各族的马匹。元代一度废止，明代恢复并强化，把茶马贸易作为治理西北边疆的重要手段：洪武年间上等马一匹最多换茶一百二十斤，万历年间定为上等马一匹换茶三十篦、中等二十篦、下等十五篦。清代管理逐渐松弛，雍正十三年（1735）官营茶马交易终止。茶也由此成为藏区和西北牧区离不开的日常饮品，四川雅安、云南普洱一带出发的“茶马古道”就是这项贸易留下的道路。"
m["src"] = [S("《宋史·食货志》"), S("中国茶叶加工（SciOpen）：历代茶法综述（熙宁七年即1074年设茶马司）", "https://www.sciopen.com/local/article_pdf/10.15905/j.zgcyjg.2095-0306.2026.01.03.pdf"), S("凤凰网历史：茶马古道（成都、秦州置榷茶和买马司，明代马茶比价，雍正十三年终止）", "https://news.ifeng.com/history/special/chaye/200912/1218_8989_1479848_1.shtml"), S("京都大学：谷光隆《明代茶马贸易的研究》（《史林》）", "https://repository.kulib.kyoto-u.ac.jp/dspace/bitstream/2433/249902/1/shirin_049_6_861.pdf")]
P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
