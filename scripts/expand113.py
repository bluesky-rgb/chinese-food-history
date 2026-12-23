#!/usr/bin/env python3
"""第一百一十三次扩充（城市菜场）：上海三角地菜场与近代室内菜场、北京“四大菜市场”。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "上海三角地菜场与近代室内菜场", "cat": "器具与习惯", "era": "清", "year": 1890, "when": "约1890年起；1929年工部局决定兴建四马路菜场；三角地菜场1994年拆除", "origin": "外来", "from": "欧洲（租界市政）", "route": "海路",
  "place": "上海虹口（今塘沽路、汉阳路、峨眉路交会处）", "lng": 121.49, "lat": 31.25,
  "text": "过去农民挑菜沿街叫卖，既不卫生也难管理，晚清起上海开始兴建大型菜场。约1890年，有巨商在南京路五福弄用芦席搭棚，建成公共租界内第一个菜场；同期在今塘沽路、汉阳路、峨眉路三角交会处建起的虹口菜场，俗称“三角地菜场”，被称为上海最早的菜场之一，当时有作家描写那里红黄白绿青紫各色胡萝卜，还有俄国面包、日本豆腐，场内也有中外顾客光顾的饮食摊。1897年起，公共租界工部局扩建菜场，在九江路广西路口建成外墙和屋顶都用铁皮的“铁房子菜场”；1929年又决定在福州路（四马路）兴建大型室内菜场，一度引起华人商界反对，担心菜场会让繁华街面冷落。上海开埠后一度有十来座室内老菜场，三角地有“远东第一菜场”之称，直到1980年代仍是上海最大的室内菜场，1994年因市政改造拆除，“三角地”成了菜场的老字号品牌。2005年起，上海用十多年时间改造标准化菜市场，告别马路菜场；2015年起又推行超市化管理的新模式。",
  "note": "上海“第一个菜场”的说法不一：有1890年五福弄芦棚菜场、1890或1891年虹口（三角地）菜场等。",
  "src": [S("新民晚报（2026-04-19）：公共租界第一个菜场、铁房子菜场与四马路菜场", "https://img1.xinmin.cn/xmwb/2026-04-19/160419.pdf"), S("上海日报（2019）：1890年的Hongkew Market（三角地菜场）", "https://www.pressreader.com/china/shanghai-daily/20190216/281569471995730"), S("香港政府新闻网：1891年建成的上海虹口菜场（图片说明）", "https://www.info.gov.hk/gia/general/200806/12/P200806120182_photo_411235.htm"), S("新民周刊（2022）：三角地“远东第一菜场”、1994年拆除与标准化菜场改造", "https://img1.xinmin.cn/xmzk/2022-09-26/130926.pdf"), S("新民周刊（2026）：铁马路菜场等近10座室内老菜场", "https://img1.xinmin.cn/xmzk/2026-07-06/410706.pdf"), S("Urban History（剑桥）：The myth of modernity——中国的室内菜场改革（1900s—1940s）", "https://resolve.cambridge.org/core/journals/urban-history/article/abs/myth-of-modernity-the-market-hall-reforms-in-china-1900s1940s/46FB936D4EBB782AEDE4BF50274CCE5D")]},
 {"name": "北京“四大菜市场”", "cat": "器具与习惯", "era": "计划经济时期", "year": 1970, "when": "1970年代并称“四大菜市场”；1990年代起陆续拆改，2015年后部分重张", "origin": "本土",
  "place": "北京东城、西城", "lng": 116.42, "lat": 39.91,
  "text": "老北京的菜市场起源于早市，北京话叫“晓市”，拂晓三四点开市，太阳升起就散，多挨着城根或坛根，如崇文门外的东晓市。上世纪70年代，西单、东单、朝内、崇文门四家国营菜市场是北京城最著名的“四大菜市场”，几十年里为市民供应肉蛋菜等副食品，是名副其实的“老菜篮子”；东单菜市场的牌匾是1958年郭沫若题写的。城市改建中，朝内菜市场1991年被拆、1997年移到东四路口重建；东单菜市场1997年停业，2015年异地重开并尝试“互联网+”；崇文门菜市场是四家里建成最晚、拆除最晚的，2010年5月16日结束34年的营业，2025年1月原址回归，规划近百个档口。改革开放后，三源里等菜市场又因供应使馆家属和合资饭店后厨而出名，成为城市变迁的见证。",
  "note": "“四大菜市场”各自的始建年份，所见资料说法不全，暂只写可核实的拆建年份。",
  "src": [S("人民网《中国城市报》（2015）：东单菜市场重新回归——上世纪70年代四大国营菜市场、郭沫若题字", "https://paper.people.com.cn/zgcsb/html/2015-10/19/content_1623603.htm"), S("今日头条（北京晚报）：崇文门菜市场2010年结束34年营业、四大菜市场", "https://www.toutiao.com/topic/7494907237384341523/"), S("中国新闻网（北京晚报，2022）：朝内菜市场1991年拆除、1997年重建", "https://www.chinanews.com.cn/life/2022/07-28/9814341.shtml"), S("京报网（2025）：菜市场的逆袭——晓市、崇文门菜市场原址回归、三源里", "https://news.bjd.com.cn/2025/01/06/11026558.shtml")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
