#!/usr/bin/env python3
"""第十七轮：畜牧专题补节点（羊、家禽、蜜蜂）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
add = {
 "羊": [
  {"year": 1972, "when": "1950—1970年代", "title": "自己育成细毛羊", "text": "新中国初期毛纺业只能靠进口细羊毛。1955年起，刘守仁在新疆石河子紫泥泉种羊场用苏联阿尔泰细毛羊改良本地毛粗色杂的哈萨克羊，听从牧工建议把冬季产羔改为春季产羔，大大提高羔羊成活率；1972年军垦细毛羊在北京展出。后来又育成“中国美利奴（新疆军垦型）”。",
   "place": "新疆石河子", "lng": 86.03, "lat": 44.3,
   "src": [S("中新社：“中国细毛羊之父”刘守仁", "https://www.chinanews.com.cn/dxw/2023/06-17/10026858.shtml"),
           S("刘守仁自述（中国工程院）", "https://www.cae.cn/cae/html/files/2013-04/27/20130427164149771814935.pdf")]},
  {"year": 2003, "when": "2003年起", "title": "退牧还草与舍饲", "text": "为遏制草原退化，国家实施“退牧还草”工程：草原围栏，有的季节性休牧，有的休牧五到十年，有的永久禁牧，牧民转向圈舍饲养。研究也指出，这些政策的生态和社会效益有被高估之处，生态移民后部分牧民收入下降、开销增加。",
   "note": "工程启动时间有2003年、2004年两种说法。",
   "place": "内蒙古、青藏高原等牧区", "lng": 111.7, "lat": 40.8,
   "src": [S("中外对话：重建草原？", "https://dialogue.earth/zh/?p=39988"),
           S("草业学报2025：羌塘草原围封研究（退牧还草工程背景）", "https://cjournal.hep.com.cn/1004-5759/CN/PDF/10.11686/cyxb2025021")]},
 ],
 "家禽": [
  {"year": 1873, "when": "1873年", "title": "北京鸭远渡重洋", "text": "旅居中国的美国人詹姆士把15只北京鸭带上船，航行124天到达美国，活下来9只；北京鸭随后传入欧洲，占领欧美肉鸭市场。1950年代末英国樱桃谷农场以北京鸭为基础育成生长快、瘦肉多的樱桃谷鸭，后来又卖回中国，一度占据国内肉鸭种源的大头。",
   "note": "英文资料另记1872年已有北京鸭被带到英国。",
   "place": "北京", "lng": 116.4, "lat": 39.9,
   "src": [S("中国社会科学网：侯水生院士谈北京鸭与樱桃谷鸭", "https://www.cssn.cn/ztzl/yyxc/kjzg/sdkp/news/202406/t20240625_5760971.shtml")]},
  {"year": 2017, "when": "2017年", "title": "樱桃谷鸭“回家”", "text": "中国是全球最大的鸭肉生产和消费国，但樱桃谷鸭的种源和技术长期在外国公司手里。2017年北京首农股份全资收购英国樱桃谷农场，此后育种精确度和种鸭产能大幅提升；同时自主培育的“南口1号”“京典北京鸭”等烤鸭专用品系占了国内高档烤鸭种的大部分市场。",
   "place": "北京", "lng": 116.4, "lat": 39.9,
   "src": [S("新华社：“出海”150年归来6年的“海归鸭”", "https://cn.chinadaily.com.cn/a/202310/05/WS651e6e46a310936092f24b06.html"),
           S("人民日报海外版：北京鸭品种回家", "https://paper.people.com.cn/rmrbhwb/html/2019-06/28/content_1933072.htm")]},
 ],
 "鱼与水产": [
  {"year": 2022, "when": "2022年5月", "title": "养殖工船“国信1号”", "text": "全球首艘10万吨级养殖工船在青岛交付，船长249.9米，15个养殖舱、近9万立方米水体，从50米深处不断换入海水，在黄海、东海、南海之间游弋养大黄鱼、石斑鱼等，设计年产3700吨；起捕到冰鲜装箱全自动只需45分钟。“船载舱养”让海水养殖从近岸走向深远海。",
   "place": "山东青岛", "lng": 120.38, "lat": 36.07,
   "src": [S("央视新闻：全球首艘10万吨级养殖工船交付运营", "https://news.bjd.com.cn/2022/05/20/10090561.shtml"),
           S("科技日报：这艘“航母”开到哪儿，哪儿就是渔场", "https://www.stdaily.com/web/stbd/2022-11/10/content_1906135.html")]},
 ],
 "马": [
  {"year": -100, "when": "汉代已有记载", "title": "马奶酒", "text": "草原牧民用鲜马奶发酵酿成酒精度很低、醇香微酸的马奶酒（蒙古语“其格”，也叫酸马奶），《史记·匈奴列传》已写到匈奴人以马奶为美食。元代宫廷宴会用马奶酒犒赏功臣，《饮膳正要》视为滋补品；至今仍是蒙古族、哈萨克族夏季待客和祭祀的饮品。",
   "place": "内蒙古锡林郭勒", "lng": 116.05, "lat": 43.93,
   "src": [S("新浪：马奶酒到底是酒还是奶", "https://sports.sina.cn/others/mashu/horsefashion/2020-01-16/detail-iihnzahk4490360.d.html?vt=4"),
           S("澎湃：哈萨克族奶制品——马奶酒", "https://m.thepaper.cn/baijiahao_22986863")]},
  {"year": 2010, "when": "2000年代起", "title": "从役马到马产业", "text": "农业机械化后，马不再是主要畜力，牧区转向养马产奶、马术旅游和良种繁育。2003年新疆昭苏获“中国天马之乡”称号，2010年锡林郭勒盟获“中国马都”称号；2020年国内发出第一张酸马奶生产许可证，传统马奶开始走向工厂化生产。",
   "place": "新疆昭苏", "lng": 81.13, "lat": 43.16,
   "src": [S("天山网（环球网）：昭苏马产业", "https://china.huanqiu.com/article/9CaKrnK33xu"),
           S("人民日报民生周刊：锡林浩特奶食与“中国马都”", "https://paper.people.com.cn/mszk/html/2024-06/10/content_26064708.htm"),
           S("中国日报网：国内首张酸马奶生产许可证", "https://cn.chinadaily.com.cn/a/202004/20/WS5e9d3284a310c00b73c78444.html")]},
 ],
 "蜜蜂": [
  {"year": 1810, "when": "清嘉庆、道光间", "title": "郝懿行《蜂衙小记》", "text": "山东栖霞学者郝懿行（1757—1825）一生留心草木虫鱼，除训诂名著外，还写了专记蜜蜂的一卷小书《蜂衙小记》，以及《燕子春秋》《记海错》等动物笔记。“蜂衙”指蜂群早晚聚集如官员排衙。",
   "place": "山东栖霞", "lng": 120.85, "lat": 37.33,
   "src": [S("搜狐：郝懿行与《蜂衙小记》", "https://www.sohu.com/a/356759332_160261"),
           S("中国历代人物传记资料库：郝懿行著作", "https://input.cbdb.fas.harvard.edu/basicinformation/30309/texts")]},
 ],
}
n = 0
for a in H:
    ms = a["milestones"]; titles = {m["title"] for m in ms}
    for m in add.get(a["animal"], []):
        ms[:] = [x for x in ms if x["title"] != m["title"]]
        ms.append(m); n += 1
    ms.sort(key=lambda m: m["year"])
P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("added", n)
