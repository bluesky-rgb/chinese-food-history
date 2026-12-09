#!/usr/bin/env python3
"""当代数据：新增牛奶、禽蛋产量序列（均取国家统计局口径）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "stats.json"
D = json.loads(P.read_text(encoding="utf-8"))
def S(t, u): return {"title": t, "url": u}
NBS25 = S("国家统计局 魏锋华：2025年农业经济形势稳中向好（牛奶4091万吨、禽蛋3498万吨）", "https://www.stats.gov.cn/xxgk/jd/sjjd2020/202601/t20260119_1962332.html")
new = [
 {"id": "milk", "name": "牛奶产量", "unit": "万吨", "color": "#5b7fc7",
  "points": [[1980, 114], [2000, 827], [2006, 2945], [2012, 3175], [2017, 3039], [2018, 3075], [2025, 4091]],
  "notes": {"2006": "2000年后奶业高速增长", "2017": "2008年后进入调整期，产量一度回落"},
  "sources": [S("国家统计局：新中国成立70周年报告之十二（1980年114万吨、2000年827万吨、2006年2945万吨、2018年3075万吨）", "https://www.stats.gov.cn/sj/zxfb/202302/t20230203_1900405.html"),
              S("国家统计局：改革开放40年报告之二十（2012年3175万吨、2017年3039万吨）", "https://www.stats.gov.cn/zt_18555/ztfx/ggkf40n/202302/t20230209_1902600.html"),
              NBS25]},
 {"id": "egg", "name": "禽蛋产量", "unit": "万吨", "color": "#d39b22",
  "points": [[1996, 1965], [2000, 2182], [2018, 3128], [2025, 3498]],
  "notes": {"2018": "约为1982年的11倍"},
  "sources": [S("国家统计局《中国统计年鉴2008》畜产品产量（1996—2000年，修订后口径）", "https://www.stats.gov.cn/sj/ndsj/2008/html/M1219C.HTM"),
              S("国家统计局：新中国成立70周年报告之十二（2018年禽蛋3128万吨，比1982年增长10.1倍）", "https://www.stats.gov.cn/sj/zxfb/202302/t20230203_1900405.html"),
              NBS25]},
]
ids = {s["id"] for s in new}
D["series"] = [s for s in D["series"] if s["id"] not in ids] + new
P.write_text(json.dumps(D, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print([s["id"] for s in D["series"]])
