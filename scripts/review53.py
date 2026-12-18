#!/usr/bin/env python3
"""为畜牧“关键技术”补出处（鹿、水牛、鸽、驯鹿），完成全部16种动物。可重复运行。"""
import json
from pathlib import Path
R = Path(__file__).resolve().parent.parent / "data"
P = R / "husbandry.json"
h = json.loads(P.read_text(encoding="utf-8"))
foods = {f["name"]: f for f in json.loads((R / "foods.json").read_text(encoding="utf-8"))}
A = {a["animal"]: a for a in h}
def ms(animal, prefix):
    for m in A[animal]["milestones"]:
        for s in m["src"]:
            if s["title"].startswith(prefix): return s
    raise KeyError((animal, prefix))
def tech(animal, title):
    for t in A[animal]["techniques"]:
        if t["title"] == title: return t
    raise KeyError(title)
# —— 鹿 ——
tech("鹿","割茸")["src"] = [ms("鹿","人民日报客户端"), ms("鹿","川观新闻：走进")]
tech("鹿","选种与保种")["src"] = [ms("鹿","马泽芳"), ms("鹿","川观新闻：国家级")]
tech("鹿","智慧养鹿与溯源")["src"] = [ms("鹿","川观新闻：国家级")]
# —— 水牛 ——
tech("水牛","水田役用")["src"] = [ms("水牛","《中国水牛产业》综述：存栏"), ms("水牛","Yue et al."), ms("水牛","联合国粮农组织")]
tech("水牛","杂交改良奶水牛")["src"] = [ms("水牛","《中国水牛产业》综述：摩拉"), ms("水牛","中德农业中心")]  # 尼里-拉菲出自同一篇综述，链接相同，不重复列出
zn = [s for s in foods.get("炸牛奶", {}).get("src", [])][:2]
tech("水牛","水牛奶加工")["src"] = [ms("水牛","网易号：大良"), ms("水牛","澎湃新闻"), ms("水牛","联合国粮农组织")] + zn
# —— 鸽 ——
tech("鸽","引进良种与杂交")["src"] = [ms("鸽","《食品科学》"), ms("鸽","PMC综述")]
t = tech("鸽","种鸽营养与乳鸽生产")
t["text"] = t["text"].replace("名菜“脆皮乳鸽”多取生长期一到两个月的肉鸽。", "")
t["src"] = [ms("鸽","Poultry Science")]
tech("鸽","信鸽训练")["src"] = [ms("鸽","齐鲁晚报"), ms("鸽","澎湃新闻")]
# —— 驯鹿 ——
tech("驯鹿","林中放养")["src"] = [ms("驯鹿","中国作家网（中国民族报）：驯鹿文化"), ms("驯鹿","中新网：中国最后")]
tech("驯鹿","鹿奶与鹿产品")["src"] = [ms("驯鹿","中国非物质文化遗产网"), ms("驯鹿","中国作家网（中国民族报）：驯鹿文化")]
tech("驯鹿","驮运")["src"] = [ms("驯鹿","中国作家网（中国民族报）：驯鹿文化"), ms("驯鹿","中新网：中国最后")]
P.write_text(json.dumps(h, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("炸牛奶来源", len(zn), "；仍缺出处：", [(a["animal"], t["title"]) for a in h for t in a["techniques"] if not t.get("src")])
