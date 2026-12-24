#!/usr/bin/env python3
"""第一百三十次扩充：营养学的引入与《中国民众最低限度之营养需要》、自留地与农村集市贸易的恢复、农业学大寨。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "营养学的引入与《中国民众最低限度之营养需要》", "cat": "器具与习惯", "era": "民国", "year": 1938, "when": "1920年代起；1926年中国生理学会成立；1938年中华医学会营养委员会报告；1946年中国营养学会成立", "origin": "外来", "from": "欧美现代营养科学", "route": "海路",
  "place": "北平协和医学院、上海中华医学会", "lng": 116.41, "lat": 39.91,
  "text": "20世纪初，现代营养科学随西医传入中国。营养学者参与了1926年2月中国生理学会的创建，早期营养研究论文多发表在《中国生理学杂志》《中华医学杂志》等刊物上。北平协和医学院的生化学家吴宪与妻子严彩韵合作开展蛋白质与营养研究，合写了中国第一部营养学教科书，此书一直重印到1990年代。1930年代，一些科学家和知识分子开始用营养学眼光重新审视中国人的传统饮食，并把这种思考转化为科学的营养政策。1938年，中华医学会公共卫生委员会特组营养委员会发表报告《中国民众最低限度之营养需要》，次年在《中华医学杂志》刊出英文版，为战时的膳食供给提供依据。研究者指出，城市市民对身体健康的关切和对新食物的好奇，推动了国家主导的膳食改良运动，它在抗日战争期间达到高潮，并延续到1950年代；营养与厨房卫生被联系在一起，讲究营养成了个人参与“进步”的一种方式。1946年12月，中国生理学会的营养学者成立了第一个中国营养学会，并创办《中国营养学杂志》（参见“豆浆成为‘摩登饮品’”）。",
  "src": [S("Experimental Biology and Medicine：中国营养学发展史（1926年生理学会、1946年营养学会）", "https://www.ebm-journal.org/journals/experimental-biology-and-medicine/articles/10.3181/00379727-171-41468/full"), S("Wikipedia: Daisy Yen Wu（严彩韵与吴宪合写第一部中文营养学教科书）", "https://www.wikipedia.org/wiki/Daisy_Yen"), S("Taylor & Francis（2022）：1930年代中国科学家对饮食的历史化与营养政策；中华医学会1938年报告", "https://informahealthcare.com/doi/full/10.1080/18752160.2022.2096815"), S("Modern Asian Studies（2015）：Patriots' Scientific Diet——中国的营养科学与膳食改良运动（1910s—1950s）", "https://www.cambridge.org/core/journals/modern-asian-studies/article/patriots-scientific-diet-nutrition-science-and-dietary-reform-campaigns-in-china-1910s1950s/1E116B2BB756BF5EE9075F856F9375B2"), S("Asia Pacific Perspectives（2021）：营养成为厨房卫生的身体对应物", "https://jayna.usfca.edu/asia-pacific-perspectives/journal/asia-pacific-perspectives/v17n1/yu.html")]},
 {"name": "自留地与农村集市贸易的恢复", "cat": "蔬菜", "era": "计划经济时期", "year": 1961, "when": "1960年起重开自由市场；1961—1962年“农业六十条”", "origin": "本土",
  "place": "全国农村", "lng": 112.98, "lat": 28.19,
  "text": "“大跃进”和人民公社化运动之后，加上1959年起的自然灾害，粮食连年歉收：据统计，1958年全国粮食总产量约20000万吨，1959年降到17000万吨，1960年再降到14350万吨。饥荒中城乡口粮都很紧张，黑市食品交易活跃、价格高昂。作为缓解饥荒、应对黑市的举措，1960年当局决定重新开放农村自由市场，起初管理相对宽松。1961年，中央在调查研究基础上制定《农村人民公社工作条例（修正草案）》，即“农业六十条”，划定了社员家庭副业的范围：自留地一般占生产队耕地面积的5%到7%，归社员家庭使用，长期不变；自留地、饲料地和开荒地合计一般可占5%到10%，最多不超过15%；社员还可以从事编织、缝纫等家庭手工业和采集、渔猎、养蚕、养蜂等副业。研究者认为，“农业六十条”基本稳定了农村局势。随着危机缓解，打击“投机倒把”又被提上日程，部分在自由市场贩运获利的人成为打击对象，随后“四清”和“文革”先后发生（参见“统购统销”“公共食堂”“供销合作社”）。",
  "note": "1959—1961年粮食危机的成因，官方表述为自然灾害与工作失误共同造成，学界对两者分量有很大争议。",
  "src": [S("上海财经大学学报（伍山林）：“农业六十条”关于自留地与家庭副业的规定", "https://qks.shufe.edu.cn/j/PDFFull/A160824003295.pdf"), S("重庆工商大学学报（2009）：“农业六十条”的制定与1958—1960年粮食产量", "https://journal.ctbu.edu.cn/sk/cqgssk/article/pdf/20090121"), S("哈佛大学：“打击投机”——大饥荒后自由市场的重开与管理（1960—1963）", "https://histecon.fas.harvard.edu/china_markets/xiaocai.html")]},
 {"name": "农业学大寨", "cat": "主食", "era": "计划经济时期", "year": 1964, "when": "1964年发出号召，历时约15年", "origin": "本土",
  "place": "山西昔阳大寨村", "lng": 113.70, "lat": 37.61,
  "text": "大寨是太行山腹地的小山村，依虎头山而建，旧时被称为“穷山恶水”。1963年8月初，一场暴雨连下七天七夜，全村800多亩土地中有139亩梯田被冲平，41亩庄稼被沙土掩埋，其余620亩几近绝收，80户人家有78户无家可归。重建中，以陈永贵为首的大寨党支部提出“三不要”（不要救济物资、救济粮、救济款）和“三不少”（粮食亩产、群众口粮、上交公粮都不少），郭凤莲当时不满17岁，担任“铁姑娘队”队长。大寨靠人力开山造田、修筑抗旱防涝的梯田、远距离引水灌溉，1964年毛泽东发出“农业学大寨”的号召，大寨成为全国农业的一面旗帜，被作为标本推广了约15年。不过，不少地方盲目学大寨，特别是政治挂帅、违反自然规律和经济规律的做法，给农业生产带来了很大破坏；改革开放后，陈永贵等人逐渐离开领导岗位，大寨人也开始变革转型，从“政治品牌”走向“经济品牌”（参见“从‘北大荒’到‘北大仓’”）。",
  "note": "大寨的粮食产量和“自力更生”程度，改革开放后有许多质疑和反思，包括产量数字是否属实、是否得到外部大量支援等，各方说法不一；本条只采用当事人口述与权威媒体的概括。",
  "src": [S("中国经济周刊（2009）：1964年农业学大寨——郭凤莲口述", "https://paper.people.com.cn/zgjjzk/html/2009-09/28/content_355711.htm"), S("chineseposters.net：Dazhai（大寨宣传画与运动背景）", "https://chineseposters.net/themes/dazhai"), S("Wikipedia: Learn from Dazhai in agriculture", "https://en.wikipedia.org/wiki/Learn_from_Dazhai_in_agriculture")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
