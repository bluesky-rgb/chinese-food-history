# 第五轮扩充：各地各民族饮食，补齐地图西部、北部和华南。保留在仓库里备查。
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
FP, MP = ROOT / "data" / "foods.json", ROOT / "data" / "meta.json"
foods = json.loads(FP.read_text(encoding="utf-8")); meta = json.loads(MP.read_text(encoding="utf-8"))
NEW = [
 {"name":"青稞与糌粑","cat":"主食","era":"史前","year":-1500,"when":"约3500年前","origin":"外来","from":"西亚（大麦经中亚或南亚传入）","route":"西域","place":"西藏阿里、山南","lng":80.1,"lat":32.5,"text":"西藏阿里的墓地出土了约3500年前的裸大麦（青稞），约3000年前山南邦嘎一带已以大麦为主粮。高原气压低，煮饭费柴费时，把青稞炒熟磨粉做成糌粑，省燃料又便于游牧携带。"},
 {"name":"酥油茶","cat":"饮品","era":"秦汉","year":200,"when":"约1800年前","origin":"本土","place":"西藏阿里（故如甲木遗址）","lng":80.1,"lat":32.5,"text":"阿里故如甲木遗址发现了约1800年前来自内地的茶叶实物。茶能解油腻、助消化，配上牦牛的酥油，成为高原日常饮品；唐代以后经茶马互市大量入藏。","note":"文成公主带茶入藏是传说"},
 {"name":"馕","cat":"主食","era":"隋唐","year":700,"when":"唐代已普遍","origin":"外来","from":"中亚","route":"西域","place":"新疆吐鲁番","lng":89.2,"lat":42.95,"text":"唐代的“胡饼”就是馕的前身。吐鲁番阿斯塔那古墓出土过唐代胡饼实物，干燥的气候让它们保存至今；1972年那里还出土了一块唐代宝相花纹月饼式点心，是国内唯一的唐代同类实物。"},
 {"name":"草原奶茶","cat":"饮品","era":"宋","year":965,"when":"宋初起","origin":"本土","place":"北方草原","lng":111.7,"lat":40.8,"text":"《宋史》记载宋初边将派人贩茶到塞外换羊，说明草原牧民那时已开始饮茶。砖茶加奶和盐熬成奶茶，配手把肉、炒米，成为游牧饮食的核心。17世纪后半叶起，经蒙古通往俄国的“万里茶道”兴起。"},
 {"name":"过桥米线","cat":"名菜与小吃","era":"清","year":1850,"when":"相传始于清代","origin":"本土","place":"云南蒙自","lng":103.4,"lat":23.4,"text":"把滚烫的鸡汤、猪骨汤盛在大碗里，浮一层热油保温，生肉片、蔬菜和米线现场下锅烫熟。“秀才娘子送饭过桥”的故事流传很广，具体起源年代说法不一。","note":"起源多为民间传说"},
 {"name":"广式早茶","cat":"器具与习惯","era":"清","year":1830,"when":"清代中后期","origin":"本土","place":"广东广州","lng":113.27,"lat":23.13,"text":"最早是街边的“二厘馆”，花两厘钱就能喝一壶茶、吃两件点心，“一盅两件”由此而来。清代中叶出现第一家较大的茶楼三元楼，清末民国陶陶居、莲香楼等相继开业。2022年广府饮茶习俗列入广东省级非遗。"},
 {"name":"港式奶茶","cat":"饮品","era":"计划经济时期","year":1952,"when":"1940—1950年代","origin":"外来","from":"英式奶茶改良","route":"南海","place":"香港","lng":114.17,"lat":22.28,"text":"林木河1940年代在码头边卖奶茶，染成褐色的布滤袋被工人戏称为“丝袜”；1952年他在中环开设兰芳园。浓茶加淡奶的港式奶茶起初是给码头工人提神的平民饮料，2017年制作技艺列入香港首批非遗代表作名录。"},
]
names = {f["name"] for f in foods}
foods += [f for f in NEW if f["name"] not in names]
for f in foods:
    if f["name"] == "月饼" and "吐鲁番" not in f["text"]:
        f["text"] += "更早的实物见于新疆：吐鲁番阿斯塔那唐墓出土过一块模压烘烤的宝相花纹月饼式点心。"
urls = {s["url"] for s in meta["sources"]}
for s in [
 {"title":"Antiquity：西藏阿里约3500年前的青稞","url":"https://discovery.ucl.ac.uk/id/eprint/10206464"},
 {"title":"马普所：西藏中部约3000年前以大麦为主粮","url":"https://shh.mpg.de/1914795/barley-based-agriculture-in-central-tibet"},
 {"title":"新华网：茶叶入藏与故如甲木遗址","url":"https://www.xinhuanet.com/2021-06/08/c_1127543758.htm"},
 {"title":"新华网：馕与吐鲁番出土唐代胡饼","url":"https://www.news.cn/travel/20260909/b4c7c90813f34393aee4bbcc51caecb7/c.html"},
 {"title":"中新网：吐鲁番出土唐代宝相花纹月饼","url":"https://www.chinanews.com.cn/dxw/2025/10-05/10494228.shtml"},
 {"title":"新民周刊：万里茶道与草原饮茶","url":"https://img1.xinmin.cn/xmzk/2023-01-02/650102.pdf"},
 {"title":"新华网：蒙自过桥米线","url":"https://www.news.cn/politics/20250114/68ba58e5a2f748fe85593a5abdf35623/c.html"},
 {"title":"广州市政府：一盅两件与二厘馆","url":"https://www.gz.gov.cn/zlgz/whgz/content/post_8576851.html"},
 {"title":"人民日报海外版：港式奶茶与兰芳园","url":"https://paper.people.com.cn/hwbwap/html/2023-11/25/content_26028787.htm"}]:
    if s["url"] not in urls: meta["sources"].append(s)
FP.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in sorted(foods, key=lambda x: x["year"])) + "\n]\n", encoding="utf-8")
MP.write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(len(foods), "条；来源", len(meta["sources"]))
