#!/usr/bin/env python3
"""第一百零九次扩充（金代）：女真人的膳食、正定遗址里的宋金之变（小麦到粟）。并给辽代捺钵条补宣化辽墓茶事壁画。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "金代女真人的膳食", "cat": "器具与习惯", "era": "宋", "year": 1153, "when": "金（1115—1234）；贞元元年（1153）海陵王迁都中都", "origin": "本土",
  "place": "金上京会宁府（今黑龙江阿城）至中都（今北京）", "lng": 126.95, "lat": 45.50,
  "text": "女真人原居今黑龙江一带，1115年完颜阿骨打建立金朝，后灭辽和北宋，与南宋南北对峙，1234年亡于蒙古。金初的政治中心在上京路（今黑龙江阿城一带），贞元元年（1153年）海陵王迁都中都（今北京）后，上京作为女真人的故乡仍受重视。研究认为，金代女真人在与周边民族的长期交流中形成了独特的膳食文化：农业发展提供了丰富的谷物，渔猎和畜牧改善了肉食结构；通过与各地交流，女真人引入了蔬果栽培技术，也养成了饮茶习俗。受农牧渔猎混合经济和寒冷气候的影响，金代女真人的膳食有三个特点：五谷杂粮吃得多样、乳制品吃得多、常吃腌制蔬菜（参见“东北酸菜”）。后来的满族饮食，也被认为继承了祖先女真人的许多传统（参见“粘豆包与满族‘粘饽饽’”）。",
  "src": [S("辽宁工程技术大学学报（2023）：金代女真人的膳食结构与特点（摘要）", "https://search.napstic.cn/literature/periodical/010lngcjsdxxb-shkxb202304011"), S("黑龙江地区金代墓葬概述：金朝存续与上京、迁都中都", "https://www.sinoss.net/uploadfile/2010/1130/7442.pdf"), S("京都大学《东方学报》（古松崇志，2019）：金国灭契丹、北宋与外交礼仪", "https://repository.kulib.kyoto-u.ac.jp/dspace/bitstream/2433/250677/1/jic094_173.pdf"), S("筑波大学《比较民俗研究》：满族的饮食民俗（源自祖先女真族）", "https://tsukuba.repo.nii.ac.jp/record/4418/files/12.pdf")]},
 {"name": "正定遗址里的宋金之变：从小麦到粟", "cat": "主食", "era": "宋", "year": 1130, "when": "北宋地层与金代地层（12世纪宋金易代）", "origin": "本土",
  "place": "河北正定", "lng": 114.57, "lat": 38.14,
  "text": "河北正定靠近燕云十六州，是农耕政权与游牧政权交界处的重要农业区，12世纪由北宋转属金朝，遗址中宋、金两层文化堆积清晰。考古学者对这里出土的炭化作物做了鉴定和测年，共得到21588粒炭化谷粒，其中粟21413粒、小麦133粒，还有353.5克粟粒和55.15克煮过的小米粥残块。在北宋地层中，按估算的实际产量看，小麦可能是主要作物（数量占17.1%，重量占70.2%）；到了金代地层，粟占了数量的99.7%、重量的96.8%，小麦和黍只剩零星。研究者认为这一转变主要由政治地理而非气候造成：金朝以粟征税，并用它供应军粮、官俸和仓储；金朝把大约三百万女真人从东北迁入内地，其中约73%安置在河北、山东，女真人偏爱家乡的小米。12世纪的气候转冷可能伤害了东北怕霜冻的粟，也被视为间接因素。",
  "src": [S("PMC（2022）：正定开元寺南遗址宋金炭化作物与农业转变研究", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9523409")] + [S("辽宁工程技术大学学报（2023）：金代女真人膳食以五谷杂粮为主（摘要）", "https://search.napstic.cn/literature/periodical/010lngcjsdxxb-shkxb202304011")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
for f in foods:
    if f["name"] == "辽代四时捺钵与头鱼宴":
        add = "辽人也饮茶：河北宣化下八里辽墓的壁画里画着茶碾、茶盘、茶炉，桌上摆着白瓷碗碟、盏托和执壶。"
        if "宣化" not in f["text"]:
            f["text"] += add
        u = "https://www.sohu.com/a/669576322_643334"
        if u not in {s.get("url") for s in f["src"]}:
            f["src"].append(S("搜狐（任见《中国茶史》节选）：宣化辽墓壁画中的茶事", u))
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
