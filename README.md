# 中国饮食史资料库

以**地图和时间**为主线，系统整理中国从史前到今天各类食物的来历和演变：主食、肉食与水产、蔬菜、水果与坚果、调味、饮品、名菜与小吃、器具与饮食习惯，并专门梳理了**畜牧与养殖**——猪、牛（含牦牛）、羊、马、驴、骆驼、家禽、鱼、蜜蜂、蚕、兔、鹿、水牛、鸽、驯鹿、牦牛、狗、猫是怎么驯养的，用过哪些关键技术。

## 一句话脉络

约1万年前，南方种稻、北方种粟黍；约9000年前开始养猪；约4500年前小麦、牛、羊从西方传入。汉代石磨普及，带来面食；汉唐时期，丝绸之路带来“胡”字头的蔬果。宋代铁锅炒菜、高桌合餐、一日三餐定型，这就是今天中餐的雏形。明清时，美洲来的玉米、番薯、辣椒改变了人口规模和地方口味。20世纪经历了票证定量供应，杂交水稻和包产到户带来增产，蔬菜大棚、洋快餐、外卖相继改变了餐桌；2025年全国肉类产量首次超过1亿吨。

## 浏览方式

- **网页**：打开 [`index.html`](index.html)。主体是一张中国地图加一条时间轴：选一个时期（或按播放），地图上就会标出那时出现的食物、畜牧养殖事件，以及外来作物的传入路线。下面有畜牧专题和可搜索的条目库。网页需要读取 `data/` 下的 JSON，所以要通过 GitHub Pages 或本地服务器打开（`python3 -m http.server`），不能直接双击文件。
- **文档**：直接在 GitHub 上看下面的 Markdown 目录。

## 目录

<!-- TOC:START -->

**按时期**

- [史前](docs/eras/01-prehistory.md)（约2万年前—前21世纪）：25 条
- [先秦](docs/eras/02-pre-qin.md)（夏商周）：40 条
- [秦汉](docs/eras/03-qin-han.md)（前221—220年）：36 条
- [魏晋南北朝](docs/eras/04-wei-jin.md)（220—581年）：32 条
- [隋唐](docs/eras/05-sui-tang.md)（581—960年）：35 条
- [宋](docs/eras/06-song.md)（960—1279年）：51 条
- [元明](docs/eras/07-yuan-ming.md)（1279—1644年）：63 条
- [清](docs/eras/08-qing.md)（1644—1912年）：113 条
- [民国](docs/eras/09-republic.md)（1912—1949年）：41 条
- [计划经济时期](docs/eras/10-planned.md)（1949—1978年）：34 条
- [改革开放以来](docs/eras/11-reform.md)（1978年至今）：77 条

**按类别**

- [主食](docs/categories/staples.md)：89 条
- [肉食与水产](docs/categories/meat.md)：52 条
- [蔬菜](docs/categories/vegetables.md)：41 条
- [水果与坚果](docs/categories/fruits.md)：36 条
- [调味](docs/categories/seasonings.md)：43 条
- [饮品](docs/categories/drinks.md)：56 条
- [器具与习惯](docs/categories/customs.md)：97 条
- [名菜与小吃](docs/categories/dishes.md)：133 条

**畜牧与养殖**

- [猪](docs/husbandry/pig.md)：14 个节点，5 项技术
- [牛](docs/husbandry/cattle.md)：12 个节点，5 项技术
- [羊](docs/husbandry/sheep.md)：9 个节点，3 项技术
- [马](docs/husbandry/horse.md)：12 个节点，5 项技术
- [家禽](docs/husbandry/poultry.md)：11 个节点，4 项技术
- [鱼与水产](docs/husbandry/fish.md)：14 个节点，5 项技术
- [蜜蜂](docs/husbandry/bee.md)：6 个节点，4 项技术
- [驴](docs/husbandry/donkey.md)：7 个节点，3 项技术
- [骆驼](docs/husbandry/camel.md)：7 个节点，3 项技术
- [蚕](docs/husbandry/silkworm.md)：8 个节点，3 项技术
- [兔](docs/husbandry/rabbit.md)：7 个节点，3 项技术
- [鹿](docs/husbandry/deer.md)：7 个节点，3 项技术
- [水牛](docs/husbandry/buffalo.md)：7 个节点，3 项技术
- [鸽](docs/husbandry/pigeon.md)：8 个节点，3 项技术
- [驯鹿](docs/husbandry/reindeer.md)：8 个节点，3 项技术
- [牦牛](docs/husbandry/yak.md)：7 个节点，3 项技术
- [狗](docs/husbandry/dog.md)：7 个节点，3 项技术
- [猫](docs/husbandry/cat.md)：7 个节点，3 项技术

**专题**

- [总时间线](docs/timeline.md)：全部 547 条按年代排列
- [外来食物一览](docs/imports.md)：95 条
- [当代餐桌数据](docs/stats.md)：粮食、肉类、水产产量
- [地方菜系](docs/cuisines.md)：8 个
- [考古遗址](docs/sites.md)：15 处
- [节令食俗](docs/festivals.md)：14 个节日
- [覆盖情况](docs/coverage.md)：时期×类别统计，标出薄弱处
- [按城市浏览](docs/cities.md)：10 座城市的条目年表
- [常见误区](docs/myths.md)
- [文献与来源](docs/sources.md)
- [复查记录](docs/audit.md)：已修正的问题与遗留事项

<!-- TOC:END -->

## 仓库结构

```
data/foods.json     全部食物条目（含地点坐标、传入路线）
data/husbandry.json 畜牧与养殖：每种动物的关键技术和发展节点
data/stats.json     当代数据：1949年以来粮食、肉类、水产产量
data/linkcheck.json    出处链接抽查记录
data/meta.json      时期、类别、传入路线、地方菜系、误区、书目、来源
scripts/places.py   给条目补坐标的一次性脚本（备查）
scripts/expand3.py  第三轮扩充脚本（备查）
scripts/expand4.py  第四轮扩充脚本（备查）
scripts/expand5.py  第五轮：各地各民族饮食（备查）
scripts/expand6.py  第六轮：东北与朝鲜族饮食（备查）
scripts/expand7.py   第七次扩充：地方与少数民族饮食（备查）
scripts/expand8.py   第八次扩充：徽州、客家、傣族、彝族饮食（备查）
scripts/expand9.py   第九次扩充：西北、闽、瑶族饮食与中餐申遗（备查）
scripts/expand10.py  第十次扩充：东北、海南、西藏饮食（备查）
scripts/expand11.py  第十一次扩充：江浙与西北名食（备查）
scripts/expand12.py  第十二次扩充：热干面、煎饼馃子（备查）
scripts/expand13.py  第十三次扩充：山西与湖南名食（备查）
scripts/expand14.py  第十四次扩充：福建、江西、贵州名食（备查）
scripts/expand15.py  第十五次扩充：广西、云南、内蒙古名食（备查）
scripts/expand16.py  第十六次扩充：港澳台与海外华人饮食（备查）
scripts/expand17.py  第十七次扩充：节令食俗（备查）
scripts/expand18.py  第十八次扩充：节令食俗续（备查）
scripts/expand19.py  第十九次扩充：七夕、端午食俗（备查）
scripts/expand20.py  第二十次扩充：二月二、冬至食俗（备查）
scripts/review1.py  复查第一轮：核对史前条目、加出处（备查）
scripts/review2.py  复查第二轮：青稞、葵和汉唐条目（备查）
scripts/review3.py  复查第三轮：宋到清的条目（备查）
scripts/review4.py  复查第四轮：民国到当代的条目（备查）
scripts/review5.py  复查第五轮：计划经济与改革开放时期（备查）
scripts/review6.py  复查第六轮：给古籍条目标原书篇目（备查）
scripts/review7.py  复查第七轮：剩余条目补出处（备查）
scripts/review8.py  复查第八轮：外来作物（备查）
scripts/review9.py  复查第九轮：剩余条目（备查）
scripts/review10.py 复查第十轮：油条、金华火腿、菠萝、公共食堂等（备查）
scripts/review11.py 复查第十一轮：宋代饮食变革、草原奶茶、豆浆（备查）
scripts/review12.py 复查第十二轮：畜牧与养殖的发展节点（备查）
scripts/review13.py 复查第十三轮：人工孵化、北京填鸭、西方蜜蜂（备查）
scripts/review14.py 复查第十四轮：鸬鹚、猪种西传、家鱼繁殖、桑基鱼塘（备查）
scripts/review15.py 复查第十五轮：畜牧栏剩余节点（备查）
scripts/review16.py 复查第十六轮：最后5条补出处（备查）
scripts/review17.py 第十七轮：畜牧专题补节点（备查）
scripts/review18.py 第十八轮：全站复查，修失效链接与时期（备查）
scripts/review19.py  第十九轮：畜牧专题新增“驴”（备查）
scripts/review20.py  第二十轮：饺子补写名称演变与过年习俗（备查）
scripts/review21.py  第二十一轮：扩写芝麻、菠菜、花生、番茄、酱油（备查）
scripts/review22.py  第二十二轮：扩写大蒜、南瓜、茄子、胡椒、豆腐（备查）
scripts/review23.py  第二十三轮：扩写核桃、石榴、黄瓜、莴苣、香菜、豌豆与蚕豆（备查）
scripts/review24.py  第二十四轮：扩写葱与薤、韭、脯与腊、茱萸、豉、酪与酥（备查）
scripts/review25.py  第二十五轮：扩写《茶经》、醋、粽子、西瓜、藏冰与冰鉴、花椒（备查）
scripts/review26.py  第二十六轮：扩写竹笋、姜、鸭、《随园食单》、饴与蜜、芥（备查）
scripts/review27.py  第二十七轮：扩写葡萄、螃蟹、汤圆、馄饨、包子与馒头、《饮膳正要》（备查）
scripts/review28.py  第二十八轮：扩写柑橘、胡床、茶、蔗糖、荔枝、五果（备查）
scripts/review29.py  第二十九轮：扩写辣椒、葡萄酒、拨霞供、散茶冲泡、鼎与列鼎、大麦（备查）
scripts/review30.py  第三十轮：扩写家猪、羊肉为尊、占城稻、菘、铁锅与炒、席地而坐与分餐（备查）
scripts/review31.py  第三十一轮：扩写点茶与斗茶、夜市与饭馆、陶器、酒、脍、统购统销（备查）
scripts/review32.py  第三十二轮：扩写盐与梅、羹、豆酱、石磨与面粉、饼、大豆（备查）
scripts/review33.py  第三十三轮：扩写醢、蔓菁与萝卜、荞麦、葵、《齐民要术》、东坡肉（备查）
scripts/review34.py  第三十四轮：扩写喇家面条、稻、满汉席、宫保鸡丁、六畜与太牢（备查）
scripts/review35.py  第三十五轮：扩写正德禁猪、豆浆、味精、咖啡、一日两餐、胡萝卜（备查）
scripts/review36.py  第三十六轮：扩写豆芽、粟、鹅、啤酒、北京烤鸭、麻婆豆腐（备查）
scripts/review37.py  第三十七轮：扩写酥油茶、家鸡、筷子、狗、地方菜系（备查）
scripts/review38.py  第三十八轮：扩写肉类产量破亿吨、一日三餐、烧酒、速冻汤圆与水饺、以辣代盐（备查）
scripts/review39.py  第三十九轮：畜牧专题新增“骆驼”（备查）
scripts/review40.py  第四十轮：畜牧专题新增“蚕”（备查）
scripts/expand21.py  第二十一次扩充：莲藕、香菇、蚝与蚝油、重庆火锅（备查）
scripts/expand22.py  第二十二次扩充：梨、柿、芋、海参与鱼翅（备查）
scripts/expand23.py  第二十三次扩充：木耳、山药、腐乳、珍珠奶茶与新式茶饮（备查）
scripts/expand24.py  第二十四次扩充：紫菜、粉丝、冰糖葫芦、鸡蛋（备查）
scripts/expand25.py  第二十五次扩充：醪糟、陕西凉皮、广式腊肠（备查）
scripts/expand26.py  第二十六次扩充：烧卖、粉蒸肉、锅盔（备查）
scripts/expand27.py  第二十七次扩充：凉茶、叉烧、狮子头（备查）
scripts/expand28.py  第二十八次扩充：德州扒鸡、道口烧鸡（备查）
scripts/expand29.py  第二十九次扩充：豆豉、符离集烧鸡、沟帮子熏鸡（备查）
scripts/expand30.py  第三十次扩充：河豚、腐竹、长江禁渔与消失的江鲜（备查）
scripts/expand31.py  第三十一次扩充：菜篮子工程、农村学生营养餐、反食品浪费法（备查）
scripts/expand32.py  第三十二次扩充：《周礼》中的食官、烧尾宴、四司六局（备查）
scripts/expand33.py  第三十三次扩充：祭灶与灶糖、立夏食俗、贴秋膘，节日表补小年立夏立秋（备查）
scripts/review41.py  第四十一轮：畜牧专题新增“兔”（备查）
scripts/review42.py  第四十二轮：畜牧专题新增“鹿”（备查）
scripts/review43.py  第四十三轮：畜牧专题新增“水牛”（备查）
scripts/expand34.py  第三十四次扩充：双皮奶、姜撞奶、炸牛奶（备查）
scripts/expand35.py  第三十五次扩充：新增肠粉，扩写广式早茶（备查）
scripts/review44.py  第四十四轮：畜牧专题新增“鸽”（备查）
scripts/expand36.py  第三十六次扩充：潮汕卤鹅、客家酿豆腐、泉州面线糊（备查）
scripts/audit_data.py  全库自检（只读，不改数据）
scripts/cities.py  在 meta.json 写入“按城市浏览”的城市表
scripts/review45.py  第四十五轮：合并重复条目“豉”与“豆豉”
scripts/review46.py  第四十六轮：origin 统一为本土/外来，补全烧酒来源与阿剌吉文献
scripts/expand37.py  第三十七次扩充：担担面、老北京炸酱面、河南烩面；修订兰州牛肉面备注（备查）
scripts/review47.py  第四十七轮：畜牧专题新增“驯鹿”（备查）
scripts/expand38.py  第三十八次扩充：按缺口补汉代烤串、樱桃宴、罐头、宁夏枸杞、老干妈（备查）
scripts/expand39.py  第三十九次扩充：结球甘蓝、汽水、狗不理包子、海派罗宋汤（备查）
scripts/expand40.py  第四十次扩充：搪瓷、台湾凤梨罐头、生猪派购与肉票、赣南脐橙、碘盐（备查）
scripts/expand41.py  第四十一次扩充：上海工部局宰牲场、西洋菜、青海湖湟鱼、重庆小面（备查）
scripts/expand42.py  第四十二次扩充：周代八珍、《招魂》楚宴、阳光玫瑰葡萄（备查）
scripts/expand43.py  第四十三次扩充：萨其马与满族饽饽、拉萨甜茶馆、预制菜（备查）
scripts/expand44.py  第四十四次扩充：海南椰子、哈密瓜、茅台酒（备查）
scripts/expand45.py  第四十五次扩充：蒙古族奶食、澳门土生葡人菜、盐池滩羊（备查）
scripts/expand46.py  第四十六次扩充：浆水与浆水面、湘西腊肉（备查）
scripts/expand47.py  第四十七次扩充：乌龙茶（青茶）（备查）
scripts/expand48.py  第四十八次扩充：正山小种红茶、普洱茶与普洱贡茶、西湖龙井、福鼎白茶（备查）
scripts/expand49.py  第四十九次扩充：君山银针与黄茶、安化黑茶与茯砖茶、六堡茶（备查）
scripts/expand50.py  第五十次扩充：酒曲（曲蘖）、张裕酿酒公司（备查）
scripts/expand51.py  第五十一次扩充：冰箱与电饭煲（备查）
scripts/expand52.py  第五十二次扩充：灶（从火塘到汉代陶灶）（备查）
scripts/review48.py  畜牧专题新增牦牛（备查）
scripts/review49.py  畜牧关键技术补出处：猪、牛（备查）
scripts/review50.py  畜牧关键技术补出处：羊、马（备查）
scripts/review51.py  畜牧关键技术补出处：家禽、鱼与水产（备查）
scripts/review52.py  畜牧关键技术补出处：蜜蜂、驴、骆驼、蚕、兔（备查）
scripts/review53.py  畜牧关键技术补出处：鹿、水牛、鸽、驯鹿（全部完成）（备查）
scripts/review54.py  畜牧专题新增狗（备查）
scripts/review55.py  畜牧专题新增猫（备查）
scripts/expand53.py  第五十三次扩充：土笋冻、沙茶酱（备查）
scripts/expand54.py  第五十四次扩充：冻梨与东北冻货（备查）
scripts/expand55.py  第五十五次扩充：徽州毛豆腐、武昌鱼（备查）
scripts/expand56.py  第五十六次扩充：莜面、平遥牛肉（备查）
scripts/expand57.py  第五十七次扩充：折耳根、岐山臊子面（备查）
scripts/expand58.py  第五十八次扩充：天水麻辣烫（备查）
scripts/expand59.py  第五十九次扩充：居延汉简里的戍卒口粮（备查）
scripts/expand60.py  第六十次扩充：睡虎地秦简《仓律》的口粮标准（备查）
scripts/expand61.py  第六十一次扩充：《传食律》里的公务伙食标准（备查）
scripts/expand62.py  第六十二次扩充：《二年律令》里的赐食、赐酒与脯肉禁令（备查）
scripts/review56.py  第五十六次复核：马、牛、鱼补秦汉简牍（马禖、马料、牛刍、禁渔期）（备查）
scripts/review57.py  第五十七次复核：马料、牛刍换用带简号释文与侯旭东研究（备查）
scripts/review58.py  第五十八次复核：猪、家禽补里耶秦简（备查）
scripts/expand63.py  第六十三次扩充：交河郡市估案、敦煌寺院的饮食账（备查）
scripts/expand64.py  第六十四次扩充：汴京的正店与食店、临安茶肆（备查）
scripts/expand65.py  第六十五次扩充：蟹酿橙、《吴氏中馈录》（备查）
scripts/expand66.py  第六十六次扩充：秃秃麻食（麻食、猫耳朵）（备查）
scripts/expand67.py  第六十七次扩充：《救荒本草》、李渔《闲情偶寄·饮馔部》（备查）
scripts/expand68.py  第六十八次扩充：《醒园录》（备查）
scripts/expand69.py  第六十九次扩充：机器面粉厂、冠生园（备查）
scripts/expand70.py  第七十次扩充：可口可乐重返中国、火腿肠（备查）
scripts/review59.py  第五十九次复核：牛补中国荷斯坦牛、家禽补国产白羽肉鸡（备查）
scripts/review60.py  第六十次复核：猫补“城镇猫多过狗”（备查）
scripts/review61.py  第六十一次复核：猕猴桃、螺蛳粉补证改写（备查）
scripts/review62.py  第六十二次复核：粮票、粮票取消、小龙虾补证改写（备查）
scripts/review63.py  第六十三次复核：皮蛋、月饼、胡饼补证改写（备查）
scripts/review64.py  第六十四次复核：馕、东北酸菜、朝鲜族冷面补证改写（备查）
scripts/review65.py  第六十五次复核：高粱、哈尔滨红肠与大列巴、外卖与线上买菜补证改写（备查）
scripts/review66.py  第六十六次复核：壮族五色糯米饭补证改写（备查）
scripts/review67.py  第六十七次复核：猪专题早期节点补证（家字、猪圈厕所、齐民要术、猪肉颂）（备查）
scripts/review68.py  第六十八次复核：猪专题贾湖、梅山猪、非洲猪瘟等节点补证（备查）
scripts/review69.py  第六十九次复核：牛专题黄牛传入、牢、曲辕犁补证（备查）
scripts/review70.py  第七十次复核：羊、马专题早期节点补证（备查）
scripts/review71.py  第七十一次复核：少牢用羊、天马与苜蓿、茶马互市补证（备查）
scripts/review72.py  第七十二次复核：舒凫舒雁、养鱼经、捞苗养家鱼、鸬鹚捕鱼补证（备查）
scripts/review73.py  第七十三次复核：殷墟家鸡、人工孵化、稻田养鸭、北京鸭、桑基鱼塘、海带补证（备查）
scripts/review74.py  第七十四次复核：姜岐养蜂、家驴寻祖、儒莲译本、圣水牛补证（备查）
scripts/review75.py  第七十五次复核：西方蜜蜂、进口兔头、可持续猎鹿、水牛基因组补证（备查）
scripts/expand71.py  第七十一次扩充：莼羹鲈脍、馓子、槐叶冷淘、饆饠（备查）
scripts/expand72.py  第七十二次扩充：盐铁官营与盐铁会议、四川井盐（备查）
scripts/expand73.py  第七十三次扩充：酥山、胡姬酒肆（备查）
scripts/expand74.py  第七十四次扩充：梁武帝断酒肉、素分茶与仿荤素菜（备查）
scripts/expand75.py  第七十五次扩充：常平仓、含嘉仓、通州漕仓（备查）
scripts/expand76.py  第七十六次扩充：赫哲族全鱼宴、白族乳扇、苗侗腌鱼（备查）
scripts/expand77.py  第七十七次扩充：马奶酒、黎族山兰稻与山兰酒（备查）
scripts/expand78.py  第七十八次扩充：粥厂施粥、丁戊奇荒（备查）
scripts/expand79.py  第七十九次扩充：田赋征实与粮食库券、1942年河南大饥荒（备查）
scripts/expand80.py  第八十次扩充：豆汁儿、胡辣汤、生煎馒头（备查）
scripts/expand81.py  第八十一次扩充：饵块与腾冲大救驾、三鲜豆皮（备查）
scripts/expand82.py  第八十二次扩充：光禄寺与尚膳监、清宫御茶膳房与膳底档（备查）
scripts/expand83.py  第八十三次扩充：农副产品提价与街头小食店、超市进入中国（备查）
scripts/expand84.py  第八十四次扩充：《南方草木状》与黄猄蚁护柑、石崇王恺斗富（备查）
scripts/expand85.py  第八十五次扩充：壶中古酒、漆耳杯与“君幸酒”（备查）
scripts/expand86.py  第八十六次扩充：韩彦直《橘录》、陈仁玉《菌谱》（备查）
scripts/expand87.py  第八十七次扩充：丝瓜、苦瓜、向日葵与葵花籽（备查）
scripts/expand88.py  第八十八次扩充：芒果、木薯（备查）
scripts/expand89.py  第八十九次扩充：《养小录》、粥谱、《素食说略》（备查）
scripts/expand90.py  第九十次扩充：棒冰与城市冷饮厂、每天一杯奶、三聚氰胺奶粉事件（备查）
scripts/expand91.py  第九十一次扩充：“地沟油”整治、“瘦肉精”与“健美猪”（备查）
scripts/expand92.py  第九十二次扩充：贝丘、从石磨盘磨棒到杵臼（备查）
scripts/expand93.py  第九十三次扩充：柿子滩冰期磨盘、橡子；修正孙琮墓出土年份（备查）
scripts/expand94.py  第九十四次扩充：马王堆一号汉墓随葬食品与遣策、悬泉置伙食账（备查）
scripts/review76.py  第七十六次复查：黍、黄牛绵羊山羊补第二出处并修订（备查）
scripts/expand95.py  第九十五次扩充：寒食散的冷食热酒、元代站赤分例（备查）
scripts/expand96.py  第九十六次扩充：千叟宴、明代款待朝贡使臣（备查）
scripts/expand97.py  第九十七次扩充：卫生餐台与公筷公勺、2020年公筷行动（备查）
scripts/expand98.py  第九十八次扩充：西南联大“八宝饭”、爱国卫生运动与“除四害”（备查）
scripts/expand99.py  第九十九次扩充：泉州湾宋代海船香料、悦宾饭馆（备查）
scripts/expand100.py  第一百次扩充：隆庆开海与月港；充实“番薯”（备查）
scripts/expand101.py  第一百零一次扩充：棚民与山地玉米、湖广填四川与移民的餐桌（备查）
scripts/review77.py  第七十七次复查：第91—101次扩充条目地名与坐标（备查）
scripts/expand102.py  第一百零二次扩充：闯关东与东北大粮仓、粘豆包与满族粘饽饽（备查）
scripts/expand103.py  第一百零三次扩充：宋代饮子熟水渴水、蜜煎与果子；四司六局补出处（备查）
scripts/expand104.py  第一百零四次扩充：盖碗茶、化隆人与兰州拉面（备查）
scripts/expand105.py  第一百零五次扩充：天津起士林、凯司令与海派西点（备查）
scripts/expand106.py  第一百零六次扩充：开元胡食之风、撒马尔罕的金桃（备查）
scripts/expand107.py  第一百零七次扩充：吴越国的茶与汤神、韩熙载夜宴图里的宴席（备查）
scripts/expand108.py  第一百零八次扩充：辽代四时捺钵与头鱼宴、西夏的多元饮食（备查）
scripts/expand109.py  第一百零九次扩充：金代女真人的膳食、正定遗址宋金之变；辽代条补茶事（备查）
scripts/expand110.py  第一百一十次扩充：诈马宴与质孙服、居家必用里的回回食品（备查）
scripts/review78.py  第七十八次复查：第102—110次扩充条目核对，正定条补出处（备查）
scripts/expand111.py  第一百一十一次扩充：胡椒苏木折俸、金瓶梅里的晚明饮食（备查）
scripts/expand112.py  第一百一十二次扩充：高濂遵生八笺饮馔服食笺、扬州画舫录里的家庖名菜（备查）
scripts/expand113.py  第一百一十三次扩充：上海三角地菜场与近代室内菜场、北京四大菜市场（备查）
scripts/expand114.py  第一百一十四次扩充：稻香村、京八件与点心匣子（备查）
scripts/expand115.py  第一百一十五次扩充：六必居与京城酱园、槐茂与三和四美（备查）
scripts/expand116.py  第一百一十六次扩充：镇江香醋与恒顺、阆中保宁醋（备查）
scripts/expand117.py  第一百一十七次扩充：红曲（古田红曲与永春老醋）、佛山海天与广式豉油（备查）
scripts/review79.py  第七十九次复查：第111—117次扩充条目核对，红曲条补出处（备查）
scripts/expand118.py  第一百一十八次扩充：良渚古城的粮仓、蛋壳黑陶高柄杯与史前酒器、东晋茶果待客（备查）
scripts/expand119.py  第一百一十九次扩充：南泥湾大生产运动、从北大荒到北大仓（备查）
scripts/expand120.py  第一百二十次扩充：崔浩《食经》、茶马互市（备查）
scripts/expand121.py  第一百二十一次扩充：鉴真东渡的海粮、小豆、澧阳平原古稻田、陶寺美食政治（备查）
scripts/expand122.py  第一百二十二次扩充：竹林七贤与饮酒之风、上巳曲水流觞、粮食食用增量法与代食品运动（备查）
scripts/expand123.py  第一百二十三次扩充：东来顺与京城涮羊肉、战时粮政与米价（备查）
scripts/expand124.py  第一百二十四次扩充：开国第一宴与四菜一汤、供销合作社（备查）
scripts/expand125.py  第一百二十五次扩充：唐代榷盐（第五琦与刘晏）、唐代茶税的开征（备查）
scripts/review80.py  第八十次复查：唐代榷盐条目时间表述（备查）
scripts/expand126.py  第一百二十六次扩充：《岭表录异》里的岭南食物、唐代茶叶入吐蕃（备查）
scripts/expand127.py  第一百二十七次扩充：榆林农牧交错带的牛羊与石峁、刘白堕的鹤觞（备查）
scripts/review81.py  第八十一次复查：清除被排除网站来源、URL统一编码、茶经与茶税时间分歧（备查）
scripts/expand128.py  第一百二十八次扩充：伊尹与本味、酒诰与殷人重酒周人重食、崔寔四民月令（备查）
scripts/expand129.py  第一百二十九次扩充：海昏侯墓的饮食遗存、郑国渠与关中为沃野（备查）
scripts/expand130.py  第一百三十次扩充：营养学的引入、自留地与农村集市贸易、农业学大寨（备查）
scripts/review82.py  第八十二次复查：炸牛奶与普洱茶补充来源、炸牛奶诞生年代分歧（备查）
scripts/expand131.py  第一百三十一次扩充：苏湖熟到湖广熟、元代海运漕粮、明代开中法（备查）
scripts/expand132.py  第一百三十二次扩充：宋代荒政与救荒活民书、朱熹社仓（备查）
scripts/expand133.py  第一百三十三次扩充：全面取消农业税、18亿亩耕地红线与粮食安全保障法（备查）
scripts/expand134.py  第一百三十四次扩充：清代粮价陈报与粮价资料库、红楼梦里的饮食与茄鲞（备查）
scripts/expand135.py  第一百三十五次扩充：杨梅、龙眼、芹菜（备查）
scripts/expand136.py  第一百三十六次扩充：香蕉、冬瓜、洋葱（备查）
scripts/expand137.py  第一百三十七次扩充：枇杷、草莓（备查）
scripts/review83.py  第八十三次复查：养小录补充来源与成书渊源（备查）
scripts/review84.py  第八十四次复查：油条、稻香村、茱萸补充来源（备查）
scripts/expand138.py  第一百三十八次扩充：回锅肉、南翔小笼、腊汁肉夹馍（备查）
scripts/expand139.py  第一百三十九次扩充：鱼香肉丝、卤煮火烧与炒肝（备查）
scripts/expand140.py  第一百四十次扩充：腌笃鲜、酸菜鱼与重庆江湖菜（备查）
scripts/expand141.py  第一百四十一次扩充：白切鸡与清平鸡、东北菜的形成（备查）
scripts/expand142.py  第一百四十二次扩充：菰与茭白、柚、绿豆（备查）
scripts/expand143.py  第一百四十三次扩充：山楂、无花果（备查）
scripts/expand144.py  第一百四十四次扩充：四季豆（菜豆）（备查）
scripts/expand145.py  第一百四十五次扩充：芥菜与涪陵榨菜（备查）
scripts/review85.py  第八十五次复查：正德禁猪补充史料性质说明（备查）
scripts/expand146.py  第一百四十六次扩充：九转大肠（备查）
scripts/expand147.py  第一百四十七次扩充：食品卫生与安全立法、冷链物流（备查）
scripts/expand148.py  第一百四十八次扩充：地膜覆盖、转基因作物产业化（备查）
scripts/review86.py  第八十六次复查：转基因条目改名（备查）
scripts/expand149.py  第一百四十九次扩充：《舌尖上的中国》、淄博烧烤（备查）
scripts/expand150.py  第一百五十次扩充：杭州36道名菜与叫化童鸡、直播带货（备查）
scripts/review87.py  第八十七次复查：畜牧“羊”专题补卜式牧羊（备查）
scripts/review88.py  第八十八次复查：畜牧“牛”专题补明律禁宰耕牛（备查）
scripts/review89.py  第八十九次复查：畜牧“马”专题补上驷院与口外牧厂（备查）
scripts/review90.py  第九十次复查：畜牧“蜜蜂”专题补宋元养蜂记载（备查）
scripts/review91.py  第九十一次复查：蜜蜂节点人名改按来源拼写（备查）
scripts/expand151.py  第一百五十一次扩充：年夜饭与守岁、挂面、豆花与豆腐脑（备查）
scripts/expand152.py  第一百五十二次扩充：沙河粉、十八街麻花（备查）
scripts/expand153.py  第一百五十三次扩充：黄桥烧饼（备查）
scripts/review92.py  第九十二次复查：畜牧“蚕”补秦观《蚕书》、“鸽”补《鸽经》（备查）
scripts/review93.py  第九十三次复查：畜牧“兔”“驴”补古代节点（备查）
scripts/expand154.py  第一百五十四次扩充：酸梅汤、北京二锅头、萨其马（备查）
scripts/expand155.py  第一百五十五次扩充：豌豆黄艾窝窝驴打滚、青稞酒（备查）
scripts/expand156.py  第一百五十六次扩充：醪糟、酪与酸奶（备查）
scripts/expand157.py  第一百五十七次扩充：武汉鸭脖与休闲卤味（备查）
scripts/expand158.py  第一百五十八次扩充：冰室茶餐厅与菠萝包、桃酥（备查）
scripts/expand159.py  第一百五十九次扩充：开封灌汤包、川北凉粉（备查）
scripts/expand160.py  第一百六十次扩充：糍粑、槽子糕（备查）
scripts/review94.py  第九十四次复查：合并重复的萨其马条目（备查）
scripts/review95.py  第九十五次复查：合并重复的醪糟条目（备查）
scripts/expand161.py  第一百六十一次扩充：郫县豆瓣、咸鸭蛋与高邮鸭蛋（备查）
scripts/review96.py  第九十六次复查：回锅肉补参见郫县豆瓣（备查）
scripts/expand162.py  第一百六十二次扩充：八角（大料）（备查）
scripts/expand163.py  第一百六十三次扩充：烤乳猪（炙豚）（备查）
scripts/expand164.py  第一百六十四次扩充：肉桂与桂皮、芝麻酱与小磨香油、鸡精与复合鲜味料（备查）
scripts/expand165.py  第一百六十五次扩充：夫妻肺片、龟苓膏（备查）
scripts/expand166.py  第一百六十六次扩充：火边子牛肉与灯影牛肉、水煮牛肉与水煮鱼、钟水饺与龙抄手（备查）
scripts/expand167.py  第一百六十七次扩充：驴肉火烧（保定与河间）（备查）
scripts/expand168.py  第一百六十八次扩充：单县羊肉汤、简阳羊肉汤（备查）
scripts/review97.py  第九十七次复查：畜牧“羊”补南江黄羊（备查）
scripts/expand169.py  第一百六十九次扩充：福州鱼丸与肉燕（太平燕）（备查）
scripts/expand170.py  第一百七十次扩充：烤全羊、新疆拌面（拉条子）、甑糕（备查）
scripts/expand171.py  第一百七十一次扩充：新疆烤包子（萨木萨）、biángbiáng面（油泼扯面）（备查）
scripts/expand172.py  第一百七十二次扩充：糖炒栗子与“李和儿”、南京盐水鸭与板鸭、扬州炒饭（备查）
scripts/expand173.py  第一百七十三次扩充：阳春面、排骨年糕、鸭血粉丝汤（备查）
scripts/review98.py  第九十八次复查：参见名称全库校验（备查）
scripts/expand174.py  第一百七十四次扩充：云南野生菌、白族三道茶、朝鲜族打糕（备查）
scripts/review99.py  第九十九次复查：畜牧牦牛、鹿补节点（备查）
scripts/expand175.py  第一百七十五次扩充：香港围村盆菜、滷肉饭与肉燥饭、凤梨酥（备查）
scripts/review100.py  第一百次复查：潮汕卤鹅补来源（备查）
scripts/review101.py  第一百零一次复查：灯影牛肉补两地说法（备查）
scripts/expand176.py  第一百七十六次扩充：哈尼族长街宴与红河梯田、土家族社饭合渣与油茶汤（备查）
scripts/review102.py  第一百零二次复查：畜牧驯鹿补节点（备查）
scripts/expand177.py  第一百七十七次扩充：蚵仔煎与安平煎䭔、咖喱鱼蛋与车仔面、澳门猪扒包（备查）
scripts/check_links.py  检查全部出处链接，生成 docs/link-report.md
scripts/sites.py       考古遗址图层数据（备查）
scripts/festivals.py  节令食俗分组（按岁时顺序，供条目库筛选）
scripts/stats2.py      当代数据：牛奶、禽蛋产量序列（备查）
scripts/build.py    从 JSON 生成 docs/ 下的文档和本页目录
docs/               生成的 Markdown（不要手改）
index.html          网页版
```

## 如何补充条目

1. 在 `data/foods.json` 里加一条，字段如下：

   ```json
   {"name":"名称","cat":"类别","era":"时期","year":1200,"when":"显示用的年代","origin":"本土或外来","from":"外来时填来源地","route":"外来时填传入路线（见 meta.json 的 routes）","place":"地点说明","lng":120.2,"lat":30.25,"text":"说明","note":"可选备注","src":[{"title":"可选，出处标题","url":"链接（古籍可只写书名篇目，不填 url）"}]}
   ```

   `cat` 和 `era` 必须与 `data/meta.json` 里的名称一致；`year` 只用于排序，公元前写负数。
2. 运行 `python3 scripts/audit_data.py` 自检（重复名称、类别/时期、年份与时期是否对得上、坐标是否在地图内、出处格式等），结果为 0 再继续。
3. 运行 `python3 scripts/build.py`，重新生成文档。
4. 提交。

## 分享筛选结果

条目库的筛选（搜索词、时期、类别、节令、城市、来源与传入路线）会同步到网址，例如：

- 北宋汴京的饮食习惯：`index.html#library?cat=器具与习惯&city=开封（汴京）`
- 经南海海路传入的食物：`index.html#library?from=r:南海`

把地址栏里的网址发给别人，打开后会直接定位到条目库并套用同样的筛选。

地图上的单个条目也有自己的链接：点开任一条目，详情框下方有“本条链接”，地址栏也会同步变化，例如：

- 食物条目：`index.html#atlas?item=烧尾宴`
- 畜牧节点：`index.html#atlas?hus=兔|家兔从欧洲传入`
- 菜系、遗址：`index.html#atlas?cuisine=…`、`index.html#atlas?site=贾湖`

链接按名称定位，条目改名后旧链接会失效。

## 检查出处链接

在能上网的电脑上，进入仓库根目录运行：

```
python3 scripts/check_links.py
```

只需要 Python 3，不用装别的库。脚本会并发检查 `data/` 里的全部出处链接（约 900 条，一般一两分钟），把结果写到 `docs/link-report.md`，分成“很可能已失效”（404、域名打不开等）和“可能被拦截或超时”两类。有些网站会拒绝脚本访问，第二类请用浏览器再点开确认。如果电脑走了代理或防火墙，结果会不准。

## 开启网页版（GitHub Pages）

仓库 Settings → Pages → Source 选 `Deploy from a branch`，分支选 `main`、目录选 `/ (root)`。几分钟后即可通过 `https://bluesky-rgb.github.io/chinese-food-history/` 访问。地图底图从 jsDelivr 加载 ECharts 及其中国地图数据，没有网络时会自动换成经纬度示意图。

## 说明

年代采用考古和史学界的通行说法，史前部分都是约数。标注了来源的条目已对照资料核对过（见 [文献与来源](docs/sources.md)），其余条目依据通行史料整理，引用前请自行核实。
