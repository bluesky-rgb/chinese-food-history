#!/usr/bin/env python3
"""第五轮复查：计划经济与改革开放时期的条目。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
by = {f["name"]: f for f in foods}
def S(t, u): return {"title": t, "url": u}
PD = S("人民日报：从粮票到布票（1955年定量供应办法、1993年取消粮票）", "https://cpc.people.com.cn/n/2013/1224/c83083-23927923-4.html")
fix = {
 "统购统销": dict(src=[S("澎湃：统购统销从1953年实行到1993年", "https://www.thepaper.cn/newsDetail_forward_4476125")]),
 "粮票": dict(text="1955年8月国务院发布市镇粮食定量供应暂行办法，城镇居民凭证、凭票限量购粮，开始发行全国通用粮票和地方粮票。地方粮票出省不能用，出差要先换全国粮票。此后肉票、油票、布票、豆腐票等各种票证陆续出现。",
     src=[PD]),
 "粮票取消": dict(text="1993年国务院决定加快粮食流通体制改革。上海4月1日、北京5月10日先后取消粮票、油票，到年底全国95%以上的市县放开了粮价，用了近40年的粮票退出历史舞台。",
     src=[PD]),
 "杂交水稻": dict(text="1973年10月袁隆平在苏州的全国水稻科研会议上宣布籼型杂交水稻“三系”配套成功，1976年推广到二百多万亩，此后大面积应用，一般比常规稻增产两三成。中国成为第一个在生产上利用水稻杂种优势的国家。",
     src=[S("共产党员网：1973，攻克杂交水稻难关", "https://www.12371.cn/2021/07/15/ARTI1626312861799916.shtml"),
          S("凤凰网：1976年杂交水稻扩大到208万亩", "https://news.ifeng.com/c/86V9SEWx1PB")]),
 "洋快餐": dict(text="1987年11月12日，中国大陆第一家肯德基在北京前门开业，500个座位，是当时全球最大的肯德基，开业初期要排队近一小时。麦当劳1990年在深圳开出第一家店，1992年在北京王府井开店，开业当天接待了4万多人。",
     src=[S("北京晨报：洋快餐进中国的时间简史", "https://www.visitbeijing.com.cn/article/47QokDtKwGA"),
          S("虎嗅：重返90年代·洋快餐", "https://www.huxiu.com/article/422829.html")]),
 "冬暖式蔬菜大棚": dict(text="1989年，寿光三元朱村党支部书记王乐义带领17名党员建起17个不用烧煤的冬暖式大棚，当年腊月黄瓜上市，北方冬天第一次大批吃上新鲜黄瓜、番茄。次年寿光全县推广5000多个大棚，寿光模式随后推广到全国。",
     src=[S("国家发展改革委：寿光三元朱村的“菜篮子革命”", "https://www.ndrc.gov.cn/fggz/nyncjj/xczx/201812/t20181227_1111593.html"),
          S("求是网：寿光采访记·种子的革命", "https://www.qstheory.cn/laigao/ycjx/2019-04/30/c_1124438430.htm")]),
}
for n, d in fix.items(): by[n].update(d)
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("updated", len(fix))
