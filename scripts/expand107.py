#!/usr/bin/env python3
"""第一百零七次扩充（五代十国）：吴越国的茶与“汤神”、《韩熙载夜宴图》里的宴席。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "吴越国的茶与“汤神”", "cat": "饮品", "era": "隋唐", "year": 950, "when": "吴越国（907—978）", "origin": "本土",
  "place": "杭州（吴越国都）", "lng": 120.17, "lat": 30.25,
  "text": "唐亡后到宋统一前的七十多年，中原先后有五个政权，周边还有十个割据政权，史称“五代十国”。传统史家多把这一时期看作混乱失序的黑暗年代，但两浙的吴越国是个例外：从907年钱镠受封吴越王，到978年钱弘俶“纳土归宋”，存续72年，三世五王保境安民，史称“浙右富庶登丰之久，上下无事”。到归宋时，吴越境内有55万多户，而唐元和年间这里只有37万户左右。吴越商人带着丝织品、陶瓷、茶叶、印刷品远销海内外，换回马匹等物。吴越国佛教兴盛，茶与佛门关系尤其密切：有个叫文了的僧人善于烹茶，游历荆南时被主政的高保勉请到紫云庵，天天试他的茶艺，人称“汤神”，又号“乳妖”——“乳”指茶汤表面的沫饽，“妖”形容技艺出神入化。据研究，吴越国的茶文化还深刻影响了日本茶的发展，形成了日本的碾茶—抹茶体系。",
  "src": [S("浙江日报（2024-10-07）：钱氏纳土归宋——吴越国72年与户数、商贸", "https://zjrb.zjol.com.cn/images/2024-10/07/zjrb2024100700004v03n.pdf"), S("杭州网（2026-05-15）：吴越国茶文化与“汤神”“乳妖”文了、传入日本", "https://hznews.hangzhou.com.cn/content/2026-05/15/content_9222949.htm"), S("中研院史语所集刊（黄庭硕，2024）：重探五代的天下体制——基于吴越国视角", "https://www1.ihp.sinica.edu.tw//storage/publish2L/95-3-2%20%E9%BB%83%E5%BA%AD%E7%A2%A9.pdf")]},
 {"name": "《韩熙载夜宴图》里的宴席", "cat": "器具与习惯", "era": "宋", "year": 970, "when": "南唐后主李煜在位时（961—975）；现存为宋代摹本", "origin": "本土",
  "place": "金陵（今江苏南京）", "lng": 118.78, "lat": 32.04,
  "text": "《韩熙载夜宴图》传为南唐画院待诏顾闳中奉后主李煜之命所作，画的是南唐大臣韩熙载在家中设夜宴、载歌行乐的场景，分琵琶演奏、观舞、宴间休息、清吹、送客五段，现藏故宫博物院。北宋《宣和画谱》说李煜听闻韩熙载生活“荒纵”，想看他“樽俎灯烛间觥筹交错之态”，便命顾闳中夜里去他家偷看，“目识心记”画下来。画中桌上摆着八盘下酒小吃，其中一盘被认为是“火晶柿子”，红柿成熟于秋季，也把夜宴的时间定在深秋。主角韩熙载在画中五次出现，这幅画被视为五代人物画的最高水准。",
  "note": "作画缘由另有《五代史补》“使其自愧”之说，也有人认为韩熙载是故意纵情声色以自保；现存画卷一般认为是宋代摹本，未必等同于顾闳中原作；案上果品的名目为今人辨认。",
  "src": [S("澎湃新闻：故宫藏《韩熙载夜宴图》亮相浙博（《宣和画谱》说、宋摹本）", "https://m.thepaper.cn/detail/33815706"), S("网易：《韩熙载夜宴图》五段场景与两种成画缘由", "https://www.163.com/dy/article/FE02H0RI0548HT1Q.html"), S("杭州网（都市快报）：深度解读《韩熙载夜宴图》——八盘下酒小吃与火晶柿子", "https://hznews.hangzhou.com.cn/wenti/content/2026-08/23/content_9287279.htm"), S("杭州网（都市快报）：《五代史补》与周文矩同题画作", "https://hznews.hangzhou.com.cn/wenti/content/2026-08/23/content_9287280.htm"), S("中国作家网：《清异录》与韩熙载其人", "https://www.chinawriter.com.cn/n1/2023/0609/c442005-40009601.html")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
