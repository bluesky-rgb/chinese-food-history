#!/usr/bin/env python3
"""第二十七轮：扩写过短条目（葡萄、螃蟹、汤圆、馄饨、包子与馒头、《饮膳正要》），补出处。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
UP = {

 "葡萄": dict(
  text="中国本来就有多种野葡萄，《诗经》里的“葛藟”“薁”都是。今天广泛栽培的欧亚种葡萄则来自西域：《史记·大宛列传》说大宛人用葡萄酿酒，富人藏酒上万石，“汉使取其实来，于是天子始种苜蓿、蒲陶肥饶地”，后来离宫别观旁“尽种葡萄、苜蓿极望”。不过葡萄和葡萄酒在很长时间里都是稀罕物：东汉末孟佗送宦官张让一斛葡萄酒，就换来凉州刺史的官职；魏文帝曹丕专门下诏称赞葡萄；唐初宰相陈叔达在御宴上把葡萄留下带给母亲。唐代西凉州葡萄酒很有名，葡萄纹也成了织锦、铜镜上最常见的纹样之一。",
  note="《史记》只说“汉使”带回葡萄种子，并没有说是张骞本人；“张骞带回葡萄”是后来的说法。",
  add=[S("澎湃新闻：牧草之王苜蓿（《史记·大宛列传》原文）", "https://m.thepaper.cn/newsDetail_forward_30762732"),
       S("澎湃新闻：吐不吐葡萄皮都要知道的历史（《诗经》葛藟与薁）", "https://www.thepaper.cn/newsDetail_forward_22019490"),
       S("澎湃新闻：孟佗以葡萄酒一斛得凉州刺史与曹丕葡萄诏", "https://www.thepaper.cn/newsDetail_forward_9758365"),
       S("海峡都市报：葡萄名称由来与唐初陈叔达带葡萄", "https://hxdsb.fjdaily.com/pc/att/202408/08/d2c77725-fa68-4d7a-9f01-bcd52fcf5da8.pdf"),
       S("人民周刊：唐代的葡萄纹与葡萄诗", "https://paper.people.com.cn/rmzk/html/2017-10/13/content_1810615.htm")]),
 "螃蟹": dict(
  when="新石器时代已食蟹，东晋起成为文人风雅",
  text="上海崧泽、浙江良渚等新石器遗址出土过大量河蟹壳，吃蟹的历史远比文献早。《周礼》郑玄注提到“青州之蟹胥”，是把蟹捣碎腌成的蟹酱；北魏《齐民要术》有“蟹藏法”。东晋毕卓说愿“右手持酒杯，左手持蟹螯”过一生，持螯饮酒从此成了文人雅事。隋炀帝到江都时，吴中进贡糟蟹、糖蟹，壳上贴金镂龙凤花纹。宋代蟹菜多了炒蟹、酒蟹、酒泼蟹等，高似孙还写了《蟹略》；但北方内陆少见螃蟹，沈括说关中人怕它，拿蟹壳挂在门上驱疟疾。明清江南流行定期聚会的“蟹会”，出现了专门拆蟹的“蟹八件”；李渔自称“以蟹为命”，每年先存一笔“买命钱”。",
  add=[S("澎湃新闻：谁是第一个吃螃蟹的人（崧泽、良渚蟹壳与青州之蟹胥）", "https://m.thepaper.cn/newsDetail_forward_24931540"),
       S("我们的中国故事：中国人品蟹历史（蟹藏法、隋炀帝镂金龙凤蟹）", "https://www.ourchinastory.com/cn/10781"),
       S("海峡都市报：唐宋糖蟹、糟蟹与李渔“以蟹为命”", "https://hxdsb.fjdaily.com/pc/att/202310/10/30a426ba-0f8b-46cd-91cf-59386116e8e4.pdf"),
       S("禁书网（转载）：沈括“关中无螃蟹”与高似孙《蟹略》", "https://www.bannedbook.org/bnews/lifebaike/20171113/855020.html")]),
 "汤圆（浮元子）": dict(
  text="北宋《岁时杂记》记京城人“煮糯为丸，糖为臛，谓之圆子”，这就是汤圆的前身。宋代元宵节吃圆子成为习俗，《武林旧事》说最有名的是“乳糖圆子”，用黑芝麻、猪油、白糖作馅，和今天的宁波汤圆最像；南宋周必大写过《元宵煮浮圆子》，“星灿乌云里，珠浮浊水中”。北方的元宵相传起于元大都的糕点铺，为了做得快首创摇制法；明代刘若愚记载做法是糯米细粉，核桃仁、白糖、玫瑰作馅，“洒水滚成，如核桃大”，因正月十五吃而直接叫“元宵”。从此北方“滚”元宵、南方“包”汤圆，元宵皮松、馅多为甜口，汤圆皮滑、馅可甜可咸。",
  note="汤圆起源于宋代明州（宁波）的说法流传很广，但缺少宋代文献直接证明。",
  add=[S("我们的中国故事：“元宵”和“汤圆”由来大不同（《岁时杂记》与刘若愚记载）", "https://www.ourchinastory.com/cn/13969"),
       S("光明网（浙江日报）：元宵佳节话汤圆（乳糖圆子、周必大诗）", "https://m.gmw.cn/2023-02/05/content_1303273123.htm"),
       S("新华网：元宵是“滚”出来的，汤圆是“包”出来的（元大都首创摇制法）", "https://www.news.cn/20240224/84fa58d5d0184d1684e68db966e23744/c.html"),
       S("凤凰网：元宵和汤圆有何不同", "https://news.ifeng.com/c/8gueDhRlC2K")]),
 "馄饨": dict(
  text="“馄饨”的名字和上古神话里的“混沌”同源，三国魏张揖《广雅》已有“馄饨，饼也”。北齐颜之推说当时的馄饨“形如偃月，天下通食”，形状像半月，其实就是早期的饺子，煮熟后连汤一起吃，河南、陕西至今还有吃带汤饺子的习惯。唐代馄饨和饺子渐渐分开：段成式《酉阳杂俎》记长安萧家馄饨是“衣冠名食”，汤撇去油后可以煮茶；新疆吐鲁番阿斯塔那唐墓则出土了月牙形的饺子实物。南宋《武林旧事》记载的馄饨有上百种做法，宋代起京城冬至多吃馄饨。今天四川叫抄手，广东叫云吞，福建叫扁食，江浙还有元宵吃馄饨的习俗。",
  add=[S("中国作家网（北京青年报）：饺子是怎么诞生的（《广雅》“馄饨，饼也”）", "https://www.chinawriter.com.cn/n1/2024/0205/c442005-40173797.html"),
       S("关键评论网：《颜氏家训》形如偃月与阿斯塔那唐墓饺子", "https://www.thenewslens.com/article/152632"),
       S("关键评论网：唐代长安萧家馄饨，汤可煮茶", "https://www.thenewslens.com/article/115093"),
       S("中新网：四川抄手、广东云吞、福建扁食", "https://www.chinanews.com/zhuanzhu/2001-06-07/570.html"),
       S("澎湃新闻：馄饨与“混沌”（李约瑟）", "https://www.thepaper.cn/newsDetail_forward_1304595"),
       S("澎湃新闻：江南元宵吃馄饨与《武林旧事》百种馄饨", "https://www.thepaper.cn/newsDetail_forward_21808017"),
       S("新京报：《岁时广记》京师人家冬至多食馄饨", "https://www.bjnews.com.cn/detail/157697917315065.html")]),
 "包子与馒头": dict(
  when="晋代有“曼头”，宋代出现“包子”之名",
  text="古代凡是面食都叫“饼”，蒸的叫“蒸饼”。西晋何曾讲究到蒸饼上不裂开十字就不吃，后赵石虎爱吃夹干枣、核桃的蒸饼；晋代卢谌《祭法》已有“曼头”作祭品。唐代武周时侍御史侯思止让厨子做“笼饼”时少放葱多放肉，被人叫作“缩葱侍御史”；五代汴梁的张手美家伏日卖“绿荷包子”。宋代“包子”之名流行起来：仁宗生日赏群臣包子，书上注明“即馒头别名”；王安石爱边看书边吃羊肉包子；《东京梦华录》《梦粱录》记有诸色包子、蟹肉包儿等。蒸饼因避宋仁宗赵祯的讳，改叫“炊饼”，就是《水浒传》里武大郎卖的。直到清代，北方才把无馅的叫馒头、有馅的叫包子，南方至今常把包子叫馒头。",
  note="诸葛亮以面做人头代替“蛮头”祭河神的故事出自宋代《事物纪原》，魏晋史籍并无记载；学者高启安认为“馒头”一词可能来自佛经中食物名“曼提罗”的音译。",
  add=[S("环球网（中新网）：王仁湘谈馒头与包子（何曾、石虎蒸饼、玉尖面、绿荷包子）", "https://china.huanqiu.com/article/9CaKrnK1ARS"),
       S("澎湃新闻：古人吃的是什么包子（缩葱侍御史、王安石羊肉包子）", "https://www.thepaper.cn/newsDetail_forward_1377519"),
       S("澎湃新闻：小包子也有大学问（卢谌《祭法》曼头、清代南北分称）", "https://m.thepaper.cn/baijiahao_18474306"),
       S("中国作家网（光明日报）：宋代文学中的面食（蒸饼避讳改炊饼）", "https://www.chinawriter.com.cn/n1/2026/0321/c442005-40686093.html"),
       S("环球网：“馒头”或源自佛经“曼提罗”", "https://china.huanqiu.com/article/9CaKrnK0mTN")]),
 "《饮膳正要》": dict(
  when="1330年（元天历三年）进呈",
  text="忽思慧是元朝宫廷的饮膳太医，1330年把《饮膳正要》进呈元文宗；序言说这本书是从忽必烈时代就开始积累的成果。全书三卷，前两卷收录两百多种汤羹和菜点方子，夹着饮食养生的建议，第三卷记述两百多种食物和一百多种药用植物的性味功效。书中融合了汉地、蒙古和阿拉伯的饮食与医学知识，大量菜肴以羊肉、乳制品为主，也记有“水晶角儿”等面点，被一些研究者称为世界上最早的营养学专著之一。元代原刻本已经失传，今天的版本都源自明代1456年的刻本。",
  add=[S("Wikipedia：Yinshan zhengyao（1330年进呈，1456年明刻本）", "https://en.wikipedia.org/wiki/Yinshan_zhengyao"),
       S("Medievalists.net：14世纪的《饮膳正要》与“食物即药”", "https://www.medievalists.net/2024/09/medieval-remedies-for-modern-ailments-can-a-14th-century-text-reshape-healthcare"),
       S("Project MUSE：A Soup for the Qan 书评（三卷结构、羊肉与乳制品）", "https://muse.jhu.edu/article/49659"),
       S("关键评论网：《饮膳正要》记“水晶角儿”等", "https://www.thenewslens.com/article/152632")]),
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






