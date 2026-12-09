#!/usr/bin/env python3
"""第十轮复查：油条、金华火腿、菠萝、公共食堂等。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
by = {f["name"]: f for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
fix = {
 "油条": dict(text="南宋《梦粱录》已记载临安有“油炸从食”，元杂剧里有“油炸骨朵”。清初刘廷玑《在园杂志》第一次写清了做法：盐水和面，扭成两股像粗绳，下热油炸黄，俗名“油炸鬼”。“油炸桧”的叫法和痛恨秦桧的传说有关，见于清人笔记；清末济南街头已有人卖，北方多叫“油炸鬼”。",
     src=[S("中国时报：油炸桧与油炸鬼的文献", "https://www.chinatimes.com/cn/newspapers/20190728000195-260508"),
          S("刘廷玑《在园杂志》卷一"), S("徐珂《清稗类钞》")]),
 "金华火腿": dict(text="用本地“两头乌”猪的后腿，在立冬到次年立春之间低温腌制，再经中温脱水、高温发酵，入伏后才出香成熟。一般认为唐代已有腌制，明代列为贡品；1905年在德国莱比锡博览会获金奖，又有1915年巴拿马博览会获奖的说法。2008年金华火腿腌制技艺列入国家级非遗。",
     note="起源年代说法不一，一般认为唐代出现、宋代兴盛。",
     src=[S("中国非物质文化遗产网：火腿制作技艺（金华火腿腌制技艺）", "https://www.ihchina.cn/project_details/14654.html"),
          S("Wikipedia：Jinhua ham（1915年巴拿马博览会）", "https://en.wikipedia.com/wiki/Jinhua_ham")]),
 "菠萝": dict(when="16—17世纪",
     text="原产南美巴西一带，16世纪由葡萄牙人带到东方，16世纪末至17世纪在中国南方种植开来。广东、港澳一带叫“菠萝”，福建、台湾叫“凤梨”，说是顶上的叶芽像凤头。两种叫法指的是同一种水果。",
     note="具体传入时间说法不一：有说1520—1540年间由葡萄牙人带到广东沿海，也有说16世纪末以后。",
     src=[S("国家生物信息中心：菠萝的地理分布", "https://ngdc.cncb.ac.cn/tcod/pineapple?lang=zh"),
          S("星岛日报：香港菠萝的来历", "https://www.stheadline.com/zh-hans/columnists/lifestyle/1887440/猛料阿Sir讲古香港菠萝"),
          S("中国热带农业科学院：菠萝和凤梨是同一种水果", "https://www.catas.cn/contents/8/216567.html")]),
 "公共食堂": dict(text="1958年人民公社化运动中，农村普遍兴办公共食堂，各家不再做饭，起初放开吃，后来粮食不够只得限量。1959—1961年全国经历了严重的饥荒。1961年6月中央发布的《农村人民公社工作条例（修正草案）》取消了公共食堂制。",
     src=[S("人民日报中国经济周刊：1958年人民公社化运动", "https://paper.people.com.cn/zgjjzk/html/2009-09/28/content_355709.htm"),
          S("党国英：关于1958年一个公共食堂的回忆", "https://www.aisixiang.com/data/16112.html"),
          S("Yang 1998：Communal Dining and the Chinese Famine of 1958–1961", "https://www.journals.uchicago.edu/doi/10.1086/452319")]),
 "大麦": dict(src=[S("Tang et al. 2025，Antiquity：阿里约3500年前的青稞", "https://discovery.ucl.ac.uk/id/eprint/10206464"),
                    S("科技日报：小麦、大麦、牛羊4000—5000年前传入西北", "https://m.gmw.cn/2026-09/04/content_1304559101.htm")]),
 "石磨与面粉": dict(src=[S("曾雄生、史晓雷：小麦如何走上中国人的餐盘（澎湃）", "https://www.thepaper.cn/newsDetail_forward_1334956")]),
}
for n, d in fix.items():
    f = by[n]; src = d.pop("src")
    have = {x["title"] for x in f.get("src", [])}
    f["src"] = f.get("src", []) + [x for x in src if x["title"] not in have]
    f.update(d)
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("updated", len(fix))
