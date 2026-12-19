#!/usr/bin/env python3
"""第七十次复核（畜牧·羊、马 早期节点补证）：御厨止用羊肉、胡羊南迁成湖羊、监牧养马、《司牧安骥集》、《元亨疗马集》。可重复运行。"""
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
HZ = S("杭州网：北宋羊肉“祖宗家法”与南宋湖羊（2025）", "https://hznews.hangzhou.com.cn/content/2025-07/28/content_9048608.htm")
m = ms("羊", "御厨止用羊肉")
m["text"] = "北宋宫廷以“饮食不贵异味，御厨止用羊肉”为祖宗家法；仁宗去世时百官和诸军都发酒肉，京城的羊一度被买空。官员除了俸禄，每月还按级别分到2只到20只不等的“食料羊”；沈括记载低级武官三班奉职月俸七百文、驿羊肉半斤，有人在驿舍墙上题诗诉苦：“七百料钱何日富，半斤羊肉几时肥？”民间还有“苏文熟，吃羊肉；苏文生，吃菜羹”的谚语。"
m["src"] = [S("《续资治通鉴长编》（吕大防语）"), HZ]
m = ms("羊", "胡羊南迁成湖羊")
m["text"] = "金灭北宋，盛产绵羊的北方落入金国，宋室南迁后吃惯羊肉的北方人涌入杭州，北宋时杭州约7万户，南宋《乾道志》记载已有26万多户，江南羊价飞涨，“吴中羊价绝高，肉一斤为钱九百”。南宋谈钥《嘉泰吴兴志》记湖州一带“今乡土间有无角斑黑而高大者曰胡羊”，“今乡土间”说明民间饲养的历史还不长；因多产于湖州，后来被叫作“湖羊”。太湖平原不适合放牧，湖羊只能圈养舍饲；它繁殖力很高，母羊四五月龄就发情，常年可配种，一年两胎、一胎两三只很常见。2025年的基因组研究重建了绵羊向中国东部迁徙、形成湖羊的历史，并找到了与高繁殖力相关的基因。"
m["src"] = [S("《嘉泰吴兴志》"), S("人民政协网：湖羊的前身——《吴兴志》“胡羊”与宋室南迁", "https://www.rmzxw.com.cn/sqmy/lgsh/2015/02/14/448004.shtml"), HZ, S("俄克拉何马州立大学家畜品种库：Hu sheep（四五月龄发情、一年两胎、一胎2—3只）", "https://breeds.okstate.edu/sheep/hu-sheep"), S("菅丰著、陆薇薇译：费孝通眼中的羊（湖羊只能圈养）", "https://www.ioc.u-tokyo.ac.jp/~suga/papers/Yutaka_Suga_2019_%e8%8f%85%e4%b8%b0_%e8%b4%b9%e5%ad%9d%e9%80%9a%e7%9c%bc%e4%b8%ad%e7%9a%84%e7%be%8a.pdf"), S("Advanced Science 2025：Genomic Insights into the Origin, High Fecundity and Environmental Adaptation of Hu Sheep", "https://pubmed.ncbi.nlm.nih.gov/40658082/")]
m = ms("马", "监牧养马")
m["text"] = "唐初只得到突厥马两千匹和隋朝留在赤岸泽的马三千匹，迁到陇右放牧，监牧制度由此开始。贞观十五年起由太仆卿张万岁主持群牧，到麟德年间（约四十年），官马发展到七十万六千匹，设八使、四十八监，牧场横跨兰、渭、秦、原四州，后来又在河曲增设八监，当时“天下以一缣易一马”。马匹登记造册，按繁殖多少奖惩，多出一匹马驹赏绢一匹。武则天垂拱以后马政一度衰落，开元初只剩二十四万匹，开元十三年又恢复到四十五万匹。"
m["src"] = [S("《新唐书·兵志》"), S("京都大学学术资料库：唐代太仆寺与监牧史料（引“贞观初……至麟德四十年间，马至七十万六千匹”）", "https://repository.kulib.kyoto-u.ac.jp/dspace/bitstream/2433/281704/1/rek20_%5b1%5d.pdf"), S("凤凰网：唐朝军马超过70万匹（突厥马、隋马、张万岁、饲料标准）", "https://news.ifeng.com/c/7pBLLlFzCwm")]
m = ms("马", "《司牧安骥集》")
m["text"] = "《司牧安骥集》一般认为是唐末李石编撰，是现存最早的马医专书之一，《宋史·艺文志》已有著录。李石原书早已失传，今天能看到的只有明代弘治十七年（1504）的重刊增注本，传世的版本很少，南京图书馆和日本米泽图书馆各藏一部；1957年中华书局出版了谢成侠的校勘本。"
m["src"] = [S("李石《司牧安骥集》"), S("关西大学：玄幸子《关西大学图书馆藏抄本〈新刊监本增注司牧疗马安骥集〉》（唐末李石撰、原书不传、明弘治十七年重刊本）", "https://kansai-u.repo.nii.ac.jp/record/10213/files/KU-1100-20140300-04.pdf"), S("大阪公立大学：中吉隆之《〈马师皇五脏论〉译注》（底本为1957年中华书局谢成侠校勘本）", "https://omu.repo.nii.ac.jp/record/11681/files/2020000022.pdf")]
m = ms("马", "《元亨疗马集》")
m["text"] = "明万历三十六年（1608），安徽兽医喻仁、喻杰兄弟编成《元亨疗马集》，两人的号分别取“元”“亨”，书名由此而来。全书按春夏秋冬分四部分，附《疗牛集》，后来又附《驼经》，共有112幅图，其中有按年龄画的马齿变化图，用来判断马的岁口。它是中兽医最有影响的著作之一，清代有刻本流传，日本国立公文书馆（原红叶山文库）就藏有一部清刻本。"
m["src"] = [S("喻仁、喻杰《元亨疗马集》"), S("Purple Cloud Institute：Yuan and Heng’s Compendium of Equine Cures（1608年、喻仁喻杰、附疗牛集与驼经、112幅图、马齿图）", "https://purplecloudinstitute.com/?p=1114"), S("日本国立公文书馆数字档案：《元亨疗马集》（清刻本，附疗牛集）", "https://www.digital.archives.go.jp/file/en/3006715")]
P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
