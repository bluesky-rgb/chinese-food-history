#!/usr/bin/env python3
"""第八十四次复查：为油条、稻香村、茱萸补充较可靠的来源。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
def S(t, u): return {"title": t, "url": u}
ADD = {
 "油条": [S("人民文摘（2013）：油条为何两根一起炸与《清稗类钞》“油炸桧”", "https://paper.people.com.cn/rmwz/html/2013-08/01/content_1295198.htm"),
         S("汉典：油条（各地名称与“寒具”并非油条）", "https://www.zdic.net/hant/%E6%B2%B9%E6%9D%A1")],
 "稻香村：从苏州观前街到北京前门": [S("界面新闻：两个“稻香村”之间的月饼竞赛（1773年与1895年、商标诉讼十余年）", "https://m.jiemian.com/article/2476367.html"),
         S("中华网（2025）：南北稻香村商标纠纷与2018年两地法院判决", "https://m.tech.china.com/digi/articles/20251024/202510241752938.html")],
 "茱萸": [S("扬子晚报（2023）：山茱萸、食茱萸、吴茱萸之辨（食茱萸为辣椒传入前的辣味香料）", "https://www.yzwb.net/news/wsj/202310/t20231023_193461.html"),
         S("中国新闻网（2022）：古人何时开始偏爱茱萸（重阳所插为吴茱萸）", "https://www.chinanews.com.cn/cul/2022/10-02/9865590.shtml")],
}
EXTRA = {
 "稻香村：从苏州观前街到北京前门": "2018年，苏州工业园区法院判决北京稻香村在糕点类停用“稻香村”标识并赔偿115万元；同年北京知识产权法院则判决苏州稻香村停用并赔偿3000万元，双方均提起上诉。",
}
for f in foods:
    have = {x.get("url") for x in f["src"]}
    for s in ADD.get(f["name"], []):
        if s["url"] not in have:
            f["src"].append(s)
    e = EXTRA.get(f["name"])
    if e and e not in f.get("note", ""):
        f["note"] = f.get("note", "") + e
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("ok")
