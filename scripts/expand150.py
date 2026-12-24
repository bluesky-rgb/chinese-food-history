#!/usr/bin/env python3
"""第一百五十次扩充：1956年杭州“36道名菜”、直播带货与农产品电商。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "1956年杭州“36道名菜”与叫化童鸡", "cat": "名菜与小吃", "era": "计划经济时期", "year": 1956, "when": "1956年3月浙江省饮食公司举办全省饮食系统食品展销会", "origin": "本土",
  "place": "浙江杭州", "lng": 120.15, "lat": 30.25,
  "text": "1956年3月，浙江省饮食公司在杭州举办“全省饮食系统食品展销会”，展出菜点1100多种，评定浙江省第一批名菜66道，其中杭州名菜36道，西湖醋鱼、东坡肉、龙井虾仁、叫化童鸡、干炸响铃、油焖春笋、沙锅鱼头豆腐等都在其列，基本涵盖了当时杭州菜的精华。这份名单至今仍是“杭帮菜”的经典菜单，近年发布的杭帮菜新标准仍以“36道名菜”为基础，例如规定西湖醋鱼选用约700克的草鱼。叫化童鸡又叫黄泥煨鸡，用荷叶、黄泥把腌好的嫩鸡包起来煨烤，剥泥后鸡肉酥烂、带荷叶清香；它的来历有乞丐偷鸡、以泥裹烤之类的传说，杭州楼外楼和江苏常熟（山景园等）都以这道菜出名，两地对其源流各有说法。楼外楼创办于清代，1957年起周恩来多次陪同外宾到此用餐。1999年以后，张生记等杭州餐馆进军上海，“杭帮菜”一时风行（参见“西湖醋鱼”“东坡肉”“西湖龙井”）。",
  "note": "叫化鸡起源于杭州还是常熟，有不同说法；乾隆赐名“富贵鸡”等故事属传说。楼外楼创办年份有1848年等说法，来源中“1848年（清光绪二十八年）”年号与公元不符，未采用具体年份。",
  "src": [S("杭州网（2011）：建国后杭州餐饮发展的10个节点（1956年36道名菜、楼外楼）", "https://hznews.hangzhou.com.cn/chengshi/content/2011-01/10/content_3584389_2.htm"), S("潮新闻（浙江日报）：西湖醋鱼的新标准与楼外楼", "https://tidenews.com.cn/news.html?id=2979197"), S("杭州网（今日早报，2012）：叫花鸡与楼外楼、常熟之争", "https://hznews.hangzhou.com.cn/chengshi/content/2012-02/07/content_4059147.htm"), S("关键评论网：浙菜兵法（1956年认定的杭州名菜）", "https://www.thenewslens.com/article/80870"), S("ehangzhou（杭州市政府英文网）：36 Hangzhou famous dishes authorized by Zhejiang province in 1956", "https://www.ehangzhou.gov.cn/2018-06/15/c_243495.htm")]},
 {"name": "直播带货与农产品电商", "cat": "器具与习惯", "era": "改革开放以来", "year": 2020, "when": "2020年新冠疫情期间“县长带货”兴起", "origin": "本土",
  "place": "全国（县域）", "lng": 113.0, "lat": 32.0,
  "text": "2020年初，新冠疫情导致部分地区农产品滞销，直播带货迎来“风口”。据商务部数据，2020年第一季度全国电商直播超过400万场，涉农产品网络零售额936.8亿元，增长31%；一季度有100多位县长、市长走进直播间为本地产品“代言”。抖音、拼多多、淘宝、腾讯微视等平台纷纷发起“县长来了”“助农直播”等活动，央视主播朱广权与网红李佳琦合作的“小朱配琦”直播为湖北产品带货。县长们唱山歌、下厨、在镜头前吃辣椒，农民也在自家大棚里直播卖油桃。这一年正值脱贫攻坚收官，电商被当作帮贫困地区农产品“出山”的渠道：前三季度832个国家级贫困县农产品网络零售额264.2亿元，同比增长48.1%；全年县域农产品网络零售额3507.6亿元，增长29.0%。热潮之下也暴露出问题：一场直播动辄几万单，农产品非标准化，采摘、分拣、预冷、保鲜和物流都跟不上，农村电商供应链、物流配送和人才仍是短板（参见“外卖与线上买菜”“冷链物流：从出口冻肉到生鲜到家”）。",
  "note": "各平台公布的带货数据口径不一，部分为企业自报。",
  "src": [S("农业农村部信息中心：《2021全国县域数字农业农村电子商务发展报告》", "https://www.gov.cn/xinwen/2021-09/11/5636759/files/55ff71aa99934732ad1e285adc65ec42.pdf"), S("新京报（2020）：直播带货风口与涉农产品网络零售额", "https://m.bjnews.com.cn/detail/159066240515552.html"), S("每日经济新闻（2020）：县长直播与供应链难题", "https://www.nbd.com.cn/articles/2020-05-28/1439527.html"), S("中国日报网（2020）：832个国家级贫困县网络零售额", "https://cn.chinadaily.com.cn/a/202012/04/WS5fcd862fa3101e7ce9733a3d.html"), S("经济日报（中新网转载，2020）：“县长直播”助农带好货", "https://www.chinanews.com/fortune/2020/07-07/9231679.shtml"), S("36氪（2020）：腾讯微视助农直播与“小朱配琦”", "https://www.36kr.com/p/871419717055872")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
