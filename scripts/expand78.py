#!/usr/bin/env python3
"""第七十八次扩充（荒年与救济）：粥厂施粥、丁戊奇荒。可重复运行。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "data" / "foods.json"
foods = json.loads(P.read_text(encoding="utf-8"))
names = {f["name"] for f in foods}
def S(t, u=None): return {"title": t, "url": u} if u else {"title": t}
new = [
 {"name": "粥厂施粥", "cat": "器具与习惯", "era": "清", "year": 1690, "when": "清顺治九年（1652年）北京五城始设粥厂，康熙二十九年（1690年）成为定制；民国仍沿用", "origin": "本土",
  "place": "北京外城（五城）", "lng": 116.39, "lat": 39.88,
  "text": "粥厂就是官府或民间在冬季、灾年开设的施粥点，用最省粮的办法让贫民活命。清代北京沿用明代制度，顺治九年（1652年）开始在外城设粥厂，康熙二十九年（1690年）形成定例：每年农历十月初一到次年三月二十日，在五城设十处粥厂，由五城御史和兵马司主管，同时负责平粜（平价卖粮）。灾年或粮价高涨时还会在城郊加设临时粥厂，寺庙和士绅也开私设粥厂，到清末民间粥厂反比官办的多。乾隆朝把粥赈制度定得较完善，但也因吏治腐败、管理僵化、粥厂分布不均而弊端丛生，清代的《皇朝经世文编》里就收了不少批评粥厂的文章。最惨痛的例子发生在丁戊奇荒期间：光绪三年十二月（1878年1月），天津收养妇孺的保生粥厂失火，用芦席搭成的棚寮通道狭窄，看门人又锁上大门，约两千人遇难。民国时期北京仍办粥厂，1931年11月到1932年3月一个冬季，领粥的有约517万人次。",
  "src": [S("堀地明：嘉庆六年北京水灾与嘉庆帝的救荒政策（京都大学人文研，粥厂始于顺治九年、康熙二十九年定制、五城十厂）", "https://www.zinbun.kyoto-u.ac.jp/hub/~rcmcc/09_horichi"), S("京都大学学术资料库：清代北京粥厂的分布与民国1931—1932年给粥人次", "https://repository.kulib.kyoto-u.ac.jp/server/api/core/bitstreams/58b87688-4c0f-4037-9f57-16616c27731f/content"), S("村田辽平：清末北京粥厂考（东洋学报，定例、临时、民设三类粥厂与清人粥厂批评）", "https://toyo-bunko.repo.nii.ac.jp/record/7130/files/gakuho01_100-4-02.pdf"), S("清史研究 2013：乾隆朝粥赈制度及其弊端", "https://qsyj.ruc.edu.cn/EN/Y2013/V0/I4/55"), S("中国数字时代转载：天津保生粥厂大火（据1878年1月25日《申报》）", "https://chinadigitaltimes.net/chinese/?p=572965"), S("邱仲麟：清代北京的粥厂煮赈（《淡江史学》第10期，1999）", "https://ir.sinica.edu.tw/handle/201000000A/1355")]},
 {"name": "丁戊奇荒", "cat": "器具与习惯", "era": "清", "year": 1877, "when": "1875年起旱象初现，1876—1879年大旱，以1877（丁丑）、1878（戊寅）两年最重", "origin": "本土",
  "place": "山西、河南、陕西、直隶、山东", "lng": 112.55, "lat": 37.87,
  "text": "光绪初年的华北大旱，是清代最具毁灭性的一次旱灾。光绪元年（1875年）北方已现旱象，此后连旱四年，山西、河南、陕西、直隶（今河北）、山东五省受灾最重，并波及苏北、皖北、陇东和川北。因为以丁丑、戊寅两年为主，史称“丁戊奇荒”；山西、河南灾情最重，又叫“晋豫奇荒”。庄稼绝收，饥民先吃糠菜，再吃草根树皮，地方志里留下“蔬糠既竭，继以草木”的记载。据估计有950万到1300万人死于饥荒，其中山西约550万；若算上逃荒外迁，人口统计中华北减少约2300万，山西人口减少近一半。研究认为这次大旱与厄尔尼诺—南方涛动有关。大量难民涌入京津，直隶总督把天津的粥厂增设到12处，粥厂除施粥外还收容难民居住。英国传教士李提摩太1876年夏最早公开山东旱荒的消息，向上海外侨募捐救灾。",
  "note": "死亡人数各家估计不一，常见说法为“饿死一千万以上”，西方研究多给出950万—1300万的区间。",
  "src": [S("Wikipedia：Northern Chinese Famine of 1876–1879（死亡950万—1300万、各省分布、厄尔尼诺、李提摩太）", "https://en.wikipedia.org/wiki/Northern_Chinese_Famine_of_1876%E2%80%931879"), S("中华工商时报（新浪财经）：光绪初年华北大旱灾（四年大旱、五省、丁戊奇荒与晋豫奇荒得名、《南江县志》）", "https://finance.sina.com.cn/roll/20100318/00033249246.shtml"), S("MDPI Atmosphere 2020：North China Famine of 1876–1879 的区域社会响应（北京师范大学）", "https://www.mdpi.com/2073-4433/11/4/393"), S("中国数字时代转载：丁戊奇荒中天津粥厂增至12家", "https://chinadigitaltimes.net/chinese/?p=572965"), S("Cambridge：西北旱荒与丁戊奇荒研究", "https://www.cambridge.org/core/product/5693EF8F6E7B5BDAED2802E185D26F56/core-reader")]},
]
added = [f for f in new if f["name"] not in names]
foods += added
foods.sort(key=lambda f: f["year"])
P.write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in foods) + "\n]\n", encoding="utf-8")
print("added", len(added), "total", len(foods))
