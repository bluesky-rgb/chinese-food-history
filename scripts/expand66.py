#!/usr/bin/env python3
"""第六十六次扩充（元代回回食品）：秃秃麻食（麻食、猫耳朵）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "秃秃麻食（麻食、猫耳朵）", "cat": "主食", "era": "元明", "year": 1330, "when": "元代《饮膳正要》《居家必用事类全集》已载", "origin": "外来", "from": "突厥语人群（“回回食品”）", "route": "西域",
  "place": "陕西关中（今以关中麻食、山西猫耳朵最有名）", "lng": 108.94, "lat": 34.26,
  "text": "麻食的名字来自突厥语“tutmaq”，指面条或面片，这个词已见于11世纪的《突厥语大词典》。元代饮膳太医忽思慧的《饮膳正要》“聚珍异馔”收有“秃秃麻食”，注为“手撇面”：用白面六斤做成，配炒羊肉，用好肉汤下炒葱调匀，再加蒜酪、香菜末。元代日用类书《居家必用事类全集》专列“回回食品”十二种，其中七种是阿拉伯语、波斯语或突厥语的音译，秃秃麻食就是一种：把水滑面揉成小弹子大小的剂子，泡在冷水里，用手掌按成小薄饼，煮熟捞出，配煎炒的酸肉吃。14世纪朝鲜汉语课本《朴通事》里也有“撇些秃秃么思”的句子。可见它随“回回”人进入中原，元代已从宫廷吃到民间。名字后来简称“麻食”“麻什”，关中、甘肃至今把小面团用拇指一捻卷成小卷，做烩麻食、炒麻食；山西、北京叫“猫耳朵”，杭州知味观的猫耳朵则配火腿、笋丁做成精致的汤点。",
  "note": "“麻食有两千四百多年历史”之类说法出于民间传说，没有文献依据；元代文献只说“手撇”“手掌按”成薄片，今天卷成小卷的形状是否同样古老，不能确定。",
  "src": [S("中医世家：《饮膳正要》卷一“秃秃麻食”原文", "https://www.zysj.com.cn/lilunshuji/yinshanzhengyao5200/29390.html"), S("CiNii：元代日用类书《居家必用事类》所见回回食品（十二种，七种为阿拉伯、波斯、突厥语音译）", "https://cir.nii.ac.jp/crid/1050282814029954816"), S("百度百科：麻食（tutmaq、《突厥语大词典》、《朴通事》、《居家必用事类全集》引文）", "https://baike.baidu.com/item/%E9%BA%BB%E9%A3%9F/3536250"), S("西安网：猫耳朵与陕西麻食（“秃秃么思”是外来语、形状未具体描述）", "https://www.xiancn.com/content/2020-06/09/content_3597390.htm"), S("杭州网：猫耳朵（知味观的杭式猫耳朵、陕西称麻食）", "https://hznews.hangzhou.com.cn/content/2024-07/12/content_8758004.htm")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
