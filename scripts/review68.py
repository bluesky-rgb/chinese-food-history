#!/usr/bin/env python3
"""第六十八次复核（畜牧·猪 其余节点补证）：贾湖、南北养猪、猪圈、梅山猪、非洲猪瘟。可重复运行。"""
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
TP = S("澎湃新闻（科技日报）：9000年来人类如何“与猪同行”", "https://www.thepaper.cn/newsDetail_forward_5410179")
m = ms("贾湖驯化家猪")
m["text"] = "袁靖、罗运兵等综合骨骼形态测量、病理、年龄结构、食性和古DNA等多种证据，确认中国最早的家猪出自河南舞阳贾湖遗址，距今约9000年，与土耳其卡耀努等遗址的西亚最早家猪年代相近。贾湖的猪下颌出现齿列扭曲不齐，这是驯化早期头骨变短而牙齿尚未相应变小造成的典型特征。袁靖认为贾湖的猪已具备明显的家猪特征，说明驯化已进行了一段时间，更早的源头仍有待发现。中国是欧亚大陆家猪的6个独立起源中心之一，与黄牛、绵羊、山羊、马、鸡等外来家畜不同，猪是由本地野猪驯化而来的。"
m["src"] = [S("科技日报（中国社会科学网）：袁靖、罗运兵确认中国最早家猪出自贾湖", "https://cssn.cn/kgxc/kgxc_kgsb/202207/t20220728_5431285.shtml"), TP, S("新民周刊：《动物寻古》书评（贾湖猪下颌齿列扭曲）", "https://img1.xinmin.cn/xmzk/2023-07-24/790724.pdf"), S("China Daily：Yuan Jing on pig domestication（贾湖的猪已有明显家猪特征）", "https://www.chinadaily.com.cn/a/201902/04/WS5c57ddbda3106c65c34e81f3.html"), S("机核网：猪的驯化（判断家猪的标准：下颚乱齿等）", "https://www.gcores.com/articles/167937")]
m = ms("南北普遍养猪"); m["src"] = [x for x in m["src"] if x.get("url") != TP["url"]] + [TP]
m = ms("出现猪圈"); m["src"] = [x for x in m["src"] if x.get("url") != TP["url"]] + [TP]
m = ms("梅山猪出口美国")
m["text"] = "太湖流域的梅山猪以产仔多闻名，一窝常有15到22头。1989年，美国农业部与伊利诺伊大学、艾奥瓦州立大学合作，从中国引进梅山猪、枫泾猪和东北民猪共144头，其中梅山猪99头，用于繁殖力研究。不过梅山猪生长慢、脂肪多，在美国商业猪场用得不多；2016年美国农业部终止了相关研究，剩下的猪分散给农户，2018年美国家畜保护协会把梅山猪列为“极度濒危”品种。"
m["src"] = [S("俄克拉何马州立大学家畜品种库：Meishan", "https://breeds.okstate.edu/swine/meishan-swine.html"), S("Wikipedia：Meishan pig（一窝15—22头、2016年研究终止、2018年极度濒危）", "https://www.wikipedia.org/wiki/Meishan_pig"), S("The Pig Site：Meishan pig breed（生长慢、脂肪多、繁殖力强）", "https://www.thepigsite.com/focus/advertiser/4488/the-different-breeds-of-swine-meishan-meishan-pig-breed-meishan-gilts-sows-and-boars")]
m = ms("非洲猪瘟传入")
m["text"] = "2018年8月1日，辽宁沈阳沈北新区一个养殖户的猪发病，8月3日确诊为中国首例非洲猪瘟：存栏383头，发病死亡47头，当地封锁疫区、扑杀913头。疫情随后从北向南多点散发，到2019年3月全国已通报113起，扑杀生猪数十万头。疫情多发生在防疫能力弱的中小养殖户，长途运输和泔水喂猪是主要传播途径；产区生猪一度无法调出，补栏积极性大降，母猪存栏持续下滑。业内普遍认为这会加速散养户退出、推动规模化养殖。"
m["src"] = [S("中新网：农业农村部通报沈阳沈北新区发生我国首例非洲猪瘟", "https://www.chinanews.com/gn/2018/08-03/8589086.shtml"), S("中央社：沈阳非洲猪瘟疫区解除封锁（存栏383头、死亡47头、扑杀913头）", "https://www.cna.com.tw/news/acn/201809290183.aspx"), S("智研咨询：非洲猪瘟对生猪养殖的影响（截至2019年3月113起、多发于中小养殖户）", "https://www.chyxx.com/industry/201904/733371.html"), S("猪场动力网（3tres3）：猪瘟致生猪无法调运，散户将加速淘汰", "https://www.3tres3.com/cn/latest_swine_news/article_2849/")]
P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
