#!/usr/bin/env python3
"""第六十次扩充（秦简）：睡虎地秦简《仓律》的口粮标准。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "睡虎地秦简《仓律》的口粮标准", "cat": "主食", "era": "秦汉", "year": -217, "when": "1975年湖北云梦睡虎地秦墓出土，墓葬年代为公元前217年", "origin": "本土",
  "place": "湖北云梦睡虎地", "lng": 113.76, "lat": 31.02,
  "text": "1975年12月，湖北云梦睡虎地一座秦代小吏的墓里出土了一千多枚竹简，其中《秦律十八种》的《仓律》专管官府粮仓，把“谁吃多少”写成了法律。谷物入仓要“万石一积”，由县里官员会同仓官、乡官共同封印。官府役使的刑徒（隶臣妾）只有干活才发口粮：“隶臣月禾二石，隶妾一石半；其不从事，勿禀。”未成年的按能否劳作分档，每月一石半或一石；没有母亲的婴儿每月半石。种田的隶臣从二月起每月加到二石半，到九月底再减回去，跟农忙季节挂钩。律文还规定了粮食加工的折算：“为粟廿斗，舂为米十斗”，即粟舂成米大约只剩一半，所以“月禾二石”说的是未加工的原粮。修筑城墙等重活则按顿发粮，“食男子旦半夕参，女子参”。秦律的这些廪食标准，与汉简所见奴婢和西北边塞随军家属的标准大体相当，可以和居延汉简的戍卒口粮对照来看。",
  "note": "“旦半夕参”通常解释为早饭半斗、晚饭三分之一斗，也有学者认为这样折算不切实际，存在争议。“月禾二石”折合今天多少斤，因秦代“石”有按粮食种类不同标准计量的问题，各家换算不一。",
  "src": [S("中国历史研究院：秦简所见雇佣劳动者探析（引《仓律》隶臣妾廪食条全文）", "http://hrczh.cass.cn/sxqy/zgs/202502/t20250228_5854080.shtml"), S("中国法学网：朱腾《简牍所见秦县少吏研究》（《仓律》为官府给刑徒发粮标准、“万石一积”封印）", "http://iolaw.cssn.cn/fxyjdt/201804/t20180417_4658361.shtml"), S("简帛网论坛：云梦秦简所涉“城旦舂”一日口粮的食量（粟米折算与“旦半夕参”的争议）", "https://www.bsm.org.cn/forum/forum.php?mod=viewthread&tid=3065"), S("武汉大学简帛研究中心：《香港中文大学文物馆藏简牍》札记之二（秦律刑徒廪食与汉代标准比较）", "https://m.bsm.org.cn/?hanjian%2F4505.html="), S("De Gruyter：Abbreviations（睡虎地秦墓1975年发掘，墓葬年代公元前217年）", "https://www.degruyterbrill.com/document/doi/10.1515/9783110791853-205/pdf"), S("湯浅邦弘：雲夢秦簡研究（大阪大学；1975年12月发现一千余枚竹简）", "https://ir.library.osaka-u.ac.jp/repo/ouka/all/60975/cks_001_001.pdf")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
