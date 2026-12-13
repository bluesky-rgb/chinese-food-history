#!/usr/bin/env python3
"""从 data/foods.json 和 data/meta.json 生成 docs/ 下的全部 Markdown 文档。

用法：python3 scripts/build.py
改数据只改 data/ 里的 JSON，然后重新运行本脚本，不要手改 docs/。
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DOCS = ROOT / "docs"

foods = json.loads((DATA / "foods.json").read_text(encoding="utf-8"))
meta = json.loads((DATA / "meta.json").read_text(encoding="utf-8"))
hus = json.loads((DATA / "husbandry.json").read_text(encoding="utf-8"))
foods.sort(key=lambda f: f["year"])
eras = meta["eras"]
cats = meta["categories"]
era_slug = {e["name"]: e["slug"] for e in eras}
cat_slug = {c["name"]: c["slug"] for c in cats}

HEADER = "<!-- 本文件由 scripts/build.py 自动生成，请修改 data/ 下的 JSON 后重新生成 -->\n\n"


def cell(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def origin(f):
    if f["origin"] == "外来":
        return f"外来，来自{f['from']}" if f.get("from") else "外来"
    return "本土"


def srcs(m):
    if not m.get("src"):
        return ""
    return "（出处：" + "；".join(f"[{x['title']}]({x['url']})" if x.get("url") else x["title"] for x in m["src"]).replace("|", "\\|") + "）"


def entry(f, show_era=True, show_cat=True):
    bits = [f["when"]]
    if show_era:
        bits.append(f"[{f['era']}](../eras/{era_slug[f['era']]}.md)")
    if show_cat:
        bits.append(f"[{f['cat']}](../categories/{cat_slug[f['cat']]}.md)")
    bits.append(origin(f))
    if f.get("place"):
        bits.append(f"地点：{f['place']}")
    out = f"### {f['name']}\n\n*{' · '.join(bits)}*\n\n{f['text']}\n"
    if f.get("note"):
        out += f"\n> 注：{f['note']}\n"
    if f.get("src"):
        out += "\n出处：" + "；".join(f"[{x['title']}]({x['url']})" if x.get("url") else x["title"] for x in f["src"]) + "\n"
    return out + "\n"


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(HEADER + text.rstrip() + "\n", encoding="utf-8")


# 分期
for i, e in enumerate(eras):
    items = [f for f in foods if f["era"] == e["name"]]
    nav = []
    if i > 0:
        nav.append(f"← [{eras[i-1]['name']}]({eras[i-1]['slug']}.md)")
    nav.append("[返回目录](../../README.md)")
    if i < len(eras) - 1:
        nav.append(f"[{eras[i+1]['name']}]({eras[i+1]['slug']}.md) →")
    body = f"# {e['name']}（{e['range']}）\n\n{e['summary']}\n\n{' · '.join(nav)}\n\n"
    counts = {c["name"]: sum(1 for f in items if f["cat"] == c["name"]) for c in cats}
    body += "本期条目：" + "，".join(f"{k} {v}" for k, v in counts.items() if v) + f"，共 {len(items)} 条。\n\n"
    for c in cats:
        group = [f for f in items if f["cat"] == c["name"]]
        if not group:
            continue
        body += f"## {c['name']}\n\n" + "".join(entry(f, show_era=False, show_cat=False) for f in group)
    write(DOCS / "eras" / f"{e['slug']}.md", body)

# 分类
for c in cats:
    items = [f for f in foods if f["cat"] == c["name"]]
    body = f"# {c['name']}\n\n{c['intro']}\n\n[返回目录](../../README.md)\n\n"
    body += "| 年代 | 条目 | 时期 | 来源 |\n| --- | --- | --- | --- |\n"
    body += "".join(f"| {cell(f['when'])} | {cell(f['name'])} | {f['era']} | {cell(origin(f))} |\n" for f in items)
    body += "\n"
    for e in eras:
        group = [f for f in items if f["era"] == e["name"]]
        if group:
            body += f"## {e['name']}\n\n" + "".join(entry(f, show_era=False, show_cat=False) for f in group)
    write(DOCS / "categories" / f"{c['slug']}.md", body)

# 总时间线
body = "# 总时间线\n\n所有条目按年代排列。年代多为约数，史前部分以“距今”计。\n\n[返回目录](../README.md)\n\n"
body += "| 年代 | 条目 | 类别 | 时期 | 来源 | 要点 |\n| --- | --- | --- | --- | --- | --- |\n"
for f in foods:
    body += f"| {cell(f['when'])} | {cell(f['name'])} | [{f['cat']}](categories/{cat_slug[f['cat']]}.md) | [{f['era']}](eras/{era_slug[f['era']]}.md) | {cell(origin(f))} | {cell(f['text'])} |\n"
write(DOCS / "timeline.md", body)

# 外来食物
ext = [f for f in foods if f["origin"] == "外来"]
body = "# 外来食物一览\n\n中国餐桌上很多“家常”食物其实是外来的。大致有三次高峰：约4500年前从西方传入麦、牛、羊；汉唐经丝绸之路传入“胡”字头的作物；明清从美洲经海路传入玉米、番薯、辣椒等。\n\n[返回目录](../README.md)\n\n"
body += "| 年代 | 条目 | 类别 | 来自 |\n| --- | --- | --- | --- |\n"
body += "".join(f"| {cell(f['when'])} | {cell(f['name'])} | {f['cat']} | {cell(f.get('from', '—'))} |\n" for f in ext)
write(DOCS / "imports.md", body)


# 畜牧与养殖
for a in hus:
    body = f"# {a['animal']}：驯养与技术\n\n{a['lead']}\n\n[返回目录](../../README.md)\n\n## 关键技术\n\n"
    body += "".join(f"- **{t['title']}**：{t['text']}\n" for t in a["techniques"])
    body += "\n## 发展时间线\n\n| 年代 | 事件 | 地点 | 说明 |\n| --- | --- | --- | --- |\n"
    body += "".join(f"| {cell(m['when'])} | {cell(m['title'])} | {cell(m['place'])} | {cell(m['text'] + ('（注：' + m['note'] + '）' if m.get('note') else ''))}{srcs(m)} |\n" for m in a["milestones"])
    write(DOCS / "husbandry" / f"{a['slug']}.md", body)

# 菜系
body = "# 地方菜系\n\n各地风味在明清大体成型，但“菜系”一词1970年代才出现，“八大菜系”的说法最早见于1980年。\n\n[返回目录](../README.md)\n\n| 菜系 | 中心地区 | 成型 | 代表菜 | 说明 |\n| --- | --- | --- | --- | --- |\n"
body += "".join(f"| {c['name']} | {cell(c['place'])} | {cell(c['formed'])} | {cell(c['dishes'])} | {cell(c['text'])} |\n" for c in meta.get("cuisines", []))
write(DOCS / "cuisines.md", body)

# 误区
body = "# 常见误区\n\n[返回目录](../README.md)\n\n"
body += "".join(f"## ✗ {m['claim']}\n\n{m['fact']}\n\n" for m in meta["myths"])
write(DOCS / "myths.md", body)

# 文献与来源
body = "# 文献与来源\n\n[返回目录](../README.md)\n\n## 古代文献\n\n"
body += "".join(f"- **{b['title']}**：{b['note']}\n" for b in meta["books"])
body += "\n## 核对过的现代资料\n\n"
body += "".join(f"- [{s['title']}]({s['url']})\n" for s in meta["sources"])
body += "\n其余条目依据通行史料和教科书说法整理，没有逐条查对原始文献。引用前请自行核实；发现错误欢迎提 Issue 或 PR。\n"
write(DOCS / "sources.md", body)
fest = meta.get("festivals", [])
byname = {f["name"]: f for f in foods}
body = "# 节令食俗\n\n按一年的岁时顺序，列出条目库里与传统节日有关的食物。只收正文写明与该节日相关的条目。\n\n"
for fe in fest:
    body += f"## {fe['name']}（{fe['date']}）\n\n"
    for n in fe["foods"]:
        f = byname[n]
        body += f"- **{f['name']}**（{f['when']}）：{f['text']}\n"
    body += "\n"
write(DOCS / "festivals.md", body)
import math
cities = meta.get("cities", [])
body = "# 按城市浏览\n\n[返回目录](../README.md)\n\n把地图上标在同一城市一带的条目按年代串起来，看一座城市的饮食变迁。归入城市只表示条目的地图坐标在该城市附近，不代表一定起源于此（例如河西走廊一带多是经丝绸之路传入的作物）。\n\n"
for c in cities:
    near = sorted((f for f in foods if math.hypot(f["lng"] - c["lng"], f["lat"] - c["lat"]) <= c["r"]), key=lambda f: f["year"])
    if not near:
        continue
    body += f"## {c['name']}（{len(near)} 条）\n\n"
    body += "".join(f"- {f['era']} · {f['when']}：**{f['name']}**（{f['cat']}）\n" for f in near)
    body += "\n"
write(DOCS / "cities.md", body)
from collections import Counter as _C
_c = _C((f["era"], f["cat"]) for f in foods)
_cats = [c["name"] for c in meta["categories"]]
body = "# 覆盖情况\n\n[返回目录](../README.md)\n\n按“时期 × 类别”统计条目数，便于看出哪里还薄弱。数字为 0 或 1 的格子是今后优先补充的方向。\n\n"
body += "| 时期 | " + " | ".join(_cats) + " | 合计 |\n|" + "---|" * (len(_cats) + 2) + "\n"
for e in meta["eras"]:
    row = [_c[(e["name"], k)] for k in _cats]
    body += f"| {e['name']} | " + " | ".join(("**0**" if v == 0 else str(v)) for v in row) + f" | {sum(row)} |\n"
body += f"\n共 {len(foods)} 条。畜牧专题 {len(hus)} 种、{sum(len(a['milestones']) for a in hus)} 个节点另计。\n"
write(DOCS / "coverage.md", body)



# 当代数据
stats = json.loads((DATA / "stats.json").read_text(encoding="utf-8"))
body = "# 当代餐桌：数字里的变化\n\n1949年以来粮食、肉类、水产品产量的长期变化。单位万吨。\n\n[返回目录](../README.md)\n\n"
for s in stats["series"]:
    body += f"## {s['name']}\n\n| 年份 | 产量（{s['unit']}） | 说明 |\n| --- | --- | --- |\n"
    body += "".join(f"| {y} | {v} | {cell(s.get('notes', {}).get(str(y), ''))} |\n" for y, v in s["points"])
    body += "\n来源：\n\n" + "".join(f"- [{x['title']}]({x['url']})\n" for x in s["sources"]) + "\n"
f = stats["farmShare"]
body += f"## {f['name']}\n\n| 年份 | 占比 |\n| --- | --- |\n" + "".join(f"| {y} | {v}% |\n" for y, v in f["points"])
body += f"\n来源：{f['source']}\n\n**口径说明**：{stats['note']}\n"
write(DOCS / "stats.md", body)

body = "# 考古遗址\n\n出土早期食物证据的遗址，网页地图上可打开“考古遗址”图层查看。\n\n| 遗址 | 地点 | 年代 | 出土 | 出处 |\n|---|---|---|---|---|\n"
for t in meta.get("sites", []):
    body += f"| {t['name']} | {t['place']} | {t['age']} | {t['finds']} | " + "；".join(f"[{x['title']}]({x['url']})" for x in t["src"]) + " |\n"
write(DOCS / "sites.md", body)

# README 中的目录区块
readme = ROOT / "README.md"
text = readme.read_text(encoding="utf-8")
start, end = "<!-- TOC:START -->", "<!-- TOC:END -->"
toc = f"{start}\n\n**按时期**\n\n"
toc += "".join(f"- [{e['name']}](docs/eras/{e['slug']}.md)（{e['range']}）：{sum(1 for f in foods if f['era']==e['name'])} 条\n" for e in eras)
toc += "\n**按类别**\n\n"
toc += "".join(f"- [{c['name']}](docs/categories/{c['slug']}.md)：{sum(1 for f in foods if f['cat']==c['name'])} 条\n" for c in cats)
toc += "\n**畜牧与养殖**\n\n" + "".join(f"- [{a['animal']}](docs/husbandry/{a['slug']}.md)：{len(a['milestones'])} 个节点，{len(a['techniques'])} 项技术\n" for a in hus)
toc += f"\n**专题**\n\n- [总时间线](docs/timeline.md)：全部 {len(foods)} 条按年代排列\n- [外来食物一览](docs/imports.md)：{len(ext)} 条\n- [当代餐桌数据](docs/stats.md)：粮食、肉类、水产产量\n- [地方菜系](docs/cuisines.md)：{len(meta.get('cuisines', []))} 个\n- [考古遗址](docs/sites.md)：{len(meta.get('sites', []))} 处\n- [节令食俗](docs/festivals.md)：{len(meta.get('festivals', []))} 个节日\n- [覆盖情况](docs/coverage.md)：时期×类别统计，标出薄弱处\n- [按城市浏览](docs/cities.md)：{len(meta.get('cities', []))} 座城市的条目年表\n- [常见误区](docs/myths.md)\n- [文献与来源](docs/sources.md)\n- [复查记录](docs/audit.md)：已修正的问题与遗留事项\n\n{end}"
if start in text and end in text:
    text = text[: text.index(start)] + toc + text[text.index(end) + len(end):]
    readme.write_text(text, encoding="utf-8")

print(f"生成完成：{len(foods)} 条，{len(eras)} 个时期，{len(cats)} 个类别，{len(hus)} 种畜牧专题")
