#!/usr/bin/env python3
"""检查 data/ 下所有出处链接能否打开。

用法（在仓库根目录、能上网的电脑上运行，只需 Python 3，无需安装第三方库）：
    python3 scripts/check_links.py            # 检查全部链接
    python3 scripts/check_links.py --only-bad # 只打印有问题的链接

结果写到 docs/link-report.md，并在终端打印摘要。
说明：
- 有些网站会拒绝脚本访问（返回 403/429）或需要登录，这类链接用浏览器打开可能是正常的，报告里单独列为“可能被拦截”。
- 只有 404/410、域名解析失败、连接失败等才算“很可能已失效”。
"""
import json, re, ssl, sys, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"

def collect():
    urls = {}
    def add(u, where):
        if isinstance(u, str) and u.startswith("http"):
            urls.setdefault(u, []).append(where)
    for f in json.loads((D / "foods.json").read_text(encoding="utf-8")):
        for s in f.get("src", []):
            add(s.get("url"), "食物：" + f["name"])
    for a in json.loads((D / "husbandry.json").read_text(encoding="utf-8")):
        for m in a["milestones"]:
            for s in m.get("src", []):
                add(s.get("url"), f"畜牧：{a['animal']}·{m['title']}")
        for t in a.get("techniques", []):
            for s in t.get("src", []):
                add(s.get("url"), f"畜牧技术：{a['animal']}·{t['title']}")
    def walk(x, path):
        if isinstance(x, dict):
            for k, v in x.items(): walk(v, path + "/" + k)
        elif isinstance(x, list):
            for v in x: walk(v, path)
        else:
            add(x, "meta" + path)
    for name in ("meta.json", "stats.json"):
        p = D / name
        if p.exists(): walk(json.loads(p.read_text(encoding="utf-8")), name)
    return urls

CTX = ssl.create_default_context()

def check(url):
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, method=method, headers={"User-Agent": UA, "Accept-Language": "zh-CN,zh;q=0.9"})
        try:
            with urllib.request.urlopen(req, timeout=20, context=CTX) as r:
                return r.status, r.geturl()
        except urllib.error.HTTPError as e:
            if method == "HEAD" and e.code in (400, 403, 405, 429, 500, 501, 503):
                continue
            return e.code, url
        except Exception as e:
            if method == "HEAD":
                continue
            return "ERR " + type(e).__name__ + ": " + str(e)[:80], url
    return "ERR", url

def main():
    only_bad = "--only-bad" in sys.argv
    urls = collect()
    print(f"共 {len(urls)} 条链接，开始检查……")
    t = time.time()
    with ThreadPoolExecutor(max_workers=12) as ex:
        res = dict(zip(urls, ex.map(check, urls)))
    dead, blocked, ok = [], [], []
    for u, (code, final) in res.items():
        if code in (404, 410) or (isinstance(code, str) and re.search(r"(URLError|gaierror|ConnectionRefused|Name or service)", code)):
            dead.append((u, code))
        elif isinstance(code, int) and code < 400:
            ok.append((u, code))
        else:
            blocked.append((u, code))
    lines = ["# 链接检查报告", "", f"检查时间：{time.strftime('%Y-%m-%d %H:%M')}，共 {len(urls)} 条，用时 {time.time()-t:.0f} 秒。", "",
             f"- 正常：{len(ok)}", f"- 很可能已失效（404/410/无法连接）：{len(dead)}", f"- 可能被拦截或超时（请用浏览器复查）：{len(blocked)}", ""]
    for title, rows in (("很可能已失效", dead), ("可能被拦截或超时", blocked)):
        lines += [f"## {title}", ""]
        lines += [f"- `{c}` {u}  ——  {'；'.join(urls[u][:3])}" for u, c in rows] or ["（无）"]
        lines.append("")
    (ROOT / "docs" / "link-report.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"正常 {len(ok)}，很可能失效 {len(dead)}，可能被拦截 {len(blocked)}。详见 docs/link-report.md")
    if only_bad:
        for u, c in dead + blocked: print(c, u)

if __name__ == "__main__":
    main()
