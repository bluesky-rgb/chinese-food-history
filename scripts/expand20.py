#!/usr/bin/env python3
"""第二十次扩充：二月二、冬至食俗（每条附出处）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "二月二挑菜与“吃龙”", "cat": "器具与习惯", "era": "隋唐", "year": 830, "when": "唐代挑菜节，元代始称“龙抬头”，明清以来吃“龙须”“龙鳞”", "origin": "本土",
  "place": "河南洛阳（唐代挑菜）、北京", "lng": 112.45, "lat": 34.62,
  "text": "唐代二月二是“挑菜节”，长安曲江、洛阳一带士人百姓到郊外踏青、挖野菜尝鲜，白居易有“二月二日新雨晴，草芽菜甲一时生”。唐宋民间还互赠“富贵果子”。元代《析津志》记大都“二月二日，谓之龙抬头”，此后吃食多用“龙”来命名：老北京吃春饼叫“吃龙鳞”，吃面条叫“吃龙须”，饺子叫“吃龙耳”，馄饨叫“吃龙眼”；北方还烙煎饼、炸油食，叫“煎蚰蜒爪”，取驱虫之意。江浙一带把过年剩下的年糕油煎了吃，叫“撑腰糕”。",
  "note": "有说法称北方二月二吃炒凉粉是古俗，但找不到文献依据；宋金时期凉粉是盛夏食物。",
  "src": [S("北京日报：俗称“龙抬头”的二月二，在古代有着诸多习俗（唐代挑菜节）", "https://news.bjd.com.cn/2026/03/17/11636327.shtml"),
          S("中新网：二月二“龙抬头”，这个“龙”从何而来（龙鳞、龙须、龙耳）", "https://www.chinanews.com.cn/cul/2023/02-21/9957203.shtml"),
          S("中国非物质文化遗产网（西安日报）：元朝时就有“二月二龙抬头”之说", "https://www.ihchina.cn/news_1_details/10343.html"),
          S("中国作家网：二月二的食俗与炒凉粉之疑", "https://www.chinawriter.com.cn/n1/2026/0320/c442005-40685728.html"),
          S("什么值得买：撑腰糕（年糕篇）", "https://post.smzdm.com/p/a65xo460/")]},
 {"name": "冬至馄饨与冬至团", "cat": "名菜与小吃", "era": "宋", "year": 1150, "when": "汉代起为“冬节”，宋代京师冬至吃馄饨，清代南方吃冬至团", "origin": "本土",
  "place": "江苏苏州（“冬至大如年”）", "lng": 120.62, "lat": 31.3,
  "text": "汉代把冬至定为“冬节”，官府贺冬、放假，亲友互赠美食，唐宋时最盛。宋代《岁时广记》说京师人家冬至多吃馄饨；清代《燕京岁时记》说冬至“惟食馄饨而已”，京师谚语“冬至馄饨夏至面”，又说馄饨形似鸡卵，像天地混沌，所以冬至吃它。清代苏州《清嘉录》有“冬至大如年”的说法，清代地方志记南方用糯米包蔬菜、肉类做“冬至团”，既祭祖又送亲友；南方也吃汤圆、赤豆糯米饭。今天北方多说冬至吃饺子。",
  "note": "明清文献只见“冬至馄饨夏至面”，未见“冬至饺子”，有学者认为冬至吃饺子是清末民初才有的；张仲景冬至施舍“祛寒娇耳汤”的故事是民间传说。",
  "src": [S("北京旅游网（北京晚报）：冬至是吃饺子还是吃馄饨", "https://www.visitbeijing.com.cn/article/47QsIb3wBCl"),
          S("新京报：冬至吃馄饨的习俗自宋代传来", "https://www.bjnews.com.cn/detail/157697917315065.html"),
          S("中国非物质文化遗产网：南北方冬至的食物差异", "https://www.ihchina.cn/luntan_details/7491.html"),
          S("澎湃新闻：广东人为啥说“冬大过年”（汉代冬节）", "https://m.thepaper.cn/baijiahao_15939800")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
