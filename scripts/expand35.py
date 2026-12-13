#!/usr/bin/env python3
"""第三十五次扩充：新增肠粉；扩写“广式早茶”（三元楼、1956年名点展、1977年罗坤千款点心）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "肠粉", "cat": "主食", "era": "民国", "year": 1935, "when": "清末民初已有猪肠粉，1930年代前后在广州西关定型", "origin": "本土（广府，受客家捆粄影响）",
  "place": "广东广州西关（今荔湾区）", "lng": 113.24, "lat": 23.13,
  "text": "肠粉是把米浆蒸成薄皮、卷上馅料、淋上酱汁的广东米制品，因为卷起来形似猪肠而得名，以“白如雪，薄如纸，油光闪亮，香滑可口”著称，是广东最普遍的早餐和早茶点心之一。它的来历有很多传说，比如唐代罗定（古称泷州）的和尚无意中做出“龙龛糍”，或乾隆南巡时尝过后改名“肠粉”，但乾隆南巡最远只到江浙，这些都是附会。从文献看，1911年出版的《抵抗画报》报道过一位卖猪肠粉的华侨捐款，1928年的《统计汇刊》登出了广州米制河粉汤粉工人的工资指数，说明沙河粉、猪肠粉在清末民初已经出现。粤东、赣南客家地区有一种“捆粄”，也是把米浆蒸成薄膜，被认为是现代肠粉的前身：客家人南迁后想做中原的春卷，岭南不产小麦，就用米浆代替面粉。一般认为，肠粉在20世纪30年代前后由广州西关一带改良定型，有说是泮塘荷仙馆在抗战时期创制，也有说是30年代流动小贩的街边小吃，后来才进入餐馆、加上各种馅料。按蒸法分，有把米浆倒在布上蒸的“布拉肠”和用抽屉式蒸笼蒸的“抽屉肠”。",
  "note": "“唐代泷州龙龛糍”“乾隆命名”等起源故事都属传说；肠粉的具体创制者和年代说法不一。",
  "src": [S("羊城晚报：肠粉的起源（《抵抗画报》、捆粄、荷仙馆说与小贩说）", "https://news.ycwb.com/2021-01/16/content_1416223.htm"),
          S("澎湃新闻：吃遍天下的广东人，对这口爽滑情有独钟（乾隆传说辨误、《统计汇刊》）", "https://m.thepaper.cn/newsDetail_forward_21224838"),
          S("买购网：肠粉的起源与由来（布拉肠与抽屉肠）", "https://www.maigoo.com/goomai/240161.html")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
UP = {
 "广式早茶": dict(
  text="广州人饮茶的风俗起源很早。早年的茶肆叫“二厘馆”，多是简陋的路边小铺，茶资只要两厘钱，就能喝一壶茶、吃两件点心，顾客多是下层劳动人民，“一盅两件”的说法由此而来。清代中叶，随着外商聚居的十三行商业中心兴起，广州出现了第一家较有规模的新式茶楼“三元楼”，三层楼高，在一众低矮茶居中格外显眼，被称为“高楼馆”，“茶楼”之名据说就由此而来，饮茶也叫“上高楼”。清末民初，寓意“事事如意”的“如”字号茶楼纷纷出现，号称“九条鱼”（惠如、天如、三如、太如、多如、东如、南如、瑞如、福如），陶陶居、莲香楼等也相继建起。早期最受欢迎的点心是虾饺和叉烧包。1956年广州举办第一届名菜美点展，展出菜品5457种，其中点心就有825种；1977年，“点心状元”罗坤在泮溪酒家接待日本访问团，一个月内做出1000多款点心、每天不重样。2022年，广州市广府饮茶习俗列入广东省第八批省级非物质文化遗产代表性项目名录，“Yum Cha”（饮茶）和“Dim Sum”（点心）也随之扬名海外。",
  note="“二厘馆”的起始年代有“咸丰同治年间”等说法，“一盅两件”定型的具体时间难以确考。",
  add=[S("广州市人民政府网（广州日报）：一盅两件叹世界（二厘馆、2022年省级非遗）", "https://www.gz.gov.cn/zlgz/whgz/content/post_8576851.html"),
       S("羊城晚报：读懂广州·粤韵（三元楼、九如、1956年名点展、1977年罗坤）", "https://news.ycwb.com/2022-09/22/content_41061447.htm"),
       S("人民日报客户端（广东省国学会）：广东饮茶，一盅两件的粤式交际", "https://www.peopleapp.com/rmharticle/30022498756")]),
}
n = 0
for f in foods:
    u = UP.get(f["name"])
    if not u: continue
    for k, v in u.items():
        if k != "add": f[k] = v
    have = {s.get("url") for s in f["src"]}
    f["src"] += [s for s in u["add"] if s["url"] not in have]
    n += 1
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "updated", n, "total", len(foods))
