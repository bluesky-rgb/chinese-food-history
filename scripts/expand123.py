#!/usr/bin/env python3
"""第一百二十三次扩充：东来顺与京城涮羊肉、战时粮政与米价。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "东来顺与京城涮羊肉", "cat": "名菜与小吃", "era": "民国", "year": 1912, "when": "1903年东安市场摆粥摊；1906年前后搭棚挂“东来顺”招牌；1912年兵变焚毁后重建并改营涮羊肉；1955年公私合营", "origin": "本土",
  "place": "北京王府井东安市场北门", "lng": 116.41, "lat": 39.91,
  "text": "东来顺的创办人丁德山是回族，早年因家乡闹饥荒来北京谋生，靠拉黄土卖苦力。1903年（光绪二十九年）东安市场开辟，丁氏兄弟在市场北门摆摊，卖豆汁、扒糕、羊肉杂面、贴饼子和粥等清真小吃；几年后在原地搭起木棚，挂出“东来顺粥铺”的招牌。1912年北京兵变，溃兵抢掠，东安市场被大火烧毁，粥铺也化为灰烬。丁德山设法筹款重建，盖起瓦房改营羊肉馆，并高薪从前门外老字号正阳楼请来一位精通选羊、切肉的名厨主理涮羊肉：切出的肉片铺在青花瓷盘里，能透过肉片看见盘上的花纹。早年东来顺每到秋天还要去内蒙古挑选大尾巴绵羊，买回来自己饲养，入冬正好上市；老北京有歇后语“东来顺的涮——真叫嫩”。东来顺后来盖起楼房、设雅座，同时保留粥棚卖平民小吃。1955年11月东来顺公私合营，“东来顺涮羊肉制作技艺”后来列入国家级非物质文化遗产（牛羊肉烹制技艺）。涮肉的源头可追溯到南宋的“拨霞供”（参见“拨霞供（涮锅）”）。",
  "note": "有关创办人和年份的记载不一：北京旅游网等称创办人为丁德山，中新社2001年文章称“丁子清兄弟”；挂牌时间有1906年与“三年后”等说法；兵变时间各文作1912年正月或1913年，一般指1912年2月底的北京兵变。改营涮羊肉的具体年份，本轮检索到的可靠来源未给出确切年份。",
  "src": [S("北京旅游网：东来顺涮羊肉——北方火锅的代表", "https://www.visitbeijing.com.cn/article/47QmSYruaGI"), S("北京市政府英文网：Donglaishun Lamb Hotpot", "https://english.beijing.gov.cn/beijinginfo/culture/beijingfolklore/traditionalfood/202312/t20231210_3494419.html"), S("中国新闻网（2001）：东来顺如何发迹", "https://www.chinanews.com/zhuanzhu/2001-06-07/562.html"), S("NOWnews：东来顺从粥铺到涮羊肉", "https://www.nownews.com/news/2043453"), S("北京旅游网（西城区）：东来顺选羊与“东来顺的涮——真叫嫩”", "https://www.visitbeijing.com.cn/article/47QsXsDpFHe?device=amp"), S("中国非物质文化遗产网：牛羊肉烹制技艺（东来顺涮羊肉制作技艺）", "https://www.ihchina.cn/project_details/14658.html")]},
 {"name": "战时粮政与米价", "cat": "主食", "era": "民国", "year": 1940, "when": "1940年8月全国粮食管理局成立；1945—1948年通货膨胀", "origin": "本土",
  "place": "重庆（战时陪都）", "lng": 106.55, "lat": 29.56,
  "text": "全面抗战初期，粮食问题并不突出，军粮供应和平时差别不大，甚至一度出现粮价低落。到1940年情况转变，粮食供求日趋紧张：当年上半年，军政部核定的军粮采购只完成了约22%。1940年8月1日，重庆国民政府成立全国粮食管理局，各省也设粮食管理局，粮政进入“大一统”时期，但地方往往只是表面上执行，机构之间缺乏协调。日本占领区同样缺粮：汪精卫政权下的粮食管理委员会要负担大量日本军米，只得进口外国米，1941年杭州米价高涨，又靠进口洋米补贴平价销售。抗战胜利后的内战时期，恶性通货膨胀让城市居民的饭碗更加艰难。历史学者李铠光以上海为例，比较1945年9月至1948年7月共35个月的公务员月薪与米价，以一家五口每月需5石米为最低标准：最基层的助理干事有21个月的月薪买不到2石米，没有一个月超过5石；就连市府各局局长，也有12个月的月薪不够买5石米（参见“1942年河南大饥荒”）。",
  "src": [S("澎湃新闻：从军政统计提要看战时国民政府的军粮统筹", "https://www.thepaper.cn/newsDetail_forward_30906413"), S("政治大学历史学报（李铠光，2015）：国共内战时期上海市公务员工资与食米购买数量的变动关系", "https://history.nccu.edu.tw/upload/24/publication_file/315/" + __import__("urllib.parse").parse.quote("國共內戰時期上海市公務員工資與食米購買數量的變動關係（1945-1948）.pdf")), S("金泽大学：日本军占领下中国的米谷统制（日文）", "https://kanazawa-u.repo.nii.ac.jp/record/6644/files/BA85328275-65-88.pdf")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
