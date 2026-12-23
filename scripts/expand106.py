#!/usr/bin/env python3
"""第一百零六次扩充（唐代舶来品）：开元年间的胡食之风、撒马尔罕的金桃。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "开元年间的“胡食”之风", "cat": "器具与习惯", "era": "隋唐", "year": 730, "when": "唐玄宗开元年间（713—741）", "origin": "外来", "from": "西域与中亚", "route": "西域",
  "place": "长安", "lng": 108.94, "lat": 34.26,
  "text": "唐人好尚胡风，饮食也不例外。《旧唐书·舆服志》说，开元以来“太常乐尚胡曲，贵人御馔尽供胡食，士女皆竟衣胡服”，并把这股风气看作日后“范阳羯胡之乱”（安史之乱）的先兆。这种以胡风为乱兆的说法由来已久：东汉灵帝爱吃胡饼，后世史书也把它说成汉亡于外族的预兆。唐代流行的胡食有胡饼（见“胡饼”）、毕罗（见“饆饠（毕罗）”）等，长安还有胡姬当垆卖酒的酒肆（见“胡姬酒肆”）。外来调料也进了唐人的厨房：段成式《酉阳杂俎》说胡椒出自摩伽陀国，“今人作胡盘肉食皆用之”，但胡椒仍很昂贵，宰相元载被抄家时查出“胡椒八百担”（见“胡椒”）。陆路和海路贸易还带来了撒马尔罕的金桃、波斯的椰枣、阿月浑子（开心果）和无花果、朝鲜半岛的松子和人参、东南亚的芒果，从印度学来的熬糖法也改进了蔗糖的制作（见“蔗糖”）。",
  "note": "把胡食、胡服之风视为安史之乱的预兆，是正史作者的道德评说，并非因果。",
  "src": [S("澎湃新闻：唐代胡服与《旧唐书》“贵人御馔尽供胡食”", "https://www.thepaper.cn/newsDetail_forward_7649759"), S("澎湃新闻：“胡饼”的变迁——汉灵帝好胡饼被视为亡国之兆", "https://m.thepaper.cn/baijiahao_18129295"), S("观察者网（2026）：从金桃到胡椒——唐代的舶来食物（《酉阳杂俎》、元载胡椒）", "https://www.guancha.cn/guochun/2026_02_22_807687.shtml"), S("Ancient History Sites：Cooking, Meals and Drinking in Tang China（外来果品与制糖）", "https://www.ancient-history-sites.com/?p=174149")]},
 {"name": "撒马尔罕的金桃", "cat": "水果与坚果", "era": "隋唐", "year": 637, "when": "贞观年间康国两次进贡金桃", "origin": "外来", "from": "康国（撒马尔罕）", "route": "西域",
  "place": "长安（禁苑）", "lng": 108.94, "lat": 34.30,
  "text": "唐太宗贞观年间，中亚的康国（今乌兹别克斯坦撒马尔罕一带）遣使进贡“金桃、银桃”，太宗下诏把它们种在皇家园囿里。《唐会要》《册府元龟》描述这种桃“大如鹅卵，其色如金，亦呼金桃”。桃子本是中国原产，玄奘《大唐西域记》说印度人把桃叫“至那你”，意思是“汉地带来的”；可撒马尔罕的金桃依然被郑重写进贡录、种进禁苑。它究竟是什么桃、味道如何，今天已无从确知，美国汉学家薛爱华便用“撒马尔罕的金桃”做了他研究唐代舶来品名著的书名，把它当作唐人渴求的一切外来事物的象征。也有研究者推测它可能就是中国西北的黄甘桃；南宋《调燮类编》已记有“柿树接桃枝时则为金桃”的嫁接法，杜甫在秦州也写过“鹦鹉啄金桃”。",
  "note": "康国献金桃的年份，史料与转述有贞观九年、十一年等说法；金桃是否即黄桃、黄甘桃，均属推测。",
  "src": [S("中国社会科学网：丝路文化交流中的植物——《太平御览》引《唐书》贞观十一年献金桃银桃、《册府元龟》", "https://cssn.cn/wx/wx_wyx/202208/t20220802_5442775.shtml"), S("观察者网（2026）：康国金桃与《大唐西域记》“至那你”", "https://www.guancha.cn/guochun/2026_02_22_807687.shtml"), S("新京报：薛爱华《撒马尔罕的金桃》书评", "https://www.bjnews.com.cn/detail/155150381414556.html"), S("中国作家网（2023）：金桃或为黄甘桃、《调燮类编》嫁接法与杜甫诗", "https://www.chinawriter.com.cn/n1/2023/0105/c442005-32600323.html"), S("扬子晚报紫牛新闻：《册府元龟》记贞观九年康国献金桃银桃", "https://www.yzwb.net/news/wy/202511/t20251113_288745.html")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
