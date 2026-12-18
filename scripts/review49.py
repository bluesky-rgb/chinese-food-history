#!/usr/bin/env python3
"""为畜牧“关键技术”补出处（猪、牛），并删改无出处的说法。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
h = json.loads(P.read_text(encoding="utf-8"))
A = {a["animal"]: a for a in h}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
def ms(animal, prefix):
    """从同一专题时间线里取已核对的来源（按标题前缀）"""
    for m in A[animal]["milestones"]:
        for s in m["src"]:
            if s["title"].startswith(prefix): return s
    raise KeyError(prefix)
def tech(animal, title): 
    for t in A[animal]["techniques"]:
        if t["title"] == title: return t
    raise KeyError(title)
# —— 猪 ——
tech("猪","圈养与放养结合").update(text="驯化初期以放养为主，约5000年前已出现猪圈；《齐民要术》主张春夏草生时随时放牧，再按季节调整饲喂。", src=[ms("猪","科技日报：5000年前"), ms("猪","贾思勰")])
tech("猪","猪圈连厕所，积肥还田")["src"] = [ms("猪","氾胜之"), ms("猪","许慎")]
tech("猪","阉割催肥")["src"] = [S("《周易·大畜》“豶豕之牙，吉”")]
tech("猪","选种留种")["src"] = [ms("猪","贾思勰"), ms("猪","买购网：太湖猪")]
tech("猪","杂交改良与规模化").update(title="杂交改良", text="中国猪种在18世纪起多次被引入欧洲，参与培育了大白猪等品种；反过来，20世纪50年代起中国大规模引进美国的杜洛克猪、英国的大白猪和丹麦的长白猪，与本地猪杂交，生长更快、瘦肉更多。", src=[ms("猪","Frontiers in Genetics"), S("环球时报：从凭肉票到“猪肉自由”（引进杜洛克、大白、长白猪）", "https://quality.huanqiu.com/article/4Jd6fBU4Us6")])
# —— 牛 ——
tech("牛","圈养与“牢”")["src"] = [ms("牛","西北农林科技大学")]
tech("牛","铁犁牛耕")["src"] = [ms("牛","北京科技大学"), ms("牛","西北农林科技大学")]
tech("牛","从二牛抬杠到一牛挽犁")["src"] = [ms("牛","新华社：魏晋"), ms("牛","陆龟蒙")]
tech("牛","保护耕牛").update(text="耕牛关系农业收成，历代法律都限制宰牛：《礼记·曲礼》有“诸侯无故不杀牛”，出土秦汉简牍中已有专门禁止盗杀牲畜的法令；宋代以后历朝反复严禁宰杀耕牛，明律规定病死的耕牛要先报官才能剥宰，清律设有“宰杀马牛”专条。但禁令之下民间屠牛食牛并未绝迹，而牛肉真正成为日常食材，要到现代农业以机械取代耕牛之后。", src=[S("儒家网（谢晶）：清律中的盗与宰杀马牛（《曲礼》、秦汉法令）", "https://www.rujiazg.com/article/24034"), S("连启元：明代禁杀牛只的相关法令与社会风气变迁（《明代研究》第24期）", "https://ming.cnhis.ncnu.edu.tw/wp-content/uploads/2015/06/ming24_03Lien_full.pdf"), S("平顶山学院学报（杨计国等）：宋代的屠牛食牛（摘要）", "https://libap.nhu.edu.tw/citesys/jnPaperDetail.aspx?pID=11394"), S("China Daily：A creature that has served us well（牛肉长期是奢侈品）", "https://www.chinadaily.com.cn/a/202102/11/WS60247465a31024ad0baa8ae6_3.html")])
tech("牛","牦牛与犏牛").update(text="青藏高原的牧民驯养了耐寒耐缺氧的牦牛，又让牦牛和黄牛杂交得到犏牛；西藏山南邦嘎遗址的牛骨显示，当时高原上已经黄牛、牦牛和犏牛同养。详见“牦牛”专题。", src=[ms("牛","Science Advances"), ms("牛","新华社：青藏高原")])
P.write_text(json.dumps(h, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
