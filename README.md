# 中国饮食史资料库

系统整理中国从史前到清代各类食物的来历和演变：主食、肉食与水产、蔬菜、水果与坚果、调味、饮品，以及器具与饮食习惯。

## 一句话脉络

约1万年前，南方种稻、北方种粟黍；约9000年前开始养猪；约4500年前小麦、牛、羊从西方传入。汉代石磨普及，带来面食；汉唐时期，丝绸之路带来“胡”字头的蔬果。宋代铁锅炒菜、高桌合餐、一日三餐定型，这就是今天中餐的雏形。明清时，美洲来的玉米、番薯、辣椒改变了人口规模和地方口味。

## 浏览方式

- **网页**：打开 [`index.html`](index.html)，可以看时间轴，也可以按时期、类别筛选和搜索。网页需要读取 `data/` 下的 JSON，所以要通过 GitHub Pages 或本地服务器打开（`python3 -m http.server`），不能直接双击文件。
- **文档**：直接在 GitHub 上看下面的 Markdown 目录。

## 目录

<!-- TOC:START -->

**按时期**

- [史前](docs/eras/01-prehistory.md)（约2万年前—前21世纪）：13 条
- [先秦](docs/eras/02-pre-qin.md)（夏商周）：26 条
- [秦汉](docs/eras/03-qin-han.md)（前221—220年）：14 条
- [魏晋南北朝](docs/eras/04-wei-jin.md)（220—581年）：10 条
- [隋唐](docs/eras/05-sui-tang.md)（581—960年）：10 条
- [宋](docs/eras/06-song.md)（960—1279年）：15 条
- [元明](docs/eras/07-yuan-ming.md)（1279—1644年）：11 条
- [清](docs/eras/08-qing.md)（1644—1912年）：7 条

**按类别**

- [主食](docs/categories/staples.md)：23 条
- [肉食与水产](docs/categories/meat.md)：15 条
- [蔬菜](docs/categories/vegetables.md)：16 条
- [水果与坚果](docs/categories/fruits.md)：9 条
- [调味](docs/categories/seasonings.md)：17 条
- [饮品](docs/categories/drinks.md)：8 条
- [器具与习惯](docs/categories/customs.md)：18 条

**专题**

- [总时间线](docs/timeline.md)：全部 106 条按年代排列
- [外来食物一览](docs/imports.md)：33 条
- [常见误区](docs/myths.md)
- [文献与来源](docs/sources.md)

<!-- TOC:END -->

## 仓库结构

```
data/foods.json     全部条目（唯一数据源）
data/meta.json      时期、类别、误区、书目、来源
scripts/build.py    从 JSON 生成 docs/ 下的文档和本页目录
docs/               生成的 Markdown（不要手改）
index.html          网页版
```

## 如何补充条目

1. 在 `data/foods.json` 里加一条，字段如下：

   ```json
   {"name":"名称","cat":"类别","era":"时期","year":1200,"when":"显示用的年代","origin":"本土或外来","from":"外来时填来源地","text":"说明","note":"可选备注"}
   ```

   `cat` 和 `era` 必须与 `data/meta.json` 里的名称一致；`year` 只用于排序，公元前写负数。
2. 运行 `python3 scripts/build.py`，重新生成文档。
3. 提交。

## 说明

年代采用考古和史学界的通行说法，史前部分都是约数。标注了来源的条目已对照资料核对过（见 [文献与来源](docs/sources.md)），其余条目依据通行史料整理，引用前请自行核实。
