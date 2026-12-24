#!/usr/bin/env python3
"""第一百六十九次扩充：福州鱼丸与肉燕（太平燕）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "福州鱼丸与肉燕（太平燕）", "cat": "名菜与小吃", "era": "清", "year": 1876, "when": "清光绪二年（1876年）同利肉燕老铺在三坊七巷开设；2012年福州获“中国鱼丸之城”称号", "origin": "本土",
  "place": "福建福州（三坊七巷一带）", "lng": 119.30, "lat": 26.08,
  "text": "福州人把“以肉包肉”“以鱼包肉”做到了极致。福州鱼丸用鳗鱼、鲨鱼、马鲛鱼或淡水鱼剁成泥，加番薯粉搅匀，再包进猪瘦肉或虾的馅，古称“氽鱼丸”。沿海许多地方都有鱼丸，福州鱼丸的特色是“包心”，是谁发明了用鱼泥包肉，已无法考证。它被看作“福气之丸”，2012年中国渔业协会授予福州“中国鱼丸之城”称号，2022年开设了福州鱼丸博物馆，产品远销美国、加拿大、西班牙等地。肉燕又叫扁肉燕，样子像馄饨，皮却不是面，而是把猪肉泥反复捶打、掺入番薯粉，压延擀成约0.2毫米的薄皮，再包手打肉馅——据说创制它的厨师见其形如飞燕，故名。福州人吃肉燕常配一个去壳的鸭蛋，福州话“鸭卵”谐音“压乱”，所以又叫“太平燕”，逢年过节、亲友聚会都要吃，俗话说“无燕不成宴，无燕不成年”。据同利肉燕方面介绍，老铺于清光绪二年（1876年）由陈官燃在三坊七巷开设，起初把燕皮供给三坊七巷官宦人家的厨师，后又供应“聚春园”等酒家，1958年公私合营后并入福州食品公司台江肉燕社。太平燕还随华侨传到日本：明治时代福州华侨把它带到九州熊本，1933年赵庆余在熊本开设“中华园”，熊本版用粉丝代替难做的肉燕、用炸过的鸡蛋代替鸭蛋（参见“佛跳墙”“潮汕牛肉丸”“馄饨”）。",
  "note": "同利肉燕创立年份与传承经过出自企业介绍；鱼丸可追溯到清光绪年间、永和鱼丸2007年列入省级非遗等说法只见于社交媒体，未写入。",
  "src": [S("中国日报网（福建）：Fuzhou's fish balls: global journey of tradition and blessings", "https://regional.chinadaily.com.cn/fujian/2025-02/07/c_1068588.htm"), S("汉典：鱼丸（鱼包肉，古称氽鱼丸）", "https://www.zdic.net/hant/%E9%AD%9A%E4%B8%B8"), S("携程游记：福州包心鱼丸（发明者已无法考证）", "https://gs.ctrip.com/html5/you/travels/164/3947899.html"), S("关键评论网：闽菜兵法——太平燕、肉燕与熊本太平燕", "https://www.thenewslens.com/article/79561"), S("十大品牌网：同利肉燕企业介绍（1876年陈官燃创立）", "https://www.cnpp.cn/pinpai/138326.html"), S("去哪儿网：同利肉燕老铺（无燕不成宴）", "https://touch.travel.qunar.com/comment/4891502")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
