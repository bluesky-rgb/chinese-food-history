#!/usr/bin/env python3
"""第一百零一次复查：单一来源条目“火边子牛肉与灯影牛肉”补达州、梁平两地说法与来源。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
OLD = "并获国家地理标志产品保护（参见"
NEW = ("并获国家地理标志产品保护。“灯影牛肉”这个名字还有别的出处之争：四川达州一带传说唐代元稹贬任通州（今达州）司马时品尝薄如透光的牛肉片而命名；"
       "据《达县商业志》和传承人介绍，清光绪二十二年（1896年），梁山县（今重庆梁平）人刘仲贵在达州经营烧腊卤肉，把牛肉切得极薄、改良腌烘工艺，挂在油灯前展示，透光如皮影戏幕布，由此得名。"
       "达州灯影牛肉制作技艺2007年列入四川省第一批非遗，1958年成立国营达县灯影牛肉厂，2015年通川灯影牛肉获批国家地理标志产品。"
       "重庆一方的资料则说，光绪年间梁平人率先制成灯影牛肉，1935年在成都展销会上获甲级奖。“灯影”指皮影戏，几地说法都强调肉片薄到能透光（参见")
SRCS = [{"title": "川观新闻（文旅达州）：达州灯影牛肉——元稹传说与刘仲贵", "url": "https://cbgc.scol.com.cn/news/7896264"},
        {"title": "肉类研究：软硬包装巴渝灯影牛肉的加工（梁平说、1935年获奖）", "url": "https://www.sciengine.com/doi/pdfView/0F812A61C90B447D89F30F20961110EC"}]
NOTE = "丁宝桢命名、元稹命名都属传说；自贡、达州、梁平三地对“灯影牛肉”的起源各有说法，本条并列介绍，不作判断。"
for f in foods:
    if f["name"] == "火边子牛肉与灯影牛肉":
        if "刘仲贵" not in f["text"]:
            f["text"] = f["text"].replace(OLD, NEW, 1)
        have = [s.get("url") for s in f["src"]]
        f["src"] += [s for s in SRCS if s["url"] not in have]
        f["note"] = NOTE
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("ok")
