#!/usr/bin/env python3
"""第十六轮复查：给最后5条无出处的食物条目补来源并修正说法。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
fix = {
 "鱼": dict(year=-6000, when="约8000—7000年前已大量食用",
     text="长江下游的先民很早就靠水吃水。余姚井头山遗址（距今8300—7800年）出土大量海贝壳和海鱼骨，还有木桨和芦苇编的鱼罩；河姆渡文化的田螺山遗址出土大量鱼骨，研究显示湿地捕鱼是当地日常食物的重要来源，乌鳢等鱼类最常见。",
     src=[S("新华网：走进浙江余姚井头山遗址", "https://www.news.cn/culture/20251225/d1193960febb43a595a0956d18ba33b0/c.html"),
          S("第四纪研究2021：田螺山遗址的动物资源利用", "https://html.rhhz.net/DSJYJ/20210127.htm")]),
 "甑与蒸": dict(when="约7000年前已有陶甑",
     text="甑是底部带孔的陶器，套在装水的釜或罐上，用蒸汽把食物蒸熟。河姆渡文化已出现夹炭黑陶的盆形甑；大约两千年后，长江下游出现甑和鼎连在一起的陶甗，后来又有青铜甗、蒸笼。到龙山文化时，黄河、长江流域都普遍使用甑。",
     note="最早陶甑的年代说法不一：有资料认为跨湖桥遗址约8000年前已有，河南博物院介绍河姆渡陶甑约在公元前4000年前后。",
     src=[S("《故宫文物月刊》：上古时代的蒸食用器", "https://www.airitilibrary.com/Article/Detail/P20160628001-199412-201609070054-201609070054-167-215"),
          S("河南博物院：编条纹黑陶甑", "https://www.chnmus.net/ch/collection/appraise/details.html?id=512151948633288768")]),
 "过桥米线": dict(
     text="用直径约30厘米的大陶碗盛滚烫的鸡汤、骨汤，表面一层油保温；先下生肉片、鹌鹑蛋、菊花，再下熟菜，最后把米线一头挑进汤里，取“过桥”之意。蒙自米线只用大米和水榨成，直径在2毫米以内。2014年蒙自过桥米线制作技艺列入国家级非遗。“秀才娘子送饭过桥”的故事流传很广。",
     note="起源只有民间传说，各家说法从“百余年”到“三百多年”不等。",
     src=[S("中国非物质文化遗产网：蒙自过桥米线制作技艺", "https://www.ihchina.cn/project_details/14760.html"),
          S("新华网：云南蒙自过桥米线锚定现代产业发展", "https://www.news.cn/politics/20250114/68ba58e5a2f748fe85593a5abdf35623/c.html")]),
 "西餐与面包": dict(
     text="上海开埠后，西餐随外侨传入，当时叫“番菜”或“大菜”。1860年礼查饭店开办，供应欧美西餐；1868年徐家汇的亨白花常被称为上海最早的西菜馆。四马路（今福州路）的一品香等番菜馆在晚清很出名，中国士绅也常去“吃大菜”。民国时西餐和面包房成为城市时尚。",
     src=[S("澎湃新闻：海派西餐那些事", "https://www.thepaper.cn/newsDetail_forward_2647089"),
          S("澎湃新闻：上海西餐分类与礼查饭店", "https://www.thepaper.cn/newsDetail_forward_7335477"),
          S("澎湃新闻：番菜馆一品香", "https://www.thepaper.cn/newsDetail_forward_9169011")]),
 "外卖与线上买菜": dict(
     text="移动支付普及后，外卖平台和生鲜电商迅速发展，“在家点餐”成为城市日常。截至2025年12月，全国网上外卖用户达6.30亿人；2026年6月起，外卖新规要求网店名称、地址与实体店一致，不设堂食的要标明“无堂食”。",
     src=[S("新华网：外卖新规6月实施", "https://www.news.cn/government/20260601/98865c759821432fa849152ac0eb84bc/c.html")]),
}
n = 0
for f in foods:
    if f["name"] in fix:
        f.update(fix[f["name"]]); n += 1
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("fixed", n, "unsourced", sum(1 for f in foods if not f.get("src")))
