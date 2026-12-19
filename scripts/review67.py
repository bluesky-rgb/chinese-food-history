#!/usr/bin/env python3
"""第六十七次复核（畜牧·猪 早期节点补证）：家字、猪圈与厕所、《齐民要术》、猪肉走进寻常百姓家。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
A = {a["animal"]: a for a in H}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
def ms(t):
    for m in A["猪"]["milestones"]:
        if m["title"] == t: return m
    raise KeyError(t)
m = ms("“家”字屋下有猪")
m["text"] = "甲骨文“家”字上面是表示房屋的“宀”，下面是“豕”（猪）的侧面象形，意思是屋里养着猪。商代甲骨文有两种写法：一种画的是带雄性生殖器的公猪，即“豭”的象形；一种不强调性别，周代金文以后主要沿用后者，演变成今天的“家”。《说文解字》解释：“家，居也。从宀，豭省声。”屋下有猪成了“家”，说明养猪已是定居农耕生活的一部分。"
m["src"] = [S("许慎《说文解字》"), S("汉典：细说汉字·家（张玉金：甲骨文两种写法、豭省声）", "https://www.zdic.net/ts/han/2017/03/165.html"), S("台北故宫《故宫文物月刊》：以猪成家——谈家字及其相关字义的演变", "https://www.npm.edu.tw/NewChineseArtDownload.ashx?bid=3981")]
m = ms("猪圈与厕所相连")
m["text"] = "汉墓里常见陶制猪圈模型，西汉时北方陶工就常做猪圈明器，东汉时各种畜栏更普遍；不少模型把猪圈和一两间厕所连在一起，圈里有母猪、小猪，旁边还有鸡和狗。日本学者西谷大研究认为，这种“猪圈厕所”形成于战国时期的黄河中下游，用人粪喂猪既省饲料，又便于在屋旁圈养；把圈肥大量施到田里的做法，大约在东汉中期以后才普遍起来，并随北方农耕方式传到长江流域和岭南。西汉农学家氾胜之重视“美粪”，即混合猪粪尿、人粪尿、草叶和圈土发酵而成的肥料。养猪、积肥、种田由此连成一个循环。"
m["src"] = [S("氾胜之《氾胜之书》"), S("日本国立历史民俗博物馆研究报告第90集：西谷大《豚便所——饲养形态所见猪文化的特质》（2001）", "https://rekihaku.repo.nii.ac.jp/record/996/files/kenkyuhokoku_090_03.pdf"), S("密歇根大学艺术博物馆：Model of a pigpen（西汉北方陶工常做猪圈明器）", "https://umma.umich.edu/objects/model-of-a-pigpen-1990-1-214"), S("明尼阿波利斯艺术博物馆：Funerary model of a pig sty（猪圈连着两间厕所）", "https://www.visualartsdb.com/artwork/mia-4793-funerary-model-of-a-pig-sty"), S("今日头条（文博日历）：汉代陶厕与氾胜之“美粪”", "https://www.toutiao.com/zixun/7531520066668611635")]
m = ms("《齐民要术》养猪篇")
m["src"] = [S("贾思勰《齐民要术》卷六"), S("维基文库：《齐民要术》", "https://zh.wikisource.org/zh-hans/%E9%BD%8A%E6%B0%91%E8%A6%81%E8%A1%93"), S("Cambridge University Press：Where Did the Animals Go?（《齐民要术》是唯一为每种家畜设专章详述的农书）", "https://www.cambridge.org/core/services/aop-cambridge-core/content/view/E281204414087F0A9ACCDDCEF5358C08/9781108428156c6_118-138.pdf/where-did-the-animals-go.pdf")]
m["text"] = "北魏贾思勰把猪、牛、马、羊、鸡、鸭、鹅、鱼分章讲解选种、饲养和治病。研究者指出，在中国古代农书里，《齐民要术》几乎是唯一把家畜当作农牧结合体系的核心、为每种常见家畜都写了详细专章的一部；后来的农书除了蚕以外，对家畜大多一笔带过。"
m = ms("猪肉走进寻常百姓家")
m["text"] = "宋代宫廷仍以羊肉为尊，宋神宗时御厨一年用的猪肉只有四千一百多斤；医书从陶弘景到李时珍也都说猪肉吃多了“弱筋骨、虚肥人”。但民间猪肉便宜，士大夫里也有爱吃的人。1080年苏轼因乌台诗案被贬黄州，相传写下《猪肉颂》：“净洗铛，少着水，柴头罨烟焰不起。待他自熟莫催他，火候足时他自美。黄州好猪肉，价贱如泥土。贵者不肯吃，贫者不解煮……”慢火少水炖猪肉的做法，被看作“东坡肉”的源头。"
m["note"] = "有论者指出《猪肉颂》不见于早期苏轼诗集，可能是后人伪托；宫廷猪肉用量的具体数字依二手材料转引。"
m["src"] = [S("苏轼《猪肉颂》"), S("澎湃新闻：郑培凯《苏轼吃素不杀生？》（1080年贬黄州与《猪肉颂》）", "https://m.thepaper.cn/newsDetail_forward_17678408"), S("中时新闻网：东坡肉与宋代猪肉（宋神宗时宫廷年耗猪肉四千一百余斤、时人更重羊肉）", "https://www.chinatimes.com/cn/newspapers/20260501000660-260115"), S("中国数字时代（转载）：《猪肉颂》来历可疑之说", "https://chinadigitaltimes.net/chinese/?p=186911")]
P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
