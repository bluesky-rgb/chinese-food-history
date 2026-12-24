#!/usr/bin/env python3
"""第九十三次复查：畜牧“兔”补汉代白兔献瑞与兔苑，“驴”补明清华北的驴。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "husbandry.json"
H = json.loads(P.read_text(encoding="utf-8"))
ADD = {
 "兔": {"year": -6, "when": "西汉建平元年（前6）起，历代屡有进献白兔", "title": "白兔献瑞与兔苑里的野兔",
        "text": "古人把罕见的白兔视为祥瑞：据记载，西汉建平元年和东汉元和三年、永康元年，地方百姓三次捕获白兔献给皇帝；据记载唐武德年间浮山县多次出现白兔，唐高祖下旨将浮山县改名神山县。考古学者袁靖等指出，明代以前的文献中虽然有大量关于兔的记载，考古上也见到兔笼、兔苑之类的设施，但兔子主要是狩猎和娱乐对象，人对它的控制很宽松，文献所载多为野兔；那些献瑞的白兔，从动物学看可能是白化或季节性换白毛的野兔，并非驯化的家兔。中国本土的野兔胆小、在饲养条件下难以繁殖，不适合驯化，所以家兔要到明代才从外部引入（参见本专题“家兔从欧洲传入”）。",
        "place": "长安（西汉都城）", "lng": 108.9, "lat": 34.3,
        "src": [{"title": "中国社会科学网（2023）：社科圆桌——考古学者追寻兔的足迹（袁靖等）", "url": "https://www.cssn.cn/skgz/bwyc/202301/t20230120_5584263.shtml"},
                {"title": "中国新闻网（2023）：兔文化古今梳略（《汉书》三次献白兔）", "url": "https://www.chinanews.com.cn/cul/2023/01-20/9939458.shtml"},
                {"title": "爱思想：乔忠延《漫谈中国文化里的兔》（唐武德年间浮山白兔）", "url": "https://www.aisixiang.com/data/140200.html"}]},
 "驴": {"year": 1600, "when": "16世纪至20世纪中叶", "title": "华北村庄与城市里的驴",
        "text": "发表在《泰东》（Asia Major）2017年第30卷第2期的一篇研究指出，驴在明清和民国时期中国人的日常生活中十分重要，却长期没有得到学术关注。在种小麦、偏好用马科牲畜的华北，驴和骡是村庄生活的中心，在农业耕作、交通运输和商业中承担多种角色，也是城市街景里常见的风景；驴还频繁出现在文学、绘画和宗教中。唐代以来“驴背诗思”成为画家钟爱的题材，明代徐渭《骑驴图》、清代黄慎《驴背诗思图》都以文人骑驴为题。",
        "place": "华北平原", "lng": 115.5, "lat": 37.5,
        "src": [{"title": "Asia Major 30.2（2017）：The Donkey in Late-Imperial and Modern North China", "url": "https://cris.tau.ac.il/en/publications/the-donkey-in-late-imperial-and-modern-north-china/"},
                {"title": "澎湃新闻：驴背诗思——历代画家笔下的骑驴图", "url": "https://m.thepaper.cn/baijiahao_26758465"}]},
}
for h in H:
    m = ADD.get(h["animal"])
    if m and not any(x["title"] == m["title"] for x in h["milestones"]):
        h["milestones"].append(m)
        h["milestones"].sort(key=lambda x: x["year"])
P.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
