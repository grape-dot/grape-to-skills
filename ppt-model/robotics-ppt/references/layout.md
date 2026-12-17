# 版式选择与数据约定

画布 960 × 540 磅（1280 × 720 像素）。参考图 overview.jpg 只用于选型，禁止整页放入新稿。cover.pptx 是去掉原项目文字和照片的可编辑飘带母版。每个主题重新准备照片、品牌与内容。

## 最小可运行结构

用实际文件替换示例图片路径。路径以 JSON 所在目录为准。正文同时给出标题、条目和结论。封面只出现一次且排在第一。中文单行标题建议 26 字以内，每项说明建议 36 字以内。

```json
{"brand":"社区书房","slides":[
 {"type":"cover","title":"社区共享阅读空间","subtitle":"让居民下班后也能借还书","intro":"社区图书室试点提案","items":[["借阅","自主登记"],["还书","闭馆可还"],["开放","晚间值班"]],"images":[{"file":"library.jpg","focus":[0.7,0.5]}]},
 {"type":"auto","section":"运营方案","title":"晚间开放怎样安排人手？","highlight":"安排人手","items":[["排班","按晚间到访时间安排值班。"],["自助服务","读者扫码登记。"],["闭馆还书","次日核对还书箱。"]],"images":["desk.jpg"],"summary":"试运行期间记录晚间到访人数和次日还书情况。","note":"场景图来源及授权说明"},
 {"type":"end","lead":"邀请居民参与试点","title":"一起选开放时段","subtitle":"请登记方便到访的时间","images":["closing.jpg"]}
]}
```

## 图片与版式逻辑

- 每页 images 为本地文件名数组。每一项也可写成 {"file":"a.jpg","fit":"fill","focus":[0.5,0.5],"label":"课堂实训"}。fill 等比铺满，保留整张原图供 PowerPoint 再裁剪。focus 是裁剪偏向，横向 0 靠左、1 靠右，纵向 0 靠上、1 靠下。contain 完整显示，优先用于证照、截图和多人合照。识别 EXIF 方向，保留透明通道。
- 只允许把一张完整照片、单份文件或截图作为一个图片对象。不得切出含正文的页面片段充当版式。原稿为压平图片时，单独提取照片边界，无法分离则寻找新的主题相关配图。每个图片在选择窗格中以“换图 页号-序号”命名。选中后右键更改图片，比例不同可用“裁剪”调整。
- items 中的每项为 [短标题,说明]。auto 接收 1–5 项和 1–6 图，一图左右分栏，图文等数且不超过四项时等宽分列，其余使用图集和独立说明。内容多时拆页。仅用户明确要求无图才给该页设置 allow_no_image 为 true，正文须带 items 并改用文字分栏。
- 所有正文页可附 subtitle、section、summary、highlight 和 note。highlight 是标题内要高亮的原文片段。note 写进演讲者备注。表格用等列数二维字符串数组，首行为列名。不要拿示例中的身份、经营事实或金额作为默认内容。

## 原页与组件映射

|页|type|图片及字段|
|---|---|---|
|1|cover|1 主图，0 或 3 项，可选 intro、tagline，brand 为独立字标|
|2|market|2 张场景、2 项 [指标,数值]，details、labels 各 2 个字符串，unit 写图表标题和单位，chart 为按时间排序的分类到数值对象，适用正值序列|
|3|survey|1 图配 2–4 项问题。split 图左，focus 图右|
|4|overview|2 张主图和 3 张交付图，3 项，labels 两个场景名，core 三条中心说明|
|5|three|2–5 张并列图，各一项|
|6|delivery|3 图 3 项，flow 为步骤短语数组|
|7|proof|2–5 个 [数值,指标]，1–5 张证据，labels 与图对应|
|8|steps|2–5 图文项，按时间排序|
|9|case|1 主图后跟 5 张过程图，5 项的短标题作为图注，说明留空|
|10|journey|人物主图加 5 阶段图文项，person 写人物图注|
|11|architecture|中心图加 4 模块图文项，左上、左下、右上、右下|
|12|growth|主图加 3–5 个成长阶段，person 写图注|
|13|customers|3 类客户，各一图一项|
|14|services|3 张服务图与短项，table 为含标题的 4 行采购表|
|15|business|2 图 2 项，flow 用于交易流程|
|16|value|1 图 3 项，groups 为两侧栏名，returns 为 3 对收益说明，focus、result 为中部两行，flow 为交付环节。缺 returns 时用分栏|
|17|business|3 图 3 项，flow 为结算流程，headings 为两栏名，activities、costs 各为 4 个短语|
|18|company|1 证照，table 为公司信息表，owners 为股权表|
|19|finance|4 项 [数值,指标]，单独列示凭证图与 labels|
|20|funding|1 图，amount、method 写融资金额和方式，3–4 项用途|
|21|team|7 张头像与 7 对姓名及职责，首位负责人另有 lead 简介|
|22|experts|7 张头像与对应介绍，flow 写合作方向|
|23|support|1 张主图，另加 3 张辅助图和 3 项图注，说明留空|
|24|training|1 张主图与 person，3 阶段各配图文|
|25|management|1 主图加 2 份截图和 2 项图注，flow 为管理流程|
|26|roadmap|3 张图和 3 项计划，按阶段排布|
|27|end|1 张无文字背景，左侧留白，lead、title、tail、subtitle 分层；没有背景时主动补图|

## 验收

执行 python scripts/audit.py 方案.json 成品.pptx 核对页数、标题、图片、原生图表表格和对象边界。自动检查不能判断文字有无压住人脸或照片是否贴题。用 PowerPoint 打开并逐页预览，选取封面、项目图、人物和凭证各试换一次。更换时旁边文案、背景、装饰和其他图片必须保留。


## 单图更新

可直接在 PowerPoint 右键更改图片。也可运行 python scripts/replace.py 成品.pptx 04-02 新图.jpg 新版.pptx --focus 0.65 0.5。读取选择窗格中的图片编号，替换单个对象而不影响同源图片。默认保持外框，--fit contain 则按照片比例缩小并居中，适合证据图片。
