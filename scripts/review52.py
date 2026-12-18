#!/usr/bin/env python3
"""为畜牧“关键技术”补出处（蜜蜂、驴、骆驼、蚕、兔），并删改无出处的说法。可重复运行。"""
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
    raise KeyError((animal, prefix))
def tech(animal, *titles):
    for t in A[animal]["techniques"]:
        if t["title"] in titles: return t
    raise KeyError(titles)
CD = S("China Daily：To bee, or not to bee（密云山区的核桃树干蜂桶与意蜂带来的囊状幼虫病）", "https://covid-19.chinadaily.com.cn/life/2012-02/27/content_14697943.htm")
# —— 蜜蜂 ——
tech("蜜蜂","收捕野蜂").update(text="早期养蜂就是把野生蜂群收来集中饲养：东汉姜岐在今甘肃天水收集野蜂饲养，西晋文献最早记录了养蜂方法。这种饲养本土中华蜜蜂的老办法在山区一直延续，北京密云山里至今还有人把中蜂养在掏空的核桃树干做成的蜂桶里。", src=[ms("蜜蜂","皇甫谧"), ms("蜜蜂","张华"), CD])
tech("蜜蜂","活框蜂箱与摇蜜机","活框蜂箱").update(title="活框蜂箱", text="1912年前后，中国开始从美国、日本引进西方蜜蜂饲养。西方蜜蜂一般养在可以抽出巢框的活框蜂箱里，与中蜂传统的树干、木桶蜂巢不同。", src=[ms("蜜蜂","徐祖荫"), CD])
tech("蜜蜂","中蜂与意蜂").update(text="19世纪末以后，意大利蜂、喀尼阿兰蜂、高加索蜂等西方蜜蜂陆续引进中国。它们和本土中蜂争夺蜜源，还传播了会让中蜂幼虫大批死亡的囊状幼虫病；研究估计，中蜂的分布区缩小了七成以上，种群数量减少了八成左右。调查也发现，中蜂越冬蜂群的损失率明显高于西方蜜蜂。", src=[S("SciEngine：西方蜜蜂引进对中蜂的竞争与生态危害（中蜂分布区缩小75%以上）", "https://www.sciengine.com/doi/pdf/6ADC414F13C846C983E3A889C950C3EB"), CD, S("SCMP：Why China's Asian honeybees are losing out to their Western rivals", "https://www.scmp.com/news/china/society/article/2083725/why-chinas-asian-honeybees-are-losing-out-their-western"), S("Insects 2023：Honey Bee Colony Losses in Winter in China (2009–2021)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10299515")])
tech("蜜蜂","转地放蜂与授粉","转地放蜂").update(title="转地放蜂", text="养意蜂的蜂农常追着花期长途转场，例如20世纪70年代末浙江的意蜂蜂农就到北京密云采荆条蜜。2009—2021年对全国约174万群蜂的调查显示，是否转地放蜂是影响越冬蜂群损失的重要因素之一。", src=[CD, S("Insects 2023：Honey Bee Colony Losses in Winter in China (2009–2021)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10299515")])
# —— 驴 ——
tech("驴","驴马杂交得骡")["src"] = [ms("驴","中原文化研究"), ms("驴","Han et al.")]
tech("驴","拉磨、驮运与耕地").update(text="驴体小、吃得粗，过去北方乡村常用驴拉磨、驮运、耕地。农业机械化以后，驴失去了役用价值，加上繁殖慢、饲养成本高，存栏量从1996年的944万头一路下滑。", src=[ms("驴","前瞻产业研究院：阿胶行业")])
tech("驴","驴皮熬胶").update(text="驴皮经浸泡去毛、长时间熬煮浓缩成胶块，就是阿胶，因产于山东东阿得名。早期阿胶多用牛皮等多种兽皮，唐代《新修本草》写的还是“煮牛皮作之”；唐宋以后驴皮逐渐居于主导，《本草纲目》说“后世乃贵驴皮”。", src=[ms("驴","科学出版社"), ms("驴","中国数字时代"), ms("驴","神农Alpha")])
# —— 骆驼 ——
MDPI = ms("骆驼","Animals 2026")
tech("骆驼","驼队与驼具").update(title="驮运", text="考古发现，新疆巴里坤石人子沟和汉代石城子遗址出土的骆驼椎骨上都有长期负重造成的病变，说明那时骆驼已被大量用于驮运。北朝隋唐的壁画和墓葬里，骆驼峰间常驮着丝束和货袋，成了丝绸之路的标志。", src=[MDPI, ms("骆驼","人民日报")])
tech("骆驼","驼毛纺织")["src"] = [MDPI]
tech("骆驼","挤驼奶")["src"] = [ms("骆驼","智研咨询"), ms("骆驼","新华网"), MDPI]
# —— 蚕 ——
tech("蚕","桑基鱼塘")["src"] = [ms("蚕","Max Planck"), ms("蚕","清华大学")]
tech("蚕","选种与防病")["src"] = [ms("蚕","豆瓣")]
tech("蚕","蚕蛹入馔").update(text="缫丝剩下的蚕蛹是很好的蛋白质来源：家蚕蛹的蛋白质占干重的49%—54%，含18种氨基酸，必需氨基酸的比例符合联合国粮农组织和世界卫生组织推荐的模式。中国人吃蚕蛹已有两千多年，可炒、可凉拌，也用来提取蛋白、做饲料。但蚕蛹会引起部分人过敏，其中的几丁质酶是已知的致敏物之一，吃前要注意。", src=[S("现代食品科技（2023）：蚕蛹蛋白及其水解肽（蛋白占干重49%—54%、过敏风险）", "https://xdspkj.ijournals.cn/xdspkj/article/pdf/20231141"), S("Encyclopedia：Silkworm Pupae as Food（中国食用蚕蛹两千多年）", "https://encyclopedia.pub/entry/history/compare_revision/56981/-1"), S("全国团体标准信息平台：食用鲜茧缫丝蚕蛹加工技术规程（编制说明）", "https://www.ttbz.org.cn/upload/file/20250429/6388153775547305755366581.doc"), S("现代食品科技（2016）：家蚕蛹几丁质酶变应原研究", "https://xdspkj.ijournals.cn/xdspkj/article/pdf/20161113")])
# —— 兔 ——
tech("兔","笼养与控温").update(text="家兔被毛浓密、汗腺少，对温度很敏感，最适宜的环境温度是15—25℃，超过30℃就会出现热应激，增重变慢、死亡率上升、繁殖受影响。现代兔场用环境控制的兔舍降温：一项试验中，环控大棚兔舍和欧式兔舍的夏季舍温比开放式兔舍低约4℃，商品兔出栏提前14天。", src=[S("Frontiers in Veterinary Science 2022：家兔热应激（适宜温度15—25℃）", "https://www.frontiersin.org/journals/veterinary-science/articles/10.3389/fvets.2022.906084/pdf"), S("养殖与饲料（2017）：家兔夏季热应激的防治", "https://chinayzsl.hzau.edu.cn/__local/2/A2/44/B65706A65A91400D35ECB0B2D6E_7B7EA750_76ACA.pdf?e=..pdf"), S("国家科技图书文献中心：新型环控大棚兔舍夏季降温效果", "https://search.napstic.cn/literature/periodical/010jcst202406012")])
tech("兔","配套系育种")["src"] = [ms("兔","川观新闻"), ms("兔","中国牧业网")]
tech("兔","皮、毛、肉兼用").update(text="家兔不只用来吃肉：獭兔以兔皮为主，长毛兔以兔毛为主。1980年代初兔毛和兔皮在国际市场走俏，陕西延安等地农民靠养獭兔致富；后来国际兔皮市场疲软，大量獭兔“外销转内销”，被端上了四川人的餐桌。", src=[ms("兔","CBNData")])
P.write_text(json.dumps(h, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
missing = [(a["animal"], t["title"]) for a in h for t in a["techniques"] if not t.get("src")]
print("ok; 仍缺出处：", missing)
