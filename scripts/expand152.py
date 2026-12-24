#!/usr/bin/env python3
"""第一百五十二次扩充：沙河粉、桂发祥十八街麻花。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "沙河粉（河粉）", "cat": "主食", "era": "清", "year": 1862, "when": "清代后期创于广州沙河镇，有一百五十多年历史；2021年列入国家级非遗", "origin": "本土",
  "place": "广东广州沙河（今天河区）", "lng": 113.30, "lat": 23.14,
  "text": "沙河粉简称河粉，是用大米做的宽粉，因出自广州城东北郊的沙河镇（今属天河区）而得名。据广州市政府介绍，它始创于清代，已有一百五十多年历史。做法是把米浸泡后磨成米浆，摊薄蒸成粉皮，再切成宽条，成品洁白、薄而韧、爽滑有嚼劲。传统上用白云山的泉水和沙河附近出产的大米；后来泉水和米都不够用，第五代传人区又生改用其他山泉和开平的米。河粉可汤、可拌、可炒，干炒牛河最考验厨师的“镬气”，在海外中餐馆里叫“chow fun”。它也随华人传遍东南亚，印尼、马来西亚、新加坡叫“粿条（kway teow）”，泰国、越南也有相似的宽米粉。沙河粉制作技艺2021年6月列入国家级非物质文化遗产代表性项目名录（参见“肠粉”“桂林米粉”）。",
  "note": "民间流传清末沙河镇“义和居”樊阿香、樊官秀父子用九龙泉水创制沙河粉的故事，以及源自东江客家“粄”的说法，均见于自媒体，未见可靠史料。",
  "src": [S("广州市政府英文网（中国日报转载，2017）：Shahe fen（清代创制、一百五十多年历史）", "https://www.chinaservicesinfo.com/s/201711/22/WS5c12073b498eefb3fe46ebd6/shahe-fen.html"), S("广州日报花城+（2021）：沙河粉列入国家级非遗、第五代传人区又生", "https://huacheng.gz-cmc.com/pages/2021/10/11/defd06661b3d4602b4b186e500e646ee.html"), S("CGTN（2019）：Shahe rice noodles in Guangzhou（原料的变化）", "https://news.cgtn.com/news/2019-10-12/The-ULTIMATE-Chinese-Food-Tour-Shahe-rice-noodles-in-Guangzhou-KHEr9WYkGA/index.html"), S("Wikipedia：Shahe fen", "https://www.wikipedia.org/wiki/Hefen")]},
 {"name": "桂发祥十八街麻花", "cat": "名菜与小吃", "era": "民国", "year": 1927, "when": "1927年刘老八在天津东楼十八街开麻花铺；2014年列入国家级非遗", "origin": "本土",
  "place": "天津河西区（东楼十八街）", "lng": 117.22, "lat": 39.11,
  "text": "麻花由古代的油炸面食演变而来（参见“馓子（寒具）”）。天津的十八街麻花始创于1927年：出身面点世家的刘老八在海河西侧东楼村十八街开了一间麻花铺，字号“桂发祥”，因地处十八街而得名“十八街麻花”。为了与众不同，他在白面条和芝麻面条中间夹进一条含桂花、闽姜、桃仁、瓜条、青红丝等十几种小料的酥馅，创出什锦夹馅大麻花。它要经过发肥、熬糖、配料、制馅、和面、压条、搓制成型、炸制等20多道工序，讲究“三分紧、七分松”，因为炸得透、没有水分，酥脆香甜、久放不绵，能长期存放。1956年公私合营后成立桂发祥十八街麻花店。十八街麻花与狗不理包子、耳朵眼炸糕并称“天津三绝”，桂发祥是商务部首批认定的中华老字号，2014年桂发祥十八街麻花制作技艺列入国家级非遗；今天它是天津人买年货、外地游客带“天津礼物”的首选，公司已经上市（参见“狗不理包子”）。",
  "src": [S("中国非物质文化遗产网：桂发祥十八街麻花制作技艺", "https://www.ihchina.cn/project_details/14646"), S("新华网（2025）：“年货麻花”的新滋味", "https://www.news.cn/local/20250123/be1acbd2843b488fbcdf54130ddd7637/c.html"), S("中国证券报（2019）：桂发祥开拓创新赋能老字号（1927年刘老八）", "https://cs.com.cn/ssgs/gsxw/201907/t20190715_5968238.html"), S("去哪儿网游记：桂发祥什锦夹馅麻花与1956年公私合营", "https://touch.travel.qunar.com/bookElement/6790252/2449006-2")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
