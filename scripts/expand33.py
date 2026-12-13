#!/usr/bin/env python3
"""第三十三次扩充：祭灶与灶糖、立夏食俗、贴秋膘（每条附出处），并在 meta 节日中补小年、立夏、立秋。可重复运行。"""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / "data" / "foods.json"
M = ROOT / "data" / "meta.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "祭灶与灶糖（糖瓜）", "cat": "调味", "era": "宋", "year": 1147, "when": "宋代以饧祭灶已成风俗，今“二十三，糖瓜粘”", "origin": "本土",
  "place": "北宋东京（今河南开封）", "lng": 114.35, "lat": 34.79,
  "text": "腊月二十三或二十四祭灶，是旧时年节活动的开端，许多地方把这一天叫作“小年”。祭灶由来很早，先秦时已是国家祭祀的“五祀”之一。传说灶王爷这天要上天向玉帝汇报一家人的善恶，人们便给他供上又甜又黏的东西，盼他“上天言好事”，或者干脆粘住牙说不了坏话。宋代孟元老《东京梦华录》说，过去用酒糟涂抹灶门，叫“醉司命”，如今不用糟而用饧，可见宋代糖已取代酒糟成为祭灶的主角；范成大《祭灶词》里也写到猪头、双鱼、豆沙和粉饵团子等供品。鲁迅在《送灶日漫笔》中提到街上卖一种叫“胶牙饧”的糖，本意就是粘住灶君的牙。送灶的日子，北方多在腊月二十三，南方多在二十四，也有“官三民四”的说法。今天北方小年吃的糖瓜（灶糖），主要原料是麦芽糖，掺入黄米熬制，拉成糖条或糖瓜，放在屋外冻一冻，咬起来脆甜，“二十三，糖瓜粘”的俗语至今流传。饴糖本色浅黄，灶糖之所以发白，据说靠的是反复拉扯的“拉糖”工艺。",
  "note": "灶神的身份和“黄羊祭灶”等说法各地不一。",
  "src": [S("澎湃新闻：吃灶糖送灶君（五祀、范成大《祭灶词》）", "https://m.thepaper.cn/baijiahao_30000382"),
          S("澎湃新闻：送灶日话灶王（鲁迅“胶牙饧”、官三民四）", "https://m.thepaper.cn/newsDetail_forward_1427855"),
          S("贵阳日报：小年祭灶（《东京梦华录》“醉司命”）", "https://rb.gywb.cn/epaper/gyrb/res/2026-02/12/A08/gyrbgyrb20260212A08.pdf"),
          S("京报网（央视网）：糖瓜以麦芽糖和黄米熬制", "https://news.bjd.com.cn/2025/01/22/11045043.shtml"),
          S("界面新闻：灶糖与饴糖的工艺", "https://www.jiemian.com/article/2833019.html")]},
 {"name": "立夏食俗（称人、立夏蛋、乌米饭）", "cat": "名菜与小吃", "era": "清", "year": 1848, "when": "清代已有“疰夏”之说，今江南仍盛行", "origin": "本土",
  "place": "浙江杭州", "lng": 120.16, "lat": 30.29,
  "text": "立夏是夏季的第一个节气，天气从此渐渐炎热，许多人会乏力、没胃口、日渐消瘦，旧称“疰夏”或“苦夏”。清代梁章钜《浪迹续谈》就记载“杭人谓自立夏多疾者为疰夏”。立夏的许多习俗都和预防疰夏有关。一是“称人”：用大秤称一称体重，图个吉利，也留作入秋时比较胖瘦的依据。二是吃蛋、斗蛋：孩子们把煮好的整蛋互相碰撞比谁的硬，或者把蛋装进网袋挂在胸前，有“立夏胸挂蛋，孩子不疰夏”的说法。三是吃“立夏饭”：杭州人立夏要吃用乌饭树叶汁浸泡糯米蒸成的乌米饭，还有加入豌豆、蚕豆等时令豆子的豌豆糯米饭、五色饭。旧时杭州立夏还要烹新茶、配各色细果，分送亲友邻里，叫“七家茶”。杭州半山的立夏习俗已列入浙江省非物质文化遗产名录，当地每年立夏都会举办吃乌米饭、煮蚕豆豌豆、大秤称人等活动。",
  "src": [S("中国非物质文化遗产网：立夏食俗（《浪迹续谈》“疰夏”、七家茶、半山立夏）", "https://www.ihchina.cn/news_1_details/9617.html"),
          S("杭州网：立夏要斗蛋称人吃立夏饭", "https://hznews.hangzhou.com.cn/chengshi/content/2014-05/05/content_5268850_2.htm"),
          S("杭州网：立夏为什么要吃乌米饭", "https://hznews.hangzhou.com.cn/chengshi/content/2019-05/05/content_7187651_0.htm")]},
 {"name": "贴秋膘", "cat": "肉食与水产", "era": "清", "year": 1850, "when": "据说清代立秋已有悬秤称人之俗，今北方仍流行", "origin": "本土",
  "place": "北京", "lng": 116.38, "lat": 39.94,
  "text": "立秋是秋天的第一个节气。过去没有空调，夏天天热吃得少、消耗多，一个夏天下来人往往要瘦几斤。据说清代民间在立秋这天“悬秤称人”，把体重和立夏时称的相比，瘦了就叫“苦夏”，那时人们评判健康往往只看胖瘦，瘦了自然要补，补的办法就是“贴秋膘”——吃炖肉、炖鸡鸭、肉馅饺子、大饼卷酱肘子等。北京人最有特色的贴秋膘是吃“炙子烤肉”：炙子是一根根铁条钉成的圆板，下面烧松木或果木，羊肉片用酱油、香油、料酒和大量香菜拌好，摊在炙子上烤，旧时讲究站着“武吃”。老北京吃烤肉有“南宛北季”之说，“南宛”是宣武门附近的烤肉宛，以烤牛肉为主，相传创建于清康熙二十五年（1686年）；“北季”是什刹海的烤肉季，以烤羊肉闻名。南方立秋则流行“啃秋”，民国《首都志》记载南京“立秋前一日，食西瓜，谓之啃秋”。直到今天，每到立秋，北京的天福号、烤肉宛等老字号都会迎来购买酱肉、烤肉的人潮。",
  "note": "“清代悬秤称人”多以“据说”转述，具体文献出处待考。",
  "src": [S("京报网（北京日报）：跟老北京人一起贴秋膘（悬秤称人、炙子烤肉、南宛北季）", "https://news.bjd.com.cn//2022/08/07/10130070.shtml"),
          S("光明网（北京发布）：立秋（《首都志》啃秋、苦夏）", "https://m.gmw.cn/2025-08/07/content_1304104173.htm"),
          S("凤凰网：立秋北京老字号备货贴秋膘", "https://news.ifeng.com/c/7fZVP6FssB6")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))

meta = json.loads(M.read_text(encoding="utf-8"))
fest = meta["festivals"]
have = {f["name"] for f in fest}
def insert_after(after, item):
    if item["name"] in have: return
    idx = next(i for i, f in enumerate(fest) if f["name"] == after)
    fest.insert(idx + 1, item)
insert_after("寒食清明", {"name": "立夏", "date": "公历5月5日前后", "foods": ["立夏食俗（称人、立夏蛋、乌米饭）"]})
insert_after("七夕", {"name": "立秋", "date": "公历8月7日前后", "foods": ["贴秋膘"]})
insert_after("腊八", {"name": "小年", "date": "腊月二十三或二十四", "foods": ["祭灶与灶糖（糖瓜）"]})
M.write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("festivals", len(fest))
