#!/usr/bin/env python3
"""在 meta.json 中加入考古遗址图层数据（出处均沿用已核实的食物条目来源）。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "meta.json"
M = json.loads(P.read_text(encoding="utf-8"))
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
M["sites"] = sorted([
 {"name": "仙人洞", "year": -18000, "place": "江西万年", "lng": 117.1, "lat": 28.7, "age": "约2万年前",
  "finds": "世界最早的陶器之一", "text": "洞穴里出土的陶片测年约2万至1.9万年前。有了陶器，食物才能放在火上煮。",
  "src": [S("Wu et al. 2012，Science", "https://ui.adsabs.harvard.edu/abs/2012Sci...336.1696W/abstract")]},
 {"name": "南庄头", "year": -8000, "place": "河北徐水", "lng": 115.66, "lat": 39.0, "age": "约1万年前",
  "finds": "中国最早的家犬", "text": "出土的家犬骨骼距今约1万年，是目前中国最早的家犬遗存。",
  "src": [S("贵阳日报：中国动物资源标本库", "https://rb.gywb.cn/epaper/gyrb/res/2026-01/29/A08/gyrbgyrb20260129A08.pdf")]},
 {"name": "上山", "year": -8000, "place": "浙江浦江", "lng": 119.9, "lat": 29.5, "age": "约1万年前",
  "finds": "早期栽培稻、稻米酿酒", "text": "上山文化已人工栽培水稻；陶器残留物显示约1万年前已用稻米发酵酿酒。",
  "src": [S("央视新闻联播：上山遗址确认已人工栽培水稻", "https://china.huanqiu.com/article/4ND2PPKtmkt"),
          S("光明网：上山遗址1万年前已能酿酒", "https://m.gmw.cn/toutiao/2024-12/12/content_1303920817.htm")]},
 {"name": "磁山", "year": -8000, "place": "河北武安", "lng": 114.11, "lat": 36.57, "age": "约1万—8700年前",
  "finds": "装满黍的储粮窖穴", "text": "早期窖穴里存的全是黍，约8700年前起才出现少量粟，说明北方最早驯化的谷物是黍。",
  "src": [S("吕厚远等 2009，PNAS", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2678631")]},
 {"name": "贾湖", "year": -7000, "place": "河南舞阳", "lng": 113.6, "lat": 33.6, "age": "约9000年前",
  "finds": "最早的家猪、栽培粳稻、混酿饮料", "text": "出土了中国目前最早的家猪；陶器残留显示当时用稻米、蜂蜜和水果混酿发酵饮料。",
  "src": [S("科技日报：中国最早家猪出自贾湖", "https://cssn.cn/kgxc/kgxc_kgsb/202207/t20220728_5431285.shtml"),
          S("McGovern等 2004，PNAS", "https://pmc.ncbi.nlm.nih.gov/articles/PMC539767/")]},
 {"name": "井头山", "year": -6000, "place": "浙江余姚", "lng": 121.38, "lat": 30.05, "age": "约8300—7800年前",
  "finds": "海贝、海鱼骨、木桨和鱼罩", "text": "中国沿海年代最早的贝丘遗址，堆满先民吃剩的海贝壳和海鱼骨，还有渔具。",
  "src": [S("新华网：走进浙江余姚井头山遗址", "https://www.news.cn/culture/20251225/d1193960febb43a595a0956d18ba33b0/c.html")]},
 {"name": "河姆渡·田螺山", "year": -5000, "place": "浙江余姚", "lng": 121.2, "lat": 29.95, "age": "约7000年前",
  "finds": "稻谷、陶甑、驯化的鹅、大量鱼骨", "text": "稻作、湿地捕鱼和采集并重；出现了底部带孔的陶甑，田螺山还有本地圈养的雁（家鹅）。",
  "src": [S("第四纪研究2021：田螺山遗址的动物资源利用", "https://html.rhhz.net/DSJYJ/20210127.htm"),
          S("Eda et al. 2022，PNAS：田螺山驯化鹅", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8944903"),
          S("《故宫文物月刊》：上古时代的蒸食用器", "https://www.airitilibrary.com/Article/Detail/P20160628001-199412-201609070054-201609070054-167-215")]},
 {"name": "西山坪", "year": -2650, "place": "甘肃天水", "lng": 105.7, "lat": 34.6, "age": "约4650年前",
  "finds": "早期炭化小麦", "text": "出土了中国较早的小麦遗存，是小麦从西亚经西北传入的证据之一。",
  "src": [S("Li et al. 2007", "https://agris.fao.org/search/zh/records/65de229c4c5aef494fda2605")]},
 {"name": "山台寺", "year": -2500, "place": "河南柘城", "lng": 115.3, "lat": 34.1, "age": "约4500年前",
  "finds": "中原最早的家养黄牛", "text": "黄牛原产西亚，山台寺的牛骨是中原目前最早的家养黄牛遗存。",
  "src": [S("贵阳日报：中国动物资源标本库", "https://rb.gywb.cn/epaper/gyrb/res/2026-01/29/A08/gyrbgyrb20260129A08.pdf")]},
 {"name": "喇家", "year": -2000, "place": "青海民和", "lng": 102.8, "lat": 35.9, "age": "约4000年前",
  "finds": "一碗小米面条、家养绵羊", "text": "倒扣的陶碗里留着直径约3毫米、长50多厘米的面条，用粟和少量黍做成；遗址还有家养绵羊。",
  "src": [S("Lu et al. 2005，Nature", "https://www.nature.com/articles/437967a.pdf")]},
 {"name": "格布赛鲁", "year": -1500, "place": "西藏阿里", "lng": 80.1, "lat": 32.5, "age": "约3500年前",
  "finds": "西藏最早的青稞", "text": "墓地出土的裸大麦（青稞）是西藏目前最早的青稞实物。",
  "src": [S("Tang et al. 2025，Antiquity", "https://discovery.ucl.ac.uk/id/eprint/10206464")]},
 {"name": "小高", "year": -7000, "place": "山东淄博", "lng": 118.05, "lat": 36.8, "age": "约9000年前",
  "finds": "炭化小豆（赤豆）", "text": "出土的炭化小豆比此前国内同类发现早约4000年，说明“粟类加豆类”的北方旱作体系很早就开始形成。",
  "src": [S("齐鲁晚报（环球网）：小高遗址9000年前炭化小豆", "https://china.huanqiu.com/article/4OgPGTYBE6x")]},
 {"name": "唐户", "year": -5800, "place": "河南新郑", "lng": 113.7, "lat": 34.4, "age": "约7800年前",
  "finds": "粟、黍与水稻同时种植", "text": "裴李岗文化遗址。植硅体和石磨盘残留淀粉显示，当时以种粟为主、兼种水稻，还采集橡子、莲藕。",
  "src": [S("Zhang et al. 2012，PLOS ONE", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3524165"),
          S("第四纪研究2015：唐户遗址石器淀粉粒分析", "https://html.rhhz.net/DSJYJ/20150122.htm")]},
 {"name": "二里头", "year": -1700, "place": "河南偃师", "lng": 112.68, "lat": 34.70, "age": "约3800—3500年前",
  "finds": "粟、稻、小麦、大豆；役用黄牛", "text": "早期王朝都城。居民主食兼有粟和稻，粟比例更高；黄牛多养到成年，有的骨骼有劳役病变，还有外地运来的猪、牛、羊。",
  "src": [S("第四纪研究2018：二里头陶器残留物稳定同位素分析", "https://html.rhhz.net/DSJYJ/20180609.htm"),
          S("人民日报：科技考古助力中华文明探源", "https://paper.people.com.cn/rmrbwap/html/2023-01/07/nw.D110000renmrb_20230107_1-07.htm")]},
 {"name": "殷墟", "year": -1300, "place": "河南安阳", "lng": 114.3, "lat": 36.1, "age": "约3300年前",
  "finds": "中国最早可确认的家鸡、铜箸", "text": "商代晚期都城。家鸡骨骼是中国目前可确认最早的；1005号墓出土6支铜箸。",
  "src": [S("Peters et al. 2022，PNAS", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9214543"),
          S("澎湃：筷子文化圈", "https://www.thepaper.cn/newsDetail_forward_2729666")]},
]
, key=lambda t: t["year"])
P.write_text(json.dumps(M, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("sites", len(M["sites"]))
