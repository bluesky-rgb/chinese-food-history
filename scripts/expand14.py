#!/usr/bin/env python3
"""第十四次扩充：福建、江西、贵州名食（每条附出处）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "南昌瓦罐汤", "cat": "名菜与小吃", "era": "宋", "year": 1060, "when": "相传北宋成型，2017年列入江西省级非遗", "origin": "本土",
  "place": "江西南昌", "lng": 115.86, "lat": 28.68,
  "text": "把肉饼、鸡蛋、排骨、鸽子等装进小罐，加水封口，一层层码进一人多高的大瓦缸，用木炭在四周恒温慢煨七八个小时，“不施明火、六面受热”，汤清味浓。南昌人早上常拿一罐肉饼蛋汤配一碗拌粉。2017年南昌瓦罐汤制作技艺列入江西省级非遗。",
  "note": "起源说法很多：有“北宋嘉祐年间成熟”说，也有学者根据出土东汉原始瓷罐认为煨汤习俗东汉已形成，并主张叫“瓷罐汤”更准确；年份只用于在时间轴上排序。",
  "src": [S("澎湃新闻：百城百艺·南昌瓦罐煨汤", "https://m.thepaper.cn/baijiahao_14683615"),
          S("澎湃新闻：江西教授解析南昌瓦罐汤", "https://www.thepaper.cn/newsDetail_forward_2122746")]},
 {"name": "佛跳墙", "cat": "名菜与小吃", "era": "清", "year": 1900, "when": "清末福州", "origin": "本土",
  "place": "福建福州", "lng": 119.3, "lat": 26.08,
  "text": "鲍鱼、海参、鱼翅、瑶柱、鸡鸭、猪蹄筋等二三十种原料分别炸、煨、炖，再层层装进绍兴酒坛，荷叶封口用炭火慢煨。通行的说法是：福州官钱局官员宴请布政使周莲，女眷把鸡鸭猪肉放在酒坛里煨制，周莲命家厨郑春发仿制，郑春发多用海鲜、少用肉类加以改进，后在聚春园菜馆推出，因“坛启荤香飘四邻，佛闻弃禅跳墙来”而得名。2008年聚春园佛跳墙制作技艺列入国家级非遗。",
  "note": "具体年份众说纷纭：有“光绪二年（1876）”“道光年间”等说法，但周莲1900年才任福建布政使，郑春发接手“三友斋”改名聚春园约在1905年前后，故只记为清末。",
  "src": [S("中国非物质文化遗产网：聚春园佛跳墙制作技艺", "https://www.ihchina.cn/project_details/14668.html"),
          S("新京报：佛跳墙来历的时间线问题", "https://m.bjnews.com.cn/detail/1726539727168500.html"),
          S("新华网：“佛跳墙”端上百姓餐桌", "https://www.news.cn/photo/20261201/d771c71b5e44476eaa0a7a978660a1fd/c.html")]},
 {"name": "丝娃娃", "cat": "名菜与小吃", "era": "计划经济时期", "year": 1975, "when": "1970年代贵阳黔灵公园走红", "origin": "本土",
  "place": "贵州贵阳", "lng": 106.71, "lat": 26.58,
  "text": "又叫素春卷：掌心大小的烙面薄皮，自己夹上萝卜丝、折耳根、海带丝、莴笋丝、豆芽、炸黄豆、脆哨等十几种菜丝，像襁褓裹婴儿一样卷好，再灌一勺酸辣蘸水或红酸汤。1970年代贵阳黔灵公园门口的丝娃娃1分钱一个，很快出名；1998年获“中华名小吃”，2019年红酸汤丝娃娃制作技艺列入贵州省级非遗。",
  "src": [S("澎湃新闻：丝娃娃与黔灵公园", "https://m.thepaper.cn/newsDetail_forward_3020396"),
          S("腾讯新闻：一张面皮，裹住一座城的百年烟火", "https://news.qq.com/rain/a/20260830A088VL00")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
