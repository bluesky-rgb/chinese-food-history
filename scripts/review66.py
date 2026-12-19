#!/usr/bin/env python3
"""第六十六次复核（单一出处条目补证）：壮族五色糯米饭。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
F = {f["name"]: f for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
r = F["壮族五色糯米饭"]
r["text"] = "五色糯米饭又叫五色饭、乌饭、花米饭，是壮族、布依族、苗族等民族的节日食品，农历三月三、清明、四月八、端午等节日普遍制作，用来赶歌圩、拜山祭祖。除了糯米本身的白色，黑、红、紫、黄四色都来自植物：黑色用新鲜枫叶舂捣取汁，红色用红蓝草，紫色用紫蕃藤，黄色用黄饭花、密蒙花或栀子果。各色植物捣碎、熬煮出汁，分别浸泡糯米上色，沥干后入蒸笼隔水蒸熟，前后要花上几天。三月三前后正是这些染色植物长得最好的时节，菜市场上也会专门摆卖。广西方志《武缘县图经》记载：“三月三日，取枫叶泡汁染饭为黑色，即青精饭也。”2010年，壮族五色糯米饭制作技艺列入广西第三批自治区级非遗名录。过去它没有产品标准，办不了食品生产许可证，只能家庭和小作坊制作；后来广西卫健委发布《五色糯米饭》和《红蓝草》两项食品安全地方标准，为它走向规模化生产打开了门。"
r["note"] = "民间流传纪念壮族英雄达桂、歌仙刘三姐等起源故事，属于传说；“已有1000余年历史”的说法缺少明确的文献依据。"
r["src"] = [S("新华网：五色糯米饭，伴随广西“三月三”的岁月留香（《武缘县图经》、2010年自治区级非遗、染色植物）", "https://www.news.cn/local/20250330/281aaf14e7604e01a82428ff96f03565/c.html"), S("环球网：五色糯米饭的取料、取汁、浸泡、蒸煮", "https://society.huanqiu.com/article/4M7aHNvzOQi"), S("热点新闻（中国日报双语）：广西发布《五色糯米饭》《红蓝草》食品安全地方标准；节日与五色", "https://redian.news/wxnews/337445"), S("中国天气网：壮族“三月三”采摘枫叶、红蓝草、黄饭花、紫蕃藤染饭", "https://www.weather.com.cn/guangxi/gxgqtp/3304495.shtml")]
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("ok")
