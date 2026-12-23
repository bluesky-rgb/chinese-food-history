#!/usr/bin/env python3
"""第八十三次扩充（改革开放初的买与卖）：1979年农副产品提价与街头小食店、超市进入中国。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "农副产品提价与街头小食店", "cat": "器具与习惯", "era": "改革开放以来", "year": 1979, "when": "1979年3月起提高18种主要农产品收购价；1979年初第一批个体户开小食店；1980年8月中央表态鼓励个体经济", "origin": "本土",
  "place": "广州西华路等城市街头", "lng": 113.26, "lat": 23.13,
  "text": "1978年底十一届三中全会后，经济改革从农村起步：贫困村庄自发把土地分到农户，很快推广全国，几年内结束了粮食短缺。1979年3月22日起，国务院开始价格改革，第一阶段（到1983年底）提高粮食、油料、棉花等18种主要农产品的收购价，同时提高肉、菜等8种主要副食品的销售价。城里的变化则从街头小吃开始：1979年大批知青返城，就业紧张，回城知青容志仁1979年初领了个体执照，靠100元起家，在广州西华路开了几平方米的“容光”小食店，卖一角钱一份、有粥有粉的“学生餐”，是当时全城最便宜的早餐。1980年8月中央宣布鼓励和扶持个体经济适当发展，理发、修鞋、卖小吃的第一批城市个体户纷纷出现在街头。当时做个体户还不算体面，有人出门怕熟人撞见，要戴大口罩。",
  "src": [S("凤凰网（新华网）：改革开放以来的巨大变化与风云人物——1979年街边创业第一代、容光小食店", "https://news.ifeng.com/mainland/200809/0908_17_770208_2.shtml"), S("Our China Story：22 March 1979 China began to reform price system（18种农产品提价、8种副食品提价）", "https://ourchinastory.com/en/14385"), S("EconPapers：Reform 1979–1989: building market institutions（农村改革结束粮食短缺）", "https://econpapers.repec.org/RePEc:elg:eechap:16489_3")]},
 {"name": "超市进入中国", "cat": "器具与习惯", "era": "改革开放以来", "year": 1981, "when": "1981年4月广州友谊商店超级市场开业；1987年全国约150家超市；1995年家乐福在北京开出大陆首家外资超市", "origin": "外来", "from": "美国、欧洲", "route": "海路",
  "place": "广州环市东路友谊商店", "lng": 113.29, "lat": 23.14,
  "text": "超市这种自选、统一结账的业态20世纪初诞生于美国，大约在1980年前后才传入中国。1981年4月12日，广州友谊商店开出全国第一家超级市场：面积只有约300平方米，货品全部陈列在货架上任顾客自由挑选、电脑结账，但只有十来排货架、卖的是进口商品，要持“外汇券”才能购买，主要服务外国人和华侨，仍吸引大批市民涌来参观。1987年全国已有约150家超市，不过在经济尚不发达的条件下引进超市还面临不少问题。深圳率先取消票证、1992年确立社会主义市场经济目标之后，商超迎来黄金期：1995年底，家乐福在北京国际展览中心南侧开出大陆首家外资超市“创益佳”，到2002年前后，全家每周去大卖场“逛”一次成了时髦。2011年以后，网购冲击实体超市，如今许多超市又接入即时零售平台，下单30分钟送到家。",
  "src": [S("Our China Story：广州友谊商店1981年4月12日开出全国第一间超级市场（300平方米、外汇券）", "https://www.ourchinastory.com/zh/4805"), S("投资界：中国商超30年（友谊商店超市、家乐福创益佳、2011年后电商冲击、即时零售）", "https://news.pedaily.cn/202209/501329.shtml"), S("Blois 1989, European Journal of Marketing：Supermarkets and their Role in Chinese Retailing（1987年中国有150家超市）", "https://www.emerald.com/insight/content/doi/10.1108/EUM0000000000556/full/html"), S("格隆汇：中美零售百年简史（超市约1980年前后传入中国）", "https://m.gelonghui.com/p/300685")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
