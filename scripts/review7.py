#!/usr/bin/env python3
"""第七轮复查：剩余条目补出处（古籍标篇目，近代查网页）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
by = {f["name"]: f for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
fix = {
 "席地而坐与分餐": dict(src=[S("《后汉书·逸民列传·梁鸿》（举案齐眉）")]),
 "香菜（胡荽）": dict(src=[S("贾思勰《齐民要术》卷三·种胡荽")]),
 "茄子": dict(src=[S("贾思勰《齐民要术》卷二")]),
 "包子与馒头": dict(src=[S("孟元老《东京梦华录》")]),
 "汤圆（浮元子）": dict(src=[S("周必大《元宵煮浮圆子》")]),
 "点茶与斗茶": dict(src=[S("赵佶《大观茶论》"), S("蔡襄《茶录》")]),
 "酱油": dict(src=[S("林洪《山家清供》")]),
 "东北酸菜": dict(src=[S("徐梦莘《三朝北盟会编》")]),
 "宫保鸡丁": dict(src=[S("《清史稿·丁宝桢传》")]),
 "朝鲜族冷面": dict(src=[S("洪锡谟《东国岁时记》")]),
 "猕猴桃": dict(src=[S("《诗经·桧风·隰有苌楚》")]),
 "番茄": dict(src=[S("王象晋《群芳谱》")]),
 "味精": dict(src=[S("买购网：佛手味精品牌史（1923年吴蕴初创天厨）", "https://www.maigoo.com/brand/9785.html"),
                    S("Sixth Tone：MSG 在中国的历史", "https://www.sixthtone.com/news/1016009")]),
 "速冻汤圆与水饺": dict(note="第一颗速冻汤圆做出的年份有1990年和1991年两种说法。",
     src=[S("界面新闻：三全与速冻食品的起步", "https://www.jiemian.com/article/8008490.html"),
          S("投资界：陈泽民1993年试产速冻水饺", "https://news.pedaily.cn/202005/454639.shtml")]),
 "海带": dict(text="中国并不是海带的天然产区，过去主要从朝鲜、日本进口。1927年海带偶然被带到大连，到1949年野生和半野生海带年产干品最多只有40多吨。1950年代青岛的科研和养殖单位研究出筏式养殖、夏苗培育和施肥技术，1958年起掀起第一次海带养殖浪潮，此后中国发展成世界最大的海带养殖国。",
     src=[S("曾呈奎：Laminaria mariculture in China（FAO）", "https://www.fao.org/3/X5819E/x5819e09.htm"),
          S("中国科学院海洋研究所：新技术造就中国海带产业", "https://english.cas.cn/Special_Reports/CAS_75th_anniversary/National_Economic_Development/202410/t20241010_691321.shtml"),
          S("创新与融合：20世纪50年代中国海带养殖技术体系的建立", "https://search.napstic.cn/literature/periodical/010gjny202402001")]),
 "包产到户": dict(text="1978年11月24日夜，安徽凤阳小岗村18户农民在包干到户的契约上按下红手印，把集体土地分到各户耕种。第二年小岗粮食大丰收，此后家庭联产承包责任制推向全国，全国粮食产量从1978年的3亿多吨增到1984年的4亿多吨。",
     src=[S("人民日报中国经济周刊：1978年11月24日，家庭联产承包", "https://paper.people.com.cn/zgjjzk/html/2018-12/24/content_1901545.htm"),
          S("共产党员网：百年瞬间·小岗村实行农业“大包干”", "https://www.12371.cn/2021/02/06/VIDE1612578001502681.shtml")]),
}
for n, d in fix.items():
    f = by[n]
    src = d.pop("src")
    have = {x["title"] for x in f.get("src", [])}
    f["src"] = f.get("src", []) + [x for x in src if x["title"] not in have]
    f.update(d)
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("updated", len(fix))
