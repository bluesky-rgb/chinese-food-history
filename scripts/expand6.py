# 第六轮：东北与朝鲜族饮食。保留在仓库里备查。
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
FP, MP = ROOT / "data" / "foods.json", ROOT / "data" / "meta.json"
foods = json.loads(FP.read_text(encoding="utf-8")); meta = json.loads(MP.read_text(encoding="utf-8"))
meta["routes"].setdefault("朝鲜", {"label":"经图们江","from":[129.5,40.0]})
meta["routes"].setdefault("俄国", {"label":"经中东铁路","from":[127.0,50.5]})
NEW = [
 {"name":"东北酸菜","cat":"蔬菜","era":"宋","year":1200,"when":"金代已流行","origin":"本土","place":"辽阳","lng":123.17,"lat":41.27,"text":"把白菜盐渍入缸、隔绝空气发酵，方法与《齐民要术》里的“作菹”一脉相承。金代赵秉文有“辽阳富冬菹”的诗句，宋人也记载女真宴会上摆着盐渍的韭菜、野蒜。漫长冬天没有新鲜蔬菜，一缸酸菜就是一冬的菜；明清“闯关东”又带来了中原的腌菜方法。"},
 {"name":"朝鲜族冷面","cat":"名菜与小吃","era":"清","year":1881,"when":"19世纪后期","origin":"外来","from":"朝鲜半岛","route":"朝鲜","place":"吉林延边","lng":129.5,"lat":42.9,"text":"19世纪中叶朝鲜的《东国岁时记》记载用荞麦面配腌萝卜、白菜和猪肉，叫冷面。1860年代起朝鲜半岛北部灾荒，移民越过图们江垦荒，1881年清朝废除封禁、允许定居，冷面、辣白菜和水稻种植随之扎根延边。"},
 {"name":"哈尔滨红肠与大列巴","cat":"名菜与小吃","era":"清","year":1909,"when":"1900—1909年","origin":"外来","from":"俄国、东欧","route":"俄国","place":"黑龙江哈尔滨","lng":126.63,"lat":45.75,"text":"中东铁路修建后大批侨民来到哈尔滨。1900年俄国商人秋林开设秋林洋行，1909年开办灌肠庄，带来立陶宛风味的熏红肠；俄式大面包“列巴”、格瓦斯也在这里本地化，哈尔滨由此有“中国西餐之都”之称。"},
]
names = {f["name"] for f in foods}
foods += [f for f in NEW if f["name"] not in names]
urls = {s["url"] for s in meta["sources"]}
for s in [
 {"title":"中新网“东西问”：从“菹”到东北酸菜（金代辽阳冬菹）","url":"https://global.hk01.com/世界专题/60394864/美国白宫掀酸菜减肥热-揭秘东北酸菜千年酵香养生密码"},
 {"title":"凤凰网：《黑龙江述略》《奉天通志》中的酸菜","url":"https://news.ifeng.com/a/20141009/42154825_0.shtml"},
 {"title":"腾讯新闻：延吉冷面与朝鲜族移民","url":"https://news.qq.com/rain/a/20260424A05BFB00"},
 {"title":"36氪：秋林洋行1900年、灌肠庄1909年","url":"https://www.36kr.com/p/2619545418391426"},
 {"title":"澎湃新闻：哈尔滨为什么是“中国西餐之都”","url":"https://m.thepaper.cn/newsDetail_forward_31929499"}]:
    if s["url"] not in urls: meta["sources"].append(s)
FP.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in sorted(foods, key=lambda x: x["year"])) + "\n]\n", encoding="utf-8")
MP.write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(len(foods))
