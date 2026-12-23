#!/usr/bin/env python3
"""第九十五次扩充：魏晋服寒食散的冷食热酒、元代站赤的驿站分例。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "寒食散：服药后的冷食与热酒", "cat": "器具与习惯", "era": "魏晋南北朝", "year": 245, "when": "曹魏正始年间由何晏带动流行，此后延续到唐代", "origin": "本土",
  "place": "洛阳", "lng": 112.45, "lat": 34.62,
  "text": "寒食散又叫五石散，一般认为以紫石英、白石英、石硫黄、赤石脂、钟乳石五种矿物为主药，药方汉代已有，曹魏正始年间因名士何晏服用而风行。何晏自称服后“心加开朗，体力转强”，京城士人争相传服。这种药药性燥热，服后要把热“散发”出来，于是饮食起居都得反着来：要吃冷饭、喝冷水、睡冷处，所以叫“寒食散”；还要起身走动“行散”；酒却必须是温热的好酒，西晋裴秀据说就是服药后喝了冷酒而死。服散代价高昂，成了上层士族显示身份的风尚。但药性激烈难以调理，学者皇甫谧服后多年病痛缠身，晋哀帝、北魏道武帝等据记载也死于服药。鲁迅在1927年的演讲《魏晋风度及文章与药及酒之关系》里把服散与当时宽衣、木屐、扪虱而谈等风气联系起来。",
  "note": "五石散的确切配方说法不一，《抱朴子》所记五石与上述不同；裴秀及诸帝死于服散的说法出自后世记载与转述。",
  "src": [S("爱思想：寒食散与魏晋风尚（余嘉锡《寒食散考》、五石成分、寒食寒饮与行散、鲁迅之说）", "https://www.aisixiang.com/data/107992.html"), S("凤凰网：皇甫谧《寒食散论》所述服散程序、冷食热酒、裴秀等死于服散", "https://news.ifeng.com/a/20160512/48757987_0.shtml"), S("凤凰网：皇甫谧自述服寒食药七年之苦", "https://news.ifeng.com/c/7iorKG1I8vY"), S("远见杂志：正始清谈与五石散（《抱朴子》另记五石）", "https://www.gvm.com.tw/article/41851"), S("广岛大学：佐藤利行《王羲之と五石散》（引鲁迅1927年广州演讲）", "https://ir.lib.hiroshima-u.ac.jp/24878/files/29248")]},
 {"name": "站赤：元代驿站的分例饭食", "cat": "器具与习惯", "era": "元明", "year": 1280, "when": "窝阔台元年（1229）定使臣日支；中统四年（1263）中书省定分例；元朝定国号与统一全国后沿用", "origin": "本土",
  "place": "大都（今北京）及全国驿路", "lng": 116.40, "lat": 39.90,
  "text": "元代把驿站称为“站赤”，陆路用马、牛、驴、车，水路用船，持“铺马圣旨”或金字、银字圆符的使臣沿途换马、住宿、吃饭，由通政院和兵部统管，站户负担供应。《元史·兵志》说，来往使者“止则有馆舍，顿则有供帐，饥渴则有饮食”。早在太宗窝阔台元年（1229），就下令各站设米仓，站户每年每牌交米一石，北来使臣每天支肉一斤、面一斤、米一升、酒一瓶。世祖中统四年（1263），中书省又细定“分例”：在换马处，正使给粥饭和解渴酒，随从只给粥；在住宿处，正使给白米一升、面一斤、酒一升，再加盐油杂支钞十文，冬季（十月至正月）每天另给炭一斤；随从给白米一升、面一斤。规矩分得很细，体现了按身份分等供食的传统。",
  "note": "条目年份放在元统一全国之后，以便归入“元明”时期；分例制定于1263年。",
  "src": [S("维基文库：《元史》卷一百一·兵志四·站赤（四库全书本）", "https://zh.wikisource.org/zh/%E5%85%83%E5%8F%B2_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B7101"), S("Chinese Notes：《元史》卷一百一词汇分析（站赤、铺马、使臣）", "https://chinesenotes.com/analysis/yuanshi/yuanshi101_analysis.html"), S("京都大学：高启安《敦煌吐鲁番文书中三等次供食问题研究》（历代客馆按等级供食）", "https://repository.kulib.kyoto-u.ac.jp/dspace/bitstream/2433/245989/1/nianbao_4_35.pdf")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
