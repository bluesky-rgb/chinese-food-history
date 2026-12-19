#!/usr/bin/env python3
"""第六十次复核（畜牧·猫）：补当代节点“城镇猫多过狗”。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
A = {a["animal"]: a for a in H}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
m = dict(year=2025, when="2022年城镇宠物猫数量首次超过犬；2025年达7289万只", title="城镇猫多过狗", place="全国城镇（以上海等大城市为代表）", lng=121.47, lat=31.23,
  text="猫在中国从捕鼠的帮手变成了城市家庭的伴侣。据《中国宠物行业白皮书》，城镇宠物猫的数量在2022年首次超过宠物犬，此后差距逐年拉大：2024年城镇猫7153万只、犬5258万只；2025年城镇犬猫共1.26亿只，其中猫7289万只、犬5343万只，猫比狗多出约1946万只。猫的消费市场也在追赶，2025年达1520亿元，单只猫年均消费2085元。评论者认为，养猫不用每天遛、占地小、能忍受主人长时间不在家，更适合通勤时间长、独居多的城市生活；围绕养猫还长出了猫咖、上门喂养等新生意。",
  src=[S("光明网（央视网）：《2026年中国宠物行业白皮书》发布（2025年城镇猫7289万只、犬5343万只、猫消费1520亿元）", "https://m.gmw.cn/toutiao/2026-01/05/content_1304291767.htm"), S("澎湃新闻：“驯服”全人类！猫咪究竟有何魔力？（2024年城镇猫7153万只、犬5258万只）", "https://www.thepaper.cn/newsDetail_forward_29934594"), S("虎嗅：猫口反超（2022年猫首次超过犬、城市生活方式、上门喂养）", "https://www.huxiu.com/article/4898565.html")])
have = {x["title"] for x in A["猫"]["milestones"]}
if m["title"] not in have:
    A["猫"]["milestones"].append(m)
A["猫"]["milestones"].sort(key=lambda x: x["year"])
P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
