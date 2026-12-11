#!/usr/bin/env python3
"""第二十一轮：扩写过短条目（芝麻、菠菜、花生、番茄、酱油），补出处。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
UP = {
 "芝麻（胡麻）": dict(
  text="古称胡麻，一般认为汉代以后经西域传入，既能当香料、做点心，又是重要的油料。不过古书里的“胡麻”有时也指亚麻，“芝麻”“胡麻”两个名字长期混用，给考证带来不少麻烦。芝麻的起源地有非洲、印度次大陆两种说法；考古上最早的芝麻种子出自印度河流域的哈拉帕遗址。中国境内确凿的实物见于新疆吐鲁番伯孜克里克千佛洞，一批距今约700年的白芝麻，可能是寺院僧人的油料。今天中国是世界芝麻四大主产国之一，也是最大的消费国。",
  note="起源地说法不一：河南省农科院芝麻基因组团队采非洲起源说，也有学者据考古材料主张印度次大陆驯化。",
  add=[S("中国油料作物学报2024：芝麻起源驯化研究与“芝麻”“胡麻”名称混淆", "https://search.napstic.cn/literature/periodical/010zgylzwxb202405001"),
       S("Bedigian等 2012，Economic Botany：吐鲁番伯孜克里克出土约700年前的芝麻", "https://www.doi.org/10.1007/S12231-012-9204-5"),
       S("河南省农业科学院：芝麻及野生近缘种基因组研究（起源于非洲，我国为最大消费国）", "https://www.hnagri.org.cn/upload/file/20231009/file_1696833808.docx"),
       S("食力foodNEXT（Nabhan）：芝麻在印度次大陆驯化与哈拉帕出土种子", "https://www.foodnext.net/life/culture/paper/5098248422")]),
 "菠菜": dict(
  text="贞观二十一年（647年）各国入贡，唐太宗下令详细记录其中少见的草木，《唐会要》记泥婆罗国（今尼泊尔）献“波稜菜”，这是菠菜传入的明确记录。菠菜约两三千年前在波斯一带开始栽培，经南亚、尼泊尔转到唐朝。唐人又有僧人从“颇陵国”带来种子的说法，也有学者认为“波稜”只是尼泊尔语里菠菜一词的音译。宋代苏轼写“雪底波棱如铁甲”，可见已是北方常见的冬春蔬菜；明代人把红根绿叶的菠菜叫“红嘴绿鹦哥”。",
  add=[S("中国作家网（北京晚报）：丝路飞来绿鹦哥", "https://www.chinawriter.com.cn/n1/2024/0614/c442005-40256884.html"),
       S("观察者网：贞观二十一年的朝贡与外来物种", "https://www.guancha.cn/guochun/2026_02_22_807687.shtml"),
       S("中国作家网（北京青年报）：苏轼“雪底波棱如铁甲”与“波棱国”之说", "https://www.chinawriter.com.cn/n1/2024/0813/c442005-40297747.html"),
       S("《太平广记》卷411“菠薐”（中国哲学书电子化计划）", "https://ctext.org/taiping-guangji/411/boleng")]),
 "花生": dict(
  year=1503, when="明弘治年间已见记载", place="江苏常熟（最早的方志记载）", lng=120.75, lat=31.65,
  text="花生原产南美，2014年全基因组测序证明它是两种南美野生花生杂交而成。16世纪葡萄牙、西班牙人把花生带到东南亚，与南洋来往密切的中国随后引种。目前公认最早的记载是明弘治十六年（1503年）《常熟县志》：“落花生，三月栽……花落在地，而子生土中，故名”，此后上海、苏州的方志也有记录。清代花生由东南移民带入四川等地，近代西式榨油机传入后，花生油打破了芝麻油、菜籽油的垄断，花生成为重要的油料作物和零食。",
  note="有人据《酉阳杂俎》认为唐代已有花生，日本学者指出书中所记“形如香芋”的植物与花生是两种东西；元末《饮食须知》的“落花生”记载也存在疑问。",
  add=[S("儒家网（吴钩）：花生传入早于1530年，弘治《常熟县志》已有记载", "https://www.rujiazg.com/article/14429"),
       S("人民周刊：花生在中国的传播史（2014年花生基因组测序）", "https://paper.people.com.cn/rmzk/html/2017-11/20/content_1826012.htm"),
       S("前田：中日落花生传播史中“落花生”的同定（京都大学）", "https://repository.kulib.kyoto-u.ac.jp/dspace/bitstream/2433/278644/1/nobunken_24_019.pdf"),
       S("农业考古2024：论花生在四川的引入、传播及其影响", "https://search.napstic.cn/literature/periodical/010nykg202401024"),
       S("新民周刊2026：美洲作物与西式榨油机（花生油打破芝麻、油菜垄断）", "https://img1.xinmin.cn/xmzk/2026-08-03/510803.pdf")]),
 "番茄": dict(
  when="明万历年间传入，1930年代起食用，1950年代大面积栽培", place="山西猗氏（今临猗，最早记载之一）", lng=110.77, lat=35.14,
  text="番茄原产南美安第斯山区，在墨西哥被驯化，哥伦布以后传遍世界。大约明万历年间传入中国，王象晋《群芳谱》叫它“蕃柿”，山西《猗氏县志》叫“西蕃柿”。传入后长期只当观赏植物零星种在城郊；1930年代营养学和“维他命”之说流行，老舍写文章说生吃还有一股“青气味儿”，番茄才渐渐上餐桌。1950年代起作为全国性蔬菜大面积栽培，番茄炒蛋成了家常菜；20世纪90年代中期起，中国番茄总产量一直居世界第一。",
  add=[S("澎湃新闻：番茄曾令人“望而生畏”？它是如何变成美食的", "https://m.thepaper.cn/baijiahao_18016897"),
       S("澎湃新闻：老舍的西红柿——维生素热与民国番茄食谱", "https://m.thepaper.cn/detail/28412216"),
       S("中国经济网（新浪）：洋柿子有了“中国芯”（产量居世界第一）", "https://cj.sina.com.cn/articles/view/1663612603/6328b6bb020023a2g")]),
 "酱油": dict(
  when="汉代有“清酱”，南宋始见“酱油”一词，清代普及",
  text="酱油是从豆酱里分出来的汁。东汉《四民月令》已提到“清酱”；北魏《齐民要术》记晒豆酱时表面渗出的“酱清”“豆酱清”，人们舀出来调味，这就是酱油的前身，书里还常用“豉汁”。北宋时酱油已与醋并列为两大调味料，“酱油”一词最早见于南宋林洪《山家清供》，用来拌嫩韭菜。明清出现专门的酱园，清代文献里的“酱油”记载远多于以前各代，成为上至皇帝下至百姓的日常调料。北方长期把酱油叫“清酱”，广东则发展出生抽、老抽。",
  add=[S("澎湃新闻：酱油的形成——醢、酱、酱清、豉汁到酱油", "https://www.thepaper.cn/newsDetail_forward_30582972"),
       S("现代食品科技2023：《齐民要术》酱清与《山家清供》“酱油”一词", "https://xdspkj.ijournals.cn/xdspkjen/article/pdf/20231236"),
       S("扬子晚报（李昕升访谈）：清代酱油消费与酱园经济", "https://www.yzwb.net/news/wsj/202501/t20250125_193868.html"),
       S("新京报：《齐民要术》中的豆酱与酱清", "https://www.bjnews.com.cn/detail/1781162734168630.html"),
       S("网易：清酱、豆油、生抽——中国酱油的三条脉络", "https://www.163.com/dy/article/L2RDUKRC055309B8.html")]),
}
n = 0
for f in foods:
    u = UP.get(f["name"])
    if not u: continue
    for k, v in u.items():
        if k != "add": f[k] = v
    have = {s.get("url") for s in f["src"]}
    f["src"] += [s for s in u["add"] if s["url"] not in have]
    n += 1
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("updated", n)
