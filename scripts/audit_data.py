#!/usr/bin/env python3
"""全库自检：只读检查 data/*.json，打印问题清单，不修改任何文件。

检查项：
- 食物条目：名称重复、类别/时期不在 meta 中、年份落在时期范围外、
  经纬度超出地图范围、正文过短、缺出处、出处 URL 格式不对、同条目内 URL 重复、
  多个条目共用同一坐标（仅提示）。
- 畜牧专题：slug 重复、节点经纬度超出范围、节点缺出处、URL 格式不对。
- 节日表：引用的食物名在 foods.json 中不存在。

用法：python3 scripts/audit_data.py
"""
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data"
foods = json.loads((D / "foods.json").read_text(encoding="utf-8"))
meta = json.loads((D / "meta.json").read_text(encoding="utf-8"))
hus = json.loads((D / "husbandry.json").read_text(encoding="utf-8"))

BOX = dict(w0=72, w1=136, s0=15, s1=54)  # 与 index.html 中的地图范围一致
URL = re.compile(r"^https?://[^\s]+$")
cats = {c["name"] for c in meta["categories"]}
eras = {e["name"]: (e["start"], e["end"]) for e in meta["eras"]}
issues = defaultdict(list)


def in_box(lng, lat):
    return BOX["w0"] <= lng <= BOX["w1"] and BOX["s0"] <= lat <= BOX["s1"]


def check_src(where, src):
    if not src:
        issues["缺出处"].append(where)
        return
    seen = Counter()
    for s in src:
        u = s.get("url")
        if u is None:
            continue  # 允许只有书名的出处
        if not URL.match(u):
            issues["URL格式"].append(f"{where}：{u}")
        if any(ord(c) > 127 for c in u) or " " in u:
            issues["URL含未编码字符（请用百分号编码）"].append(f"{where}：{u}")
        if any(b in u for b in ("epochtimes", "ntdtv", "secretchina", "aboluowang")):
            issues["来源属于约定排除的网站"].append(f"{where}：{u}")
        seen[u] += 1
    for u, n in seen.items():
        if n > 1:
            issues["同条目URL重复"].append(f"{where}：{u}")


# ---- 食物 ----
for name, n in Counter(f["name"] for f in foods).items():
    if n > 1:
        issues["名称重复"].append(f"{name} ×{n}")
NOT_DUP = {("茶", "酥油茶")}  # 人工确认过、并非重复的组合
def core(n):
    return re.sub(r"（.*?）", "", n)
for i, a in enumerate(foods):
    for b in foods[i + 1:]:
        if a["cat"] == b["cat"] and a["era"] == b["era"]:
            x, y = core(a["name"]), core(b["name"])
            if (x in y or y in x) and (a["name"], b["name"]) not in NOT_DUP and (b["name"], a["name"]) not in NOT_DUP:
                issues["疑似重复（同类别同时期、名称包含，请人工确认）"].append(f"{a['name']} / {b['name']}")
coords = defaultdict(list)
for f in foods:
    w = f["name"]
    if f["cat"] not in cats:
        issues["类别无效"].append(f"{w}：{f['cat']}")
    if f["era"] not in eras:
        issues["时期无效"].append(f"{w}：{f['era']}")
    else:
        a, b = eras[f["era"]]
        if not (a <= f["year"] <= b):
            issues["年份与时期不符"].append(f"{w}：{f['year']} 不在 {f['era']}（{a}～{b}）")
    if f.get("origin") not in ("本土", "外来"):
        issues["origin应为本土或外来"].append(f"{w}：{f.get('origin')}")
    if f.get("origin") == "外来":
        if not f.get("route") or f["route"] not in meta.get("routes", {}):
            issues["外来条目缺少有效传入路线"].append(f"{w}：{f.get('route')}")
        if not f.get("from"):
            issues["外来条目缺少来源地"].append(w)
    if not in_box(f["lng"], f["lat"]):
        issues["坐标超出地图"].append(f"{w}：{f['lng']},{f['lat']}")
    if len(f.get("text", "")) < 80:
        issues["正文过短"].append(f"{w}：{len(f.get('text',''))}字")
    check_src(w, f.get("src"))
    coords[(round(f["lng"], 2), round(f["lat"], 2))].append(w)
for k, v in coords.items():
    if len(v) >= 4:
        issues["同坐标条目较多（提示，页面会自动错开）"].append(f"{k}：{len(v)}条")

# ---- 畜牧 ----
for slug, n in Counter(a["slug"] for a in hus).items():
    if n > 1:
        issues["畜牧slug重复"].append(slug)
for a in hus:
    for m in a["milestones"]:
        w = f"{a['animal']}·{m['title']}"
        if not in_box(m["lng"], m["lat"]):
            issues["畜牧坐标超出地图"].append(f"{w}：{m['lng']},{m['lat']}")
        check_src(w, m.get("src"))
    for t in a["techniques"]:
        check_src(f"{a['animal']}·技术·{t['title']}", t.get("src"))

# ---- 节日 ----
names = {f["name"] for f in foods}
for fe in meta.get("festivals", []):
    for x in fe.get("foods", []):
        if x not in names:
            issues["节日引用了不存在的条目"].append(f"{fe['name']}：{x}")

# ---- 正文“（参见……）”引用的条目必须存在（单引号‘’视同双引号）----
_norm = lambda x: x.replace("‘", "“").replace("’", "”")
_nn = {_norm(n) for n in names}
for f in foods:
    t = f["text"]
    for m in re.finditer(r"（参见", t):
        end = t.find("”）", m.end())
        if end < 0:
            continue
        for it in re.split(r"”“", t[m.end():end + 1].strip("“”")):
            n = _norm(it)
            if n not in _nn and n + "”" not in _nn:
                issues["参见了不存在的条目"].append(f"{f['name']}：{it}")

# ---- 链接抽查覆盖（仅统计） ----
checked = set()
lcp = D / "linkcheck.json"
if lcp.exists():
    lc = json.loads(lcp.read_text(encoding="utf-8"))
    for day, v in lc.items():
        if day == "note":
            continue
        for st, urls in v.items():
            if st != "fixed":
                checked.update(urls)
allu = {s["url"] for f in foods for s in f["src"] if s.get("url")}
allu |= {s["url"] for a in hus for m in a["milestones"] for s in m["src"] if s.get("url")}
allu |= {s["url"] for a in hus for t in a["techniques"] for s in t.get("src", []) if s.get("url")}
plain_http = sorted(u for u in allu if u.startswith("http://"))

total = sum(len(v) for k, v in issues.items() if not k.startswith(("同坐标", "疑似重复")))
print(f"食物 {len(foods)} 条，畜牧 {len(hus)} 种 / {sum(len(a['milestones']) for a in hus)} 个节点，节日 {len(meta.get('festivals', []))} 个")
if not issues:
    print("未发现问题。")
for k, v in issues.items():
    print(f"\n【{k}】{len(v)}")
    for x in v[:60]:
        print("  -", x)
print(f"\n需处理的问题合计：{total}")
print(f"出处链接共 {len(allu)} 个，抽查记录中已核对 {len(allu & checked)} 个，尚未核对 {len(allu - checked)} 个（可运行 scripts/check_links.py 批量检查）")
if plain_http:
    print("仍为 http:// 的链接（网站可能不支持 https，仅提示）：", *plain_http, sep="\n  - ")
