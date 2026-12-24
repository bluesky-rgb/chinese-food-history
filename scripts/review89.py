#!/usr/bin/env python3
"""第八十九次复查：畜牧“马”专题补清代上驷院与口外牧厂。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
M = {"year": 1677, "when": "清康熙十六年（1677）改设上驷院", "title": "上驷院与口外牧厂",
     "text": "清朝把马分成两套系统管理：军用马政归兵部和太仆寺；皇室御用的牛、马、羊、驼“四项牲畜”，由内务府的上驷院和庆丰司管理。据《钦定大清会典则例》，顺治初年设御马监，十八年改为阿敦衙门，康熙十六年再改为上驷院，紫禁城内外和南苑设有御马、驾车马、驼等多处马厩。在直隶口外（今河北北部和内蒙古南部），清廷设立了上驷院管辖的商都达布逊诺尔牧厂、庆丰司管辖的三旗牛羊群牧厂，以及两者共管的达里冈爱牧厂，牧丁来自察哈尔八旗，由中央拨款供养；太仆寺也在口外设左右翼两个马群牧场。这些牧厂主要为皇帝巡幸提供牲畜，为北京供应皇室食用、祭祀所需的牲畜及其副产品，也承担少量军马供应。光绪末年改革官制，太仆寺事务并入陆军部，今天内蒙古的“太仆寺旗”就得名于此。",
     "place": "察哈尔（今内蒙古锡林郭勒南部）", "lng": 115.3, "lat": 41.9,
     "src": [{"title": "武汉大学学报（人文科学版）：陈肖寒《清代直隶口外地区内务府牧厂的管理》", "url": "https://wujhss.whu.edu.cn/rwb/dqml/2017-10-27/9010.html"},
             {"title": "维基文库：《钦定大清会典则例》卷166·上驷院", "url": "https://zh.wikisource.org/wiki/%E6%AC%BD%E5%AE%9A%E5%A4%A7%E6%B8%85%E3%91%B9%E5%85%B8%E5%89%87%E4%BE%8B_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B7166"},
             {"title": "搜狐（太仆寺旗电子商务公共服务中心）：太仆寺旗的历史沿革", "url": "https://www.sohu.com/a/158952158_734705"}]}
for h in H:
    if h["animal"] == "马" and not any(m["title"] == M["title"] for m in h["milestones"]):
        h["milestones"].append(M)
        h["milestones"].sort(key=lambda m: m["year"])
P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
