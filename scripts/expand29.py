#!/usr/bin/env python3
"""第二十九次扩充：豆豉、符离集烧鸡、沟帮子熏鸡（每条附出处）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
names |= {"豆豉"} if "豆豉（豉）" in names else set()  # 第四十五轮已与“豉”合并，重跑时不再新增
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "豆豉", "cat": "调味", "era": "秦汉", "year": -165, "when": "西汉初年汉墓已有实物，汉代与盐并称", "origin": "本土",
  "place": "湖南长沙马王堆等地", "lng": 113.03, "lat": 28.20,
  "text": "豆豉是把黑豆或黄豆蒸煮后，靠霉菌发酵、再加盐腌制晒干而成的调味品，是中国最古老的发酵豆制品之一。美国大豆史研究者Shurtleff等人编写的黑豆豉史从公元前165年讲起，这一年代来自西汉初年长沙马王堆汉墓的发现。到汉代，豆豉已经和盐一样是日常必需的调料：陕西历史博物馆藏有一件汉代陶制双口调味壶，两格上分别写着“齐盐”“鲁豉”，山东也有收藏家藏有几乎一样的一件，说明盐和豉在汉代都是生活必需的调料。魏晋时，豉汁是做羹的常用调料，《世说新语》里陆机向北方人夸耀江南的“千里莼羹”，说的就是加了盐豉的莼菜羹。后来酱油兴起，豉的地位有所下降，但它一直没有退出厨房：今天豆豉仍是南方厨房的常用调料，用豆豉、蒜和酱油调成的蒜蓉豆豉酱在中餐里很受欢迎。",
  "note": "马王堆出土豆豉的具体情况，本条只依据大豆史资料的年代表述，未查到发掘报告原文。",
  "src": [S("Wikipedia：Douchi（豆豉）", "https://en.wikipedia.org/wiki/Douchi"),
          S("Shurtleff & Aoyagi：History of Fermented Black Soybeans (165 B.C. to 2011)", "http://www.soyinfocenter.com/pdf/150/FBS.pdf"),
          S("扬州大学旅游烹饪学院论文：从出土汉代陶制“盐豉共壶”说起", "https://lyxy.yzu.edu.cn/__local/E/AF/54/B0F7D2F4A44DA3D36CC1863726A_C0D5C048_35995.pdf?e=.pdf"),
          S("新浪财经：陆机“千里莼羹，但未下盐豉”", "https://finance.sina.cn/2026-09-09/detail-inirensa8964828.d.html")]},
 {"name": "符离集烧鸡", "cat": "肉食与水产", "era": "清", "year": 1910, "when": "清末民初成形，1951年定名，随津浦铁路闻名", "origin": "本土",
  "place": "安徽宿州符离集", "lng": 117.00, "lat": 33.77,
  "text": "符离集烧鸡产自安徽宿州的符离集镇，与德州扒鸡、道口烧鸡、沟帮子熏鸡并称“中国四大名鸡”。据新华网报道，今天的符离集烧鸡源自清末民初，是在当地“韩家烧鸡”的工艺基础上演变来的，1951年正式定名。另有资料说，1910年前后，山东人管家铸逃难来到符离，借鉴德州扒鸡的做法、用当地麻鸡做出“红曲鸡”，后来又经魏广明、韩景玉等人改进。它的名气和铁路分不开：百年历史的符离集站原是津浦铁路进入安徽的第一站，南来北往的火车在这里要停车加水，最少半小时，长的两个小时，月台上叫卖烧鸡的声音此起彼伏，不少小贩还提着篮子上车，一节节车厢推销。一首“大火车开到了符离集，符离集端出的是烧鸡”的《烧鸡歌》，唱出了它在绿皮车时代的名气。符离集烧鸡经过造型、浇糖稀、油炸、卤煮而成，表皮金黄油润，肉香而嫩。",
  "note": "“汉代就是贡品”“徐州狮子山楚王陵出土盖有‘符离丞印’的烧鸡陶盆”“乾隆南巡品尝”等说法多出自企业宣传，未能核实。",
  "src": [S("新华网：符离集烧鸡（清末民初韩家烧鸡、1951年定名、火车站叫卖）", "https://www.news.cn/2023-06/02/c_1129664491.htm"),
          S("Chinatripedia：Fuli Ji Roast Chicken（1910年管家铸等改进者）", "https://chinatripedia.com/?p=42645"),
          S("中国农网：“中国四大名鸡”", "https://www.rmzxw.com.cn/c/2020-08-05/2636589.shtml")]},
 {"name": "沟帮子熏鸡", "cat": "肉食与水产", "era": "清", "year": 1889, "when": "清光绪十五年创制", "origin": "本土",
  "place": "辽宁北镇沟帮子", "lng": 121.75, "lat": 41.59,
  "text": "沟帮子熏鸡产自辽宁北镇（旧属北宁）的沟帮子镇，是“中国四大名鸡”中唯一以烟熏为特色的。据介绍，它创始于清光绪十五年（1889年），创始人尹玉成在沟帮子开了熏鸡铺。传统做法讲究选当年或一年生的公鸡，因为母鸡膛油多、吃起来腻；鸡经宰杀、造型后浸泡，放进加了十几到二十多味中草药（如砂仁、豆蔻、丁香、白芷、陈皮、肉桂等）的老汤里煮熟，再用糖烟熏出颜色，最后抹上香油。行业期刊《肉类研究》上的文章记载，传统沟帮子熏鸡要经过十多道工序，2000年前后仅沟帮子镇就有近百家生产厂点。沟帮子是关内外交通线上的重要站点，熏鸡耐保存，过路的旅客和客商常常买上几只带走，使它成了辽西的风味名片。",
  "note": "“尹玉成救助流落的光绪御厨、得到宫廷熏鸡秘方”的故事属于传说。各文献中工序和药材数目说法不一。",
  "src": [S("杨合超：沟帮子熏鸡的加工制作方法，《肉类研究》", "https://www.sciengine.com/doi/pdfView/152430579CE74A609B24EBB701B047C9"),
          S("杨合超等：谈谈沟帮子熏鸡的药膳作用，《肉类研究》", "https://www.sciengine.com/doi/pdfView/4B5DF5943B2F458CB412ACCD3F584CCC"),
          S("Chinatripedia：Goubangzi Smoked Chicken（光绪十五年、尹玉成）", "https://chinatripedia.com/?p=43156")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
