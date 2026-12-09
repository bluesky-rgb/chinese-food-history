#!/usr/bin/env python3
"""第四轮复查：民国到当代的条目。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
by = {f["name"]: f for f in foods}
def S(t, u): return {"title": t, "url": u}
fix = {
 "兰州牛肉面": dict(when="1915年前后",
     text="回族小贩马保子起初挑担沿街叫卖热锅牛肉面，后来开店，推出进店先送一碗汤，定下“一清二白三红四绿五黄”的标准：汤清、萝卜白、辣油红、香菜蒜苗绿、面条黄亮。1925年由儿子马杰三接手，得了“闻香下马，知味停车”的名声。2021年其制作技艺列入第五批国家级非物质文化遗产。",
     note="马保子开店的年份有1915年和1919年两种说法。",
     src=[S("澎湃：百城百艺·兰州牛肉面制作技艺", "https://m.thepaper.cn/baijiahao_15204824"),
          S("中国非物质文化遗产网：兰州牛肉面制作技艺（2021，第五批）", "https://www.ihchina.cn/project_details/23794.html")]),
 "方便面": dict(text="1970年上海益民食品四厂用高压蒸面、油炸工艺做出国产第一袋油炸方便面，当时年产量只有约200吨。1992年康师傅红烧牛肉面问世，此后中国成为全球最大的方便面市场，2013年销量达到462.2亿份的顶峰，之后受外卖等冲击回落。",
     src=[S("前瞻产业研究院：方便面行业发展历程与销量", "https://www.qianzhan.com/analyst/detail/220/190131-6752ceda.html"),
          S("前瞻：1970年益民厂第一袋油炸方便面，年产约200吨", "https://bg.qianzhan.com/trends/detail/506/201015-a8bda3ed.html")]),
 "螺蛳粉": dict(src=[S("人民日报：螺蛳粉如何做成“三个百亿”大产业", "https://www.chinanews.com.cn/cj/2021/06-18/9501855.shtml")]),
 "小龙虾": dict(text="原产北美，约1928—1929年被日本人当作宠物或鱼饵带到南京附近。1980年代以前中国人很少吃，90年代起在湖北、江苏开始捕捞、养殖和上桌，2000年后风靡全国。2018年全国小龙虾养殖产量163.87万吨，其中七成多来自稻田里的“稻虾共作”，湖北一省约占一半。",
     src=[S("前瞻：《中国小龙虾产业发展报告（2019）》数据", "https://www.qianzhan.com/analyst/detail/220/190906-98059ff2.html")]),
 "肉类产量破亿吨": dict(src=[S("国家统计局 魏锋华：2025年农业经济形势稳中向好", "https://www.stats.gov.cn/sj/sjjd/202601/t20260119_1962332.html")]),
}
for n, d in fix.items(): by[n].update(d)
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("updated", len(fix))
