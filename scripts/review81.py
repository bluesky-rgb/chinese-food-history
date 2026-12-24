#!/usr/bin/env python3
"""第八十一次复查：清除被排除网站的来源并替换；所有含非 ASCII 字符的 URL 统一百分号编码。可重复运行。"""
import json, urllib.parse
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
BAN = ("epochtimes", "ntdtv", "secretchina", "aboluowang")
def S(t, u): return {"title": t, "url": u}
ADD = {
 "胡床": [S("中时新闻网（刘海永《大宋饕客》节选）：宋代民间普遍使用桌椅，改变席地而坐", "https://www.chinatimes.com/opinion/20201201000001-262107")],
 "羊肉为尊": [S("扬子晚报（2023）：宋代人爱吃羊肉——神宗时宫廷每天1200多斤羊肉", "https://www.yzwb.net/news/wsj/202312/t20231221_193541.html"),
              S("儒家网（吴钩）：宋仁宗——一位忍饥挨饿的君主（夜想烧羊）", "https://www.rujiazg.com/article/12758")],
 "《茶经》": [S("中国非物质文化遗产网（光明日报，宋时磊）：《茶经》成书时间的四种说法", "https://www.ihchina.cn/luntan_details/27236.html"),
             S("新京报：761年《茶经》初稿与770年顾渚贡茶院", "https://m.bjnews.com.cn/detail/174545005919419.html")],
}
TXT = {
 "羊肉为尊": [("据记载，宋神宗熙宁十年（1077年）宫中和京城官府一年支出羊肉四十三万四千多斤，而同期宫廷全年的猪肉只有四千一百三十斤。",
             "宋神宗时宫廷每天要吃掉1200多斤羊肉，其他肉类的数量只是羊肉的零头。"),
            ("宋仁宗有一夜饿了想吃烧羊，怕开了口御厨从此天天宰羊，便忍住没说。",
             "宋仁宗有一夜饿了想吃烧羊，因祖宗家法里没有夜供烧羊的先例，怕开了口后世每夜都要杀羊，便忍饥没说。")],
 "《茶经》": [("761年的自传里已列有《茶经》三卷，此后又多年修订补充，一般认为780年前后定稿刊行。",
             "761年的《陆文学自传》里已列有《茶经》三卷，此后又多年修订补充；《茶经》的成书时间学界大致有四种说法。")],
}
for f in foods:
    f["src"] = [s for s in f["src"] if not any(b in s.get("url", "") for b in BAN)]
    for s in ADD.get(f["name"], []):
        if s["url"] not in {x.get("url") for x in f["src"]}:
            f["src"].append(s)
    for a, b in TXT.get(f["name"], []):
        if a in f["text"]:
            f["text"] = f["text"].replace(a, b)
    for s in f["src"]:
        u = s.get("url")
        if u and (any(ord(c) > 127 for c in u) or " " in u):
            s["url"] = urllib.parse.quote(u, safe=":/?=&%#~+,;@!$'()*[]")
for f in foods:
    if f["name"] == "《茶经》":
        f["when"] = "约760年起在湖州撰写；761年自传已列《茶经》三卷，此后多年修订"
        f.setdefault("note", "《茶经》成书时间学界大致有四种说法，最早一说为761年。")
    if f["name"] == "唐代茶税的开征":
        extra = "顾渚贡茶院的设立时间有大历五年（770）与大历七年（772）两说；茶税开征也有建中元年（780，新京报）与建中四年（783，中国税务报）的不同表述。"
        if extra not in f.get("note", ""):
            f["note"] = f.get("note", "") + extra
        u = "https://m.bjnews.com.cn/detail/174545005919419.html"
        if u not in {x.get("url") for x in f["src"]}:
            f["src"].append({"title": "新京报：顾渚贡茶院（770）与建中元年（780）始收茶税", "url": u})
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("ok")
