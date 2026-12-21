# rice-paper-ppt

**米纸质感 HTML 幻灯片** — 一套「暖米纸 + 深林绿 + 哑光金」的中文演示文稿规范（Skill），
视觉层固化纸感配色、衬线大标题、投影级字号与逐页版式验收，
文案层固化标题、句式、术语与标点规范，让 Agent 直接产出可讲、可投影、可离线分发、
语言严谨的 HTML 幻灯片。

**它是一套规范，不是一个用途。** 汇报、路演、方案宣讲、复盘、培训、分享会、
文化展陈、课程——凡是需要在屏幕上讲、且希望它看起来像一本装帧考究的册子，都适用。

A warm rice-paper HTML slide style — 16:9, 1280×720, forest green and matte gold with
serif display type, projection-scaled typography, a writing-style spec, and a Playwright layout audit.

<p align="center">
  <img src="examples/preview.jpg" width="820" alt="六页骨架：封面 / 章节 / 图文 / 表格 / 流程 / 结语" />
</p>

上排：封面 · 章节分隔 · 图文案例　下排：表格对比 · 横向流程 · 结语

## 特性 / Features

- **风格统一、用途不限**：一套 token 管住全篇气质；换主题只需改 `--paper` / `--green` / `--gold` 三个值。
- **投影级字号**：正文 21px 起（`--fs-body`），表格 18/20px，代码 18px，页脚 13px。
  不用「缩小字体塞内容」换空间，放不下就改结构。
- **一支文件即成品**：`index.html` + `theme.css` + `deck.js` + `assets/`，双击就能讲，
  不依赖网络、不依赖构建、不需要 Office。
- **六页可运行骨架**：封面 / 章节 / 图文 / 表格 / 流程 / 结语，改文案即成片，不从空白页写起。
- **十五种版式配方**：按「页面作用」选版面，相邻页强制换版式，避免通篇卡片网格。
- **多图排版四十八式**：齐边错落式讲并列（1，4–5 张照片卡上下错位）、波浪贯通式讲连续（2，4 张通栏大 S 只起伏一次）、
  纵深渐进式讲层进（3，8 张沿垂直轴旋转，右缘贴边、近大远小）、不对称叶片式讲收束（4，一条遮罩裁出左厚、中小、右回升）、
  螺旋长卷式讲一段有起点的历程（5，7 块沿一条带子盘绕，可拉满整页通栏或收进内容页右列）、
  半圆扇面式讲聚拢（6，扇骨即放射接缝）、弧形切幅式讲延伸（7，上缘一条弧左低右高）、
  矩阵网格式讲秩序（8，5×3 十五格卷成圆柱面）、折页长卷式讲折页展开（9，四片共边梯形）、
  弧幕连屏式讲环幕（10，内弧 11 反向聚焦中央）、峰谷天际线式讲压轴（12，九扇底边对齐、
  高度对称起伏、正中深色主塔拔起）、四季弧线式讲时间（13，整面贝塞尔弧裁出左薄右厚、远小近大、顶弧金节点）、弧形内凹式讲柔和收放（14，上缘内凹弧、下缘铺满页底左右贴边、三向出血）、斜切折页式讲展开（15，六扇竖幅底边两段斜切向中央折脊收拢、中脊下漏斗托图注）。墙内等宽白缝、不逐图配卡；立体感来自暖白拼缝、
  沿轮廓投影、边缘顶亮底暗与尺寸错落，不用发光和玻璃。`theme.css` 提供图片墙样式，16–48 式的裁形与图文位置见各页内联 SVG；
  新增 41 九图轨道环绕式（淡青瓷塔楼 + 橙色椭圆轨道接九张带缩略图的图文卡）、42 九宫拼贴式（左文 + 金标箭头 + 月桂徽章，右 3×3 拼贴被上下双弧的弧形窗口裁切）、
  43 五图波浪串联式（蜜桃 S 带 + 淡金胶囊竖条与引线接 01–05 标签）、44 五图峰谷列式（满高竖图被一条 S 波浪裁顶、胶囊竖线图文随峰谷错落）、
  45 八图波浪注释式（八格双弧带 + 上下交错注释）、46 双翼夹文式（两翼各四图夹中间双列文字）、
  47 七图菱形拼贴式（45° 菱形 2-3-2 拼贴 + 数据卡）、48 六图曲径式（淡青瓷塔楼 + 飘带，六张圆角图 cascade 叠压 + 六枚蜜桃丝带标签）。
  四十八式的实拍、单格尺寸与横图裁切顺序见下文「图片墙四十八式」。
- **按图片个数选骨架**：四十八式按「内容关系」定母题，个数是另一维——
  一页放几张图（1–10 张与超多图）就查 `references/image-count-layouts.md` 的速查表，
  每档给首选骨架（两个变体）、文字配比、适配主题与米纸落地法；单幅全景可用 31、33 式，双图另选独立骨架，3 张可用 20、21 式，12 或 18 格可用 16、17 式。
- **可选增强层**：HTML 是载体，不是能力上限。`assets/fx.js` 只在检测到 GSAP 时才接管编排
  （图墙浮起 / 叶片逐张 / 纵深转正），没有 GSAP 就自动退回纯 CSS，不多一个依赖；
  需要真实顶点位移或网格 warp 时，用 `data-fx` + `RP.fx.register` 挂 WebGL / Canvas，
  返回清理函数即可在离页时销毁上下文。约束的是交付物——静态可回退、依赖本地化、
  打印与截图回到终态——不是技术选型。
- **页码「当前 / 总页」**：正文、章节页、封面、结语四处统一格式，`deck.js` 按 DOM 顺序自动回填，不会逐段漂号。
- **章节首页是深绿章板**：底色一重，翻章立刻能感觉到；板上放大编号 + 本章徽记（印章圆环 + 单色线稿），
  图案就是这一章要讲的东西。七个现成图标可复制，品牌工具（Remotion 等）可放官方图标改单色。
  开工前会先问一次：默认由 AI 设计，还是你出创意。
- **文案语言规范**：`references/copywriting-spec.md` 约束标题命名、句式、正文结构、术语口径与标点，
  禁用机械化对比句式、口语化引导语与空泛营销表达。
- **信息结构规范**：`references/content-structure-spec.md` 约束专业术语提炼、信息层级重构、内容压缩、
  章节封面定位与信息可视化，禁用「两条链 / 几个步骤」等模糊代称；成稿后语言审查（第 08 节）与
  结构审查（A–H）双轨执行，骨架示例文案已按两份规范改写。
- **可验证的验收**：`scripts/audit.js` 用 Playwright 逐页真实渲染，检出内容溢出、越界、
  静默裁切、容器内溢、过小字号五类问题，返回退出码可当 CI 闸门。
- **样式单点控制**：所有字号 / 间距都是 `:root` 里的 CSS 变量，整体放大缩小改一处即可。
- **完整交互**：方向键 / Home / End / 数字键翻页、`f` 全屏、`p` 打印、`#N` 深链、
  窗口自适应等比缩放、视频播放与声音开关，视频自带暂停按钮与可拖拽进度条（`.vctl` 自动挂载）。

## 图片墙四十八式 / Wall patterns

每行四式，按编号从左到右排列。点击缩略图查看 1280×720 原图，点击下方选型表中的名称查看 HTML 源码。

<table>
  <tr>
    <td width="25%" valign="top"><strong>01 齐边错落式</strong><br><a href="examples/wall-stagger.jpg"><img src="examples/wall-stagger.jpg" width="100%" alt="01 齐边错落式：四张照片卡等权并排，偶数张下移 66px 形成错落" /></a></td>
    <td width="25%" valign="top"><strong>02 波浪贯通式</strong><br><a href="examples/wall-wave.jpg"><img src="examples/wall-wave.jpg" width="100%" alt="02 波浪贯通式：四张等宽通栏，上下缘一条连续大 S，只起伏一次" /></a></td>
    <td width="25%" valign="top"><strong>03 纵深渐进式</strong><br><a href="examples/wall-depth.jpg"><img src="examples/wall-depth.jpg" width="100%" alt="03 纵深渐进式：八格沿垂直轴透视旋转，右缘出血贴边、近大远小" /></a></td>
    <td width="25%" valign="top"><strong>04 不对称叶片式</strong><br><a href="examples/wall-fan.jpg"><img src="examples/wall-fan.jpg" width="100%" alt="04 不对称叶片式：一条遮罩裁出左厚中薄右回升的连续轮廓" /></a></td>
  </tr>
  <tr>
    <td width="25%" valign="top"><strong>05 螺旋长卷式</strong><br><a href="examples/wall-coil.jpg"><img src="examples/wall-coil.jpg" width="100%" alt="05 螺旋长卷式整页通栏：文字用与其他十式同一套规格，右半一条盘绕的图墙 637×720 三边出血，逐段投影、交替受光" /></a></td>
    <td width="25%" valign="top"><strong>06 半圆扇面式</strong><br><a href="examples/wall-sec.jpg"><img src="examples/wall-sec.jpg" width="100%" alt="06 半圆扇面式：四片从同一圆心拉出的扇形，扇骨即放射接缝，标题贴条落在内弧下的空档" /></a></td>
    <td width="25%" valign="top"><strong>07 弧形切幅式</strong><br><a href="examples/wall-crest.jpg"><img src="examples/wall-crest.jpg" width="100%" alt="07 弧形切幅式：只弯上缘，左低右高单向抬起，下缘齐平贴内容区底" /></a></td>
    <td width="25%" valign="top"><strong>08 矩阵网格式</strong><br><a href="examples/wall-grid.jpg"><img src="examples/wall-grid.jpg" width="100%" alt="08 矩阵网格式：5×3 十五格卷成一段圆柱面，中列正对观众、越往外越窄越暗" /></a></td>
  </tr>
  <tr>
    <td width="25%" valign="top"><strong>09 折页长卷式</strong><br><a href="examples/wall-fold.jpg"><img src="examples/wall-fold.jpg" width="100%" alt="09 折页长卷式：四片等宽梯形折成之字形折屏，接缝处上下边严丝合缝" /></a></td>
    <td width="25%" valign="top"><strong>10 弧幕连屏式</strong><br><a href="examples/wall-arc.jpg"><img src="examples/wall-arc.jpg" width="100%" alt="10 弧幕连屏式：四张竖幅沿外弧排列，端片放大、中段收进" /></a></td>
    <td width="25%" valign="top"><strong>11 弧幕连屏式（内弧）</strong><br><a href="examples/wall-arc-inner.jpg"><img src="examples/wall-arc-inner.jpg" width="100%" alt="11 弧幕连屏式（内弧）：弧向反转，中段鼓起、两端收进" /></a></td>
    <td width="25%" valign="top"><strong>12 峰谷天际线式</strong><br><a href="examples/wall-sky.jpg"><img src="examples/wall-sky.jpg" width="100%" alt="12 峰谷天际线式：九扇底边对齐，端塔 300 向中递减成谷，正中主塔满高 380 压暗做全页锚点" /></a></td>
  </tr>
  <tr>
    <td width="25%" valign="top"><strong>13 四季弧线式</strong><br><a href="examples/wall-tarc.jpg"><img src="examples/wall-tarc.jpg" width="100%" alt="13 四季弧线式：整页通栏贴边——顶边连续上拱贝塞尔弧（左沉→弧顶偏右→右端微落），底边反向缓抬，四栏左薄右厚（远小近大），金色节点落在弧线上即时间轴刻度" /></a></td>
    <td width="25%" valign="top"><strong>14 弧形内凹式</strong><br><a href="examples/wall-conc.jpg"><img src="examples/wall-conc.jpg" width="100%" alt="14 弧形内凹式：三向出血——上缘一条从两侧向中间下沉的内凹弧，下缘平直铺满页底、左右贴住纸边，三栏等宽白缝随弧线贯通" /></a></td>
    <td width="25%" valign="top"><strong>15 斜切折页式</strong><br><a href="examples/wall-tilt.jpg"><img src="examples/wall-tilt.jpg" width="100%" alt="15 斜切折页式：六扇竖幅顶边对齐，底边两段斜切向中央折脊逐级收拢，折脊下方漏斗托图注" /></a></td>
    <td width="25%" valign="top"><strong>16 双层弧带式</strong><br><a href="examples/wall-duet.jpg"><img src="examples/wall-duet.jpg" width="100%" alt="16 双层弧带式：四栏要点下方，两排图片沿不同弧线起伏，拼成一条宽带。" /></a></td>
  </tr>
  <tr>
    <td width="25%" valign="top"><strong>17 环幕中轴式</strong><br><a href="examples/wall-arena.jpg"><img src="examples/wall-arena.jpg" width="100%" alt="17 环幕中轴式：两侧各三行三列向内收拢，中间留出主题栏，底弧承接结论。" /></a></td>
    <td width="25%" valign="top"><strong>18 透视胶片式</strong><br><a href="examples/wall-film.jpg"><img src="examples/wall-film.jpg" width="100%" alt="18 透视胶片式：五栏摘要下方，胶片沿弧线伸向右侧，画格和齿孔同步缩小。" /></a></td>
    <td width="25%" valign="top"><strong>19 扇环横带式</strong><br><a href="examples/wall-dial.jpg"><img src="examples/wall-dial.jpg" width="100%" alt="19 扇环横带式：左侧四片扇环在右下方开口，横题带接出五幅并排小图。" /></a></td>
    <td width="25%" valign="top"><strong>20 旋叶双栏式</strong><br><a href="examples/wall-rotor.jpg"><img src="examples/wall-rotor.jpg" width="100%" alt="20 旋叶双栏式：旋心偏右下，三组图文旋叶由左上向右逐级缩小，左右两栏各列三项说明。" /></a></td>
  </tr>
  <tr>
    <td width="25%" valign="top"><strong>21 折脊时序式</strong><br><a href="examples/wall-timeline.jpg"><img src="examples/wall-timeline.jpg" width="100%" alt="21 折脊时序式：三幅竖排图片沿折脊接入时间表，右侧依次排四项、三项和两项。" /></a></td>
    <td width="25%" valign="top"><strong>22 斜架展片式</strong><br><a href="examples/wall-easel.jpg"><img src="examples/wall-easel.jpg" width="100%" alt="22 斜架展片式：六幅图片并排立在斜架上，左端露出三角支脚，右端逐渐收窄。" /></a></td>
    <td width="25%" valign="top"><strong>23 回环飘带式</strong><br><a href="examples/wall-loop.jpg"><img src="examples/wall-loop.jpg" width="100%" alt="23 回环飘带式：五段波形图带在中央翻折，露出背面和被遮住的第六幅图。" /></a></td>
    <td width="25%" valign="top"><strong>24 五联弧窗式</strong><br><a href="examples/wall-windows.jpg"><img src="examples/wall-windows.jpg" width="100%" alt="24 五联弧窗式：上下两条弧线夹出五扇画窗，每扇下缘留一个短标题。" /></a></td>
  </tr>
  <tr>
    <td width="25%" valign="top"><strong>25 撕纸夹景式</strong><br><a href="examples/wall-torn.jpg"><img src="examples/wall-torn.jpg" width="100%" alt="25 撕纸夹景式：左右各叠三幅图，两道斜向撕边围出中央纸面，容纳四项说明。" /></a></td>
    <td width="25%" valign="top"><strong>26 卷轴节点式</strong><br><a href="examples/wall-scroll.jpg"><img src="examples/wall-scroll.jpg" width="100%" alt="26 卷轴节点式：四幅图沿卷轴展开，上缘起伏，下缘四个节点分别引出阶段说明。" /></a></td>
    <td width="25%" valign="top"><strong>27 穿环箭头式</strong><br><a href="examples/wall-target.jpg"><img src="examples/wall-target.jpg" width="100%" alt="27 穿环箭头式：四幅扇形图围成圆环，水平箭头穿过环心，四角分列过程说明。" /></a></td>
    <td width="25%" valign="top"><strong>28 斜窗弧桥式</strong><br><a href="examples/wall-bridge.jpg"><img src="examples/wall-bridge.jpg" width="100%" alt="28 斜窗弧桥式：五扇斜窗沿双弧上扬，中段收窄，右下方留出两组数字和四个标签。" /></a></td>
  </tr>
  <tr>
    <td width="25%" valign="top"><strong>29 侧栏透视墙式</strong><br><a href="examples/wall-gallery.jpg"><img src="examples/wall-gallery.jpg" width="100%" alt="29 侧栏透视墙式：左侧叠放说明页，右侧两行四列画格向右逐渐放大，底边带倒影。" /></a></td>
    <td width="25%" valign="top"><strong>30 滴叶环簇式</strong><br><a href="examples/wall-drops.jpg"><img src="examples/wall-drops.jpg" width="100%" alt="30 滴叶环簇式：八片大小不同的水滴形小图环绕主图，左侧三段文字逐项解读。" /></a></td>
    <td width="25%" valign="top"><strong>31 经纬弧幕式</strong><br><a href="examples/wall-globe.jpg"><img src="examples/wall-globe.jpg" width="100%" alt="31 经纬弧幕式：单幅全景沿上缘下凹，弧形经纬线向远处收拢，中央留出三项数据。" /></a></td>
    <td width="25%" valign="top"><strong>32 时轴地台式</strong><br><a href="examples/wall-plaza.jpg"><img src="examples/wall-plaza.jpg" width="100%" alt="32 时轴地台式：五个节点沿时间轴上下交错，下方四排画格向前逐排放大。" /></a></td>
  </tr>
  <tr>
    <td width="25%" valign="top"><strong>33 撕边年表式</strong><br><a href="examples/wall-ridge.jpg"><img src="examples/wall-ridge.jpg" width="100%" alt="33 撕边年表式：六个节点分列时间轴两侧，底部全景沿不规则撕纸边露出。" /></a></td>
    <td width="25%" valign="top"><strong>34 胶片展台式</strong><br><a href="examples/wall-podium.jpg"><img src="examples/wall-podium.jpg" width="100%" alt="34 胶片展台式：弯曲的胶片从双幅立画背后穿过，圆台正面承接主题。" /></a></td>
    <td width="25%" valign="top"><strong>35 斜立胶卷式</strong><br><a href="examples/wall-reel.jpg"><img src="examples/wall-reel.jpg" width="100%" alt="35 斜立胶卷式：四格胶卷斜贯整页右侧，上下出血，左侧留出正文和三个季节标签。" /></a></td>
    <td width="25%" valign="top"><strong>36 内收四联式</strong><br><a href="examples/wall-cinema.jpg"><img src="examples/wall-cinema.jpg" width="100%" alt="36 内收四联式：四格胶片上下对称内收，两端高、中间低，齿孔沿双弧排列。" /></a></td>
  </tr>
  <tr>
    <td width="25%" valign="top"><strong>37 远近八格式</strong><br><a href="examples/wall-vanish.jpg"><img src="examples/wall-vanish.jpg" width="100%" alt="37 远近八格式：八格胶片从左侧近景急剧收窄，越过转弯处后向右舒展。" /></a></td>
    <td width="25%" valign="top"><strong>38 双轨夹题式</strong><br><a href="examples/wall-rails.jpg"><img src="examples/wall-rails.jpg" width="100%" alt="38 双轨夹题式：上下两条五格胶片平行排列，中间留出通栏标题与解读。" /></a></td>
    <td width="25%" valign="top"><strong>39 斜叠双轨式</strong><br><a href="examples/wall-splice.jpg"><img src="examples/wall-splice.jpg" width="100%" alt="39 斜叠双轨式：上排五格胶片向右抬起，下排五格水平压住交叠处。" /></a></td>
    <td width="25%" valign="top"><strong>40 回卷长片式</strong><br><a href="examples/wall-curl.jpg"><img src="examples/wall-curl.jpg" width="100%" alt="40 回卷长片式：胶片从右上向左回卷，绕过折返点后向右下展开，近景遮住远景。" /></a></td>
  </tr>
  <tr>
    <td width="25%" valign="top"><strong>41 九图轨道环绕式</strong><br><a href="examples/wall-orbit.jpg"><img src="examples/wall-orbit.jpg" width="100%" alt="41 九图轨道环绕式：中央淡青瓷塔楼被橙色椭圆轨道环绕，九张带缩略图的白色卡片分列左右与底部，用虚线接入轨道节点。" /></a></td>
    <td width="25%" valign="top"><strong>42 九宫拼贴式</strong><br><a href="examples/wall-mosaic.jpg"><img src="examples/wall-mosaic.jpg" width="100%" alt="42 九宫拼贴式：左侧标题、金标箭头与两枚月桂徽章，右侧九张横图 3×3 拼贴，整组被上下双弧的弧形窗口裁切，行缝随弧起伏。" /></a></td>
    <td width="25%" valign="top"><strong>43 五图波浪串联式</strong><br><a href="examples/wall-ribbon.jpg"><img src="examples/wall-ribbon.jpg" width="100%" alt="43 五图波浪串联式：一条蜜桃色波浪带横贯画布，五张横图沿带错落贴挂，淡金胶囊竖条与引线把 01–05 标签接到带上节点。" /></a></td>
    <td width="25%" valign="top"><strong>44 五图峰谷列式</strong><br><a href="examples/wall-peaks.jpg"><img src="examples/wall-peaks.jpg" width="100%" alt="44 五图峰谷列式：五张竖图满高铺底、被一条贯通全宽的波浪上缘裁切，五组带橙色胶囊竖线的图文错落在峰谷之间。" /></a></td>
  </tr>
  <tr>
    <td width="25%" valign="top"><strong>45 八图波浪注释式</strong><br><a href="examples/wall-ripple.jpg"><img src="examples/wall-ripple.jpg" width="100%" alt="45 八图波浪注释式：八张竖图拼成上下双弧的波浪图带，上下各四组文字用虚线交替注解。" /></a></td>
    <td width="25%" valign="top"><strong>46 双翼夹文式</strong><br><a href="examples/wall-wings.jpg"><img src="examples/wall-wings.jpg" width="100%" alt="46 双翼夹文式：左右各四张横图竖排，内缘各被一条大弧带包裹，中间两列各四条说明。" /></a></td>
    <td width="25%" valign="top"><strong>47 七图菱形拼贴式</strong><br><a href="examples/wall-diamond.jpg"><img src="examples/wall-diamond.jpg" width="100%" alt="47 七图菱形拼贴式：左侧标题、两条进度与四张数据卡，右侧七张照片旋转 45° 按 2-3-2 拼成菱形墙。" /></a></td>
    <td width="25%" valign="top"><strong>48 六图曲径式</strong><br><a href="examples/wall-meander.jpg"><img src="examples/wall-meander.jpg" width="100%" alt="48 六图曲径式：左侧淡青瓷塔楼剪影与飘带，六张圆角横图自右上向左下叠压，左右各三枚蜜桃丝带标签以细线接图。" /></a></td>
  </tr>
</table>

<details>
<summary>查看前 12 式的构图、裁切与螺旋长卷尺寸说明</summary>

一组同题材图并置时，先定几何母题、再抬起整组。1–4 式共用一套做法：容器一条 `clip-path`
（或一个 `perspective`）决定外轮廓，墙内等宽、2–3px 暖白缝，投影沿轮廓落下。
5 式换几何语言：一条内联 SVG 里七块各裁各形、各填各图，白缝靠同一批 path 再描一遍。
6–11 式是立体曲面一组：扇面（6）从同一个圆心拉出扇骨，切幅（7）只弯上缘，
网格（8）整面朝观众卷进来，折页（9）与弧幕（10 / 11）用共边梯形拼出连续折面——
这一组的立体感大头是光（受光差、折缝一亮一暗、贴地影），不只是形变。
12 又回到平面：九扇竖幅底边对齐排成一行，高度对称起伏成峰谷，戏剧性全在高差与
正中那扇深色主塔上——主塔是全页唯一的深色块，也是视线落点。

1–4 式用同一组四张约 3:2 的横构图素材（`examples/img/vg1–vg4.jpg`），
所以裁切差异可以直接对比。

同一组素材在 1–4 式下的裁切差异一眼可见：3 的格子最接近原比例、几乎不裁，
1 保留 67%，2 / 4 的竖格只留 57%。

5 不是「摊开」而是「走进去」：带子绕一圈半，七块从顶部横带一路盘到右下角的两块并排。
它有两种落位，**同一批 path，只改塔宽与描边**：

- **整页通栏**：塔拉满 637×720，右移 30px 出血、底部与页底出血衔接（svg 上写
  `preserveAspectRatio="none"`，viewBox 收到内容底）；文字与其他十式同一套规格——
  15px 栏目名 + 40px 标题 + 导语 + 图注 + 页脚。缝 6（显约 10px）。
- **内容页**：塔 430×485 收在右列、顶对齐不铺满；左列导语 + 标题 + 两段正文 + 图注。缝 2.2。

</details>

### 版式选型表

图数按画格计算，同一幅画可在多格中出现。第 16–48 式的换图与排版说明见[图文组合选型表](references/page-patterns.md#图文组合-16-48)。

| 式 | 形态 | 用于 | 图数 | 单格 | 横构图保留宽度 |
|---|---|---|---|---|---|
| **[01 齐边错落式](examples/wall-stagger.html)** | 多张独立排列，靠上下错位形成节奏 | 并列、等权、可比较 | 4–5 | 283×300 照片卡 | 67% |
| **[02 波浪贯通式](examples/wall-wave.html)** | 沿连续波浪曲线拼接，形成整体画面 | 连续、推移、无断点 | 4 | 320×400，通栏大 S | 57% |
| **[03 纵深渐进式](examples/wall-depth.html)** | 按纵向层次递进排列，营造空间纵深 | 层进、体系、过程归档 | 8 | 275×210，`rotateY(-25deg)` | 几乎不裁 |
| **[04 不对称叶片式](examples/wall-fan.html)** | 以不对称弧形边缘连接，形成叶片效果 | 收束、汇总、收尾 | 4–5 | 318×420，一条遮罩 | 57% |
| **[05 螺旋长卷式](examples/wall-coil.html)** | 七块沿一条带子盘绕，有起点与终点 | 行进、绕行 | 7 块（5–7 张图） | 最大 241×146、最小 87×53 | 竖格同 4，但最深的块只有 164 |
| **[06 半圆扇面式](examples/wall-sec.html)** | 四片围绕半圆放射展开，扇骨即接缝 | 聚拢、围绕一个中心 | 4 | 扇片 320×449（径向厚 290） | ≈68%（扇片中段取景） |
| **[07 弧形切幅式](examples/wall-crest.html)** | 只弯上缘，左低右高单向抬起 | 延伸、推移、地平线 | 4 | 竖片 320×440 | ≈48% |
| **[08 矩阵网格式](examples/wall-grid.html)** | 5×3 十五格卷成一段圆柱面 | 秩序、整体、矩阵 | 15（5×3） | 202×132，居中 | 几乎不裁（格 3:2） |
| **[09 折页长卷式](examples/wall-fold.html)** | 四片等宽梯形折成之字折屏 | 层次、展开、折页 | 4 | ≈348×404（等宽） | 51% |
| **[10 弧幕连屏式](examples/wall-arc.html)** | 竖幅沿外弧连续排列，端片放大 | 环幕、连续、包围 | 4–5 | ≈320×404 | 51% |
| **[11 弧幕连屏式（内弧）](examples/wall-arc-inner.html)** | 同 10，弧向反转、中段鼓起 | 聚焦、收拢 | 4 | 同 10 | 51% |
| **[12 峰谷天际线式](examples/wall-sky.html)** | 九扇底边对齐，高度对称起伏，主塔压暗压轴 | 压轴、锚点、收束 | 9（7–9） | 端塔 300 → 谷 158–198，主塔满高 380 | 几乎不裁（竖幅 1:1.4–2.7） |
| **[13 四季弧线式](examples/wall-tarc.html)** | 整页通栏贴边，整面贝塞尔弧：顶边连续上拱左低右高、底边反向缓抬，四栏左薄右厚（远小近大） | 时间、季节、行进 | 4 | ≈314×181–368（左薄右厚） | 裁切多（左右端各按弧收） |
| **[14 弧形内凹式](examples/wall-conc.html)** | 三向出血：上缘内凹弧两侧舒展，下缘平直铺满页底、左右贴边 | 柔和收放、层次、分栏 | 3（3–5 栏） | ≈421×430（端栏）/≈421×330（中栏） | 端栏几乎不裁，中栏顶部收约两成 |
| **[15 斜切折页式](examples/wall-tilt.html)** | 六扇竖幅顶边对齐，底边两段斜切向中央折脊收拢，中脊下漏斗托图注 | 展开、收拢、聚焦 | 6 | ≈185×310（六扇等宽，中脊 30px） | 竖幅优先（横图裁切约五成） |
| **[16 双层弧带式](examples/wall-duet.html)** | 四栏要点下方，两排图片沿不同弧线起伏，拼成一条宽带。 | 指标对照 | 12 | 198×90–130 | 保留大部分 |
| **[17 环幕中轴式](examples/wall-arena.html)** | 两侧各三行三列向内收拢，中间留出主题栏，底弧承接结论。 | 核心主张 | 18 | 140×100–140 | 略裁两侧 |
| **[18 透视胶片式](examples/wall-film.html)** | 五栏摘要下方，胶片沿弧线伸向右侧，画格和齿孔同步缩小。 | 年度回顾 | 9 | 约130×80–150 | 近端裁两侧 |
| **[19 扇环横带式](examples/wall-dial.html)** | 左侧四片扇环在右下方开口，横题带接出五幅并排小图。 | 分组展示 | 9 | 外径386、横格196×114 | 扇片取中景 |
| **[20 旋叶双栏式](examples/wall-rotor.html)** | 旋心偏右下，三组图文旋叶由左上向右逐级缩小，左右两栏各列三项说明。 | 三项策略 | 3 | 近景 260×270，远景 156×130 | 主体居中 |
| **[21 折脊时序式](examples/wall-timeline.html)** | 三幅竖排图片沿折脊接入时间表，右侧依次排四项、三项和两项。 | 阶段对比 | 3 | 220×132 | 略裁上下 |
| **[22 斜架展片式](examples/wall-easel.html)** | 六幅图片并排立在斜架上，左端露出三角支脚，右端逐渐收窄。 | 作品陈列 | 6 | 约175×135–200 | 裁两侧 |
| **[23 回环飘带式](examples/wall-loop.html)** | 五段波形图带在中央翻折，露出背面和被遮住的第六幅图。 | 连续叙事 | 6 | 约235×170 | 中段遮挡 |
| **[24 五联弧窗式](examples/wall-windows.html)** | 上下两条弧线夹出五扇画窗，每扇下缘留一个短标题。 | 五个章节 | 5 | 约236×230–350 | 裁两侧 |
| **[25 撕纸夹景式](examples/wall-torn.html)** | 左右各叠三幅图，两道斜向撕边围出中央纸面，容纳四项说明。 | 职责分解 | 6 | 约330×170 | 内侧斜裁 |
| **[26 卷轴节点式](examples/wall-scroll.html)** | 四幅图沿卷轴展开，上缘起伏，下缘四个节点分别引出阶段说明。 | 项目历程 | 4 | 约285×140–300 | 上缘裁切 |
| **[27 穿环箭头式](examples/wall-target.html)** | 四幅扇形图围成圆环，水平箭头穿过环心，四角分列过程说明。 | 案例复盘 | 4 | 外径458、内径226 | 扇片取中景 |
| **[28 斜窗弧桥式](examples/wall-bridge.html)** | 五扇斜窗沿双弧上扬，中段收窄，右下方留出两组数字和四个标签。 | 关键指标 | 5 | 宽约238，中段高140 | 斜边避开主体 |
| **[29 侧栏透视墙式](examples/wall-gallery.html)** | 左侧叠放说明页，右侧两行四列画格向右逐渐放大，底边带倒影。 | 分组对照 | 8 | 宽150–210 | 略裁两侧 |
| **[30 滴叶环簇式](examples/wall-drops.html)** | 八片大小不同的水滴形小图环绕主图，左侧三段文字逐项解读。 | 主次关系 | 9 | 主图280×280 | 主体居中 |
| **[31 经纬弧幕式](examples/wall-globe.html)** | 单幅全景沿上缘下凹，弧形经纬线向远处收拢，中央留出三项数据。 | 全景概览 | 1 | 通宽1188 | 上下裁切 |
| **[32 时轴地台式](examples/wall-plaza.html)** | 五个节点沿时间轴上下交错，下方四排画格向前逐排放大。 | 历程总览 | 20 | 每排5格，高52–115 | 横幅优先 |
| **[33 撕边年表式](examples/wall-ridge.html)** | 六个节点分列时间轴两侧，底部全景沿不规则撕纸边露出。 | 阶段回顾 | 1 | 通宽1188 | 主体放在下半部 |
| **[34 胶片展台式](examples/wall-podium.html)** | 弯曲的胶片从双幅立画背后穿过，圆台正面承接主题。 | 重点作品 | 8 | 立画宽190–225 | 立画裁两侧 |
| **[35 斜立胶卷式](examples/wall-reel.html)** | 四格胶卷斜贯整页右侧，上下出血，左侧留出正文和三个季节标签。 | 系列作品 | 4 | 414×199 | 首尾局部露出 |
| **[36 内收四联式](examples/wall-cinema.html)** | 四格胶片上下对称内收，两端高、中间低，齿孔沿双弧排列。 | 横向并置 | 4 | 宽297，高185–290 | 中间裁上下 |
| **[37 远近八格式](examples/wall-vanish.html)** | 八格胶片从左侧近景急剧收窄，越过转弯处后向右舒展。 | 空间纵深 | 8 | 宽34–510 | 窄格仅放色块 |
| **[38 双轨夹题式](examples/wall-rails.html)** | 上下两条五格胶片平行排列，中间留出通栏标题与解读。 | 两组对比 | 10 | 约216×119 | 略裁上下 |
| **[39 斜叠双轨式](examples/wall-splice.html)** | 上排五格胶片向右抬起，下排五格水平压住交叠处。 | 两组变化 | 10 | 约220×130 | 左上格下缘遮挡 |
| **[40 回卷长片式](examples/wall-curl.html)** | 胶片从右上向左回卷，绕过折返点后向右下展开，近景遮住远景。 | 连续叙事 | 14 | 双排各6格、另2幅小图 | 转折处裁两侧 |
| **[41 九图轨道环绕式](examples/wall-orbit.html)** | 淡青瓷塔楼居中，橙色椭圆轨道环绕，九张带缩略图的卡片分列左右与底部接轨道节点。 | 核心辐射、生态网络 | 10 | 塔楼 160×385；卡片 272×68 | 卡片缩略图 84×56 横裁 |
| **[42 九宫拼贴式](examples/wall-mosaic.html)** | 左文 + 金标箭头 + 两枚月桂徽章，右 3×3 拼贴被上下双弧的弧形窗口裁切，行缝随弧起伏，拼缝 6px。 | 全景切片、多场景合集 | 9 | 列宽 252/215/220；行高 71–163 | ≈75%（双弧裁上下边） |
| **[43 五图波浪串联式](examples/wall-ribbon.html)** | 蜜桃 S 带横贯画布，五张横图沿带错落，淡金胶囊与引线接 01–05 标签。 | 阶段推进、主线串联 | 5 | 156–172×118 | ≈80% |
| **[44 五图峰谷列式](examples/wall-peaks.html)** | 五张竖图满高铺底、被连续波浪上缘裁切，胶囊竖线图文随峰谷错落。 | 图文列阵、建筑群像 | 5 | 225–239×512（波浪裁后露高 137–387） | 竖幅优先 |
| **[45 八图波浪注释式](examples/wall-ripple.html)** | 八张竖图拼成上下双弧的连续图带，上下各四组文字交错注解。 | 连续注解、全景展开 | 8 | 148.5×248–354 | 竖幅优先 |
| **[46 双翼夹文式](examples/wall-wings.html)** | 左右各四张横图竖排，内缘各被大弧带包裹，中间两列各四条说明。 | 两组对照、左右平衡 | 8 | 330×120（裁后约 236×120） | 横条裁左右 |
| **[47 七图菱形拼贴式](examples/wall-diamond.html)** | 七张正方形旋转 45° 按 2-3-2 斜铺，穿插浅色菱形与线框。 | 核心分解、重点任务 | 7 | 140×140（内图 128） | 方裁，主体居中 |
| **[48 六图曲径式](examples/wall-meander.html)** | 淡青瓷塔楼 + 飘带，六张圆角横图 cascade 叠压，左右各三枚丝带标签细线接图。 | 成长路径、能力演进 | 6 | 148–214×93–132 | ≈82%（圆角裁角） |

- **横构图素材优先 3**（格子接近 3:2），1 次之；2 / 4 的竖格会裁掉约四成宽，更适合承担氛围。
  要保住整幅构图，就别进图墙，改照片卡或图文分栏。
- **6–11 式立体感的大头是光不是形变**：受光差、折缝一亮一暗、贴地椭圆影、外缘纸边；
  只转不压暗，转到 30° 也还是平板。共边折面（9 / 10 / 11）反着来——不用 `rotateY`，
  逐片旋转会让相邻两片的公共边错位 3–8px。
- 近大远小只认 `perspective` + `rotateY`；`skewX` 只是斜切，没有纵深。
- 立体感只靠四件事：暖白拼缝、沿轮廓 `drop-shadow`、边缘顶亮底暗、位置错落。不用发光与玻璃。
- 四十八式的路径、参数与坑，见 `references/page-patterns.md` 第 12 节；
  6 式换张数 / 张角用 `scripts/fan-wall.py` 重算，别手改 path。

## 按图片个数选骨架 / Layouts by image count

四十八式回答「这组图是什么关系」，个数回答「这一页有几张图」。选型顺序：先按关系定母题，
再按个数校验骨架；两边对不上时改图数（增删图、拆页），不硬缩图片。

| 个数 | 首选骨架 | 四十八式对应 | 适合的内容主题 |
|---|---|---|---|
| 1 | 大图独占 + 条目块 / 底部通栏图 + 阶梯卡 | 封面、图文分栏、31 / 33 式 | 封面定调、核心观点、单一证据、里程碑 |
| 2 | 双图对分 + 两侧环绕 / 双图夹中央卡 + 步骤带 | 双案例对比页 | 对比、双支柱、主图＋细节 |
| 3 | 竖塔三叠 + 左右文字 / 花瓣扇轮 | 20 / 21 式 | 三阶段、三优势、流程节点 |
| 4 | 中央圆环四段弧图 / 四列卡 + 斜切图行 | 1 / 4 / 6 / 7 / 9 式、26 / 27 式、35 / 36 式 | 四象限、四季、四要点、团队 |
| 5 | 五张沿弧排开 + 图名 / 四分之一扇轮 | 1 / 4 / 10 式（.n5）、24 式、28 式、43 / 44 式 | 五要素合集、核心＋四细分、五阶段 |
| 6 | 环形六段图 / 蜂窝六边形 / 曲线串图 | 2×3 网格、22 / 23 / 25 式、48 式 | 六维模型、产品图集、多卖点、成长路径 |
| 7 | 七张错落一行 / 半圆扇盘 01–07 / 菱形拼贴 | 5 螺旋长卷 / 12 峰谷 / 47 式 | 七步流程、多案例合集、重点任务 |
| 8 | 两翼对称 + 中央内容卡 / 半圆扇盘八段 / 双弧带 | 3 纵深渐进式、29 / 34 / 37 式、45 / 46 式 | 完整图集、历程＋成果、八项注解 |
| 9 | 环形图簇 + 列表 + 胶片带 / 九宫拼贴 | 12 峰谷 / 3×3 网格、18 / 19 式、30 式、41 / 42 式 | 年度成果、案例墙、时间胶片、核心辐射 |
| 10 | 顶部条目 + 2×5 斜切网格 / 导语 + 齐整网格 | 两行五列网格、38 / 39 式 | 全景回顾、十大亮点 |
| 11+ | 上下双弧形图带夹中央卡 / 指标卡 + 弧形胶片带 | 8 矩阵网格式、16 / 17 式、32 式（20 格） / 40 式（14 格） | 氛围墙、风采墙、相册集锦 |

每个骨架的文字配比、变体细节、米纸落地法与避坑，见 `references/image-count-layouts.md`。

## 目录结构 / Structure

```text
rice-paper-ppt/
├── SKILL.md                       # AI Skill 主文件（工作流、硬约束、版式选择表）
├── README.md                      # 本文件
├── LICENSE                        # MIT
├── manifest.json                  # 版本 / 归属 / 成熟度 / 产出契约
├── agents/
│   └── interface.yaml             # 跨平台接口声明（默认 prompt、激活与降级策略）
├── assets/
│   ├── theme.css                  # 版式系统：设计 token + 全部组件（714 行）
│   ├── deck.js                    # 缩放 / 翻页 / 全屏 / 打印 / 页码回填 / 视频控件（172 行）
│   ├── starter.html               # 6 页可运行骨架（文案已按规范改写）
│   ├── fx.js                      # 可选增强层：GSAP 编排 + WebGL/Canvas 注册接口
│   └── example.jpg                # 占位图
├── references/
│   ├── typography-spec.md         # 视觉层：排版与字号规范原文（11 节，验收标准）
│   ├── copywriting-spec.md        # 文案层·语言：标题 / 句式 / 术语口径 / 标点（8 节，验收标准）
│   ├── content-structure-spec.md # 文案层·结构：术语提炼 / 压缩 / 章节封面 / 可视化（12 节，验收标准）
│   ├── components.md              # 类名词典 + 可复制组件片段 + 硬坐标
│   ├── page-patterns.md           # 12 种版式配方 + 空旷 / 拥挤症状表
│   └── image-count-layouts.md     # 按图片个数选骨架：1–10 张与超多图速查 + 适配主题（含 img/ 参考图 11 张）
├── scripts/
│   └── audit.js                   # 逐页版式审计（Node + Playwright）
├── tools/
│   └── contact-sheet.py           # 截图拼缩略图总览（Python + Pillow，可选依赖）
├── evals/
│   └── trigger_cases.json         # 路由用例（含触发与近邻负例）
└── examples/
    ├── preview.jpg                # 六页骨架预览
    ├── wall-stagger|wave|depth|fan.html  # 1–4 式示例页（一式一页，可运行）
    ├── wall-coil.html             # 5 式整页通栏示例页
    ├── wall-sec|crest.html        # 6–7 式示例页
    ├── wall-grid|fold|arc|arc-inner.html # 8–11 式示例页
    ├── wall-sky.html             # 12 式示例页
    ├── wall-tarc|conc.html       # 13–14 式示例页
    ├── wall-tilt.html            # 15 式示例页
    ├── wall-stagger|wave|depth|fan.jpg  # 1–4 式 1280×720 整页实拍（与同名 html 一一对应）
    ├── wall-coil.jpg              # 5 式整页通栏实拍
    ├── wall-sec|crest.jpg         # 6–7 式实拍
    ├── wall-grid|fold|arc|arc-inner.jpg # 8–11 式实拍
    ├── wall-sky.jpg              # 12 式实拍
    ├── wall-tarc|conc.jpg        # 13–14 式实拍
    ├── wall-tilt.jpg             # 15 式实拍
    ├── wall-*.{html,jpg}         # 16–48 式图文组合示例及同名实拍
    └── img/                       # 示例素材（vg1–6 梵高六张，3:2 与 4:3 横构图为主）
```

## 快速开始 / Quick Start

### 1. 装进 Agent

```bash
cp -r rice-paper-ppt ~/.workbuddy/skills/     # WorkBuddy
cp -r rice-paper-ppt ~/.claude/skills/        # Claude Code
```

Agent 依据 `SKILL.md` 的 description 自动匹配触发词（「米纸风 PPT」「把这份 PPT 改成米纸风格」
「字放大一点、别那么空」等）。

### 2. 只用模板，不装 Skill

```bash
mkdir my-deck && cd my-deck
cp <repo>/rice-paper-ppt/assets/{theme.css,deck.js,starter.html} .
mv starter.html index.html
python -m http.server 8000        # 打开 http://localhost:8000
```

改 `index.html` 里的文案与图片即可。六个 `<section class="slide">` 分别演示一种版式。

### 3. 跑验收

```bash
npm i -D playwright-core && npx playwright install chromium   # 首次
node <repo>/rice-paper-ppt/scripts/audit.js http://localhost:8000/index.html ./shots
python <repo>/rice-paper-ppt/tools/contact-sheet.py ./shots
```

输出示例：

```text
页数 6｜硬问题页 0｜含微标签页 5
  仅小字号（人工判断是否为页码/图注）: P1,P2,P3,P4,P5
截图 → ./shots
```

有问题时逐条列出，例如 `P13  sb+42  out:DIV.card [b12]`，表示第 13 页内容区底部溢出 42px。
退出码：0 通过，1 有硬问题，2 环境未就绪。

已有 Chrome 时用 `CHROME_PATH=/path/to/chrome` 免下载浏览器；
`playwright-core` 装在非常规目录时用 `PW_CORE=/path/to/playwright-core`。

## 字号体系（1280×720 画布）

| 用途 | 变量 | 字号 |
|---|---|---:|
| 封面主标题 | `--fs-cover` | 76px |
| 章节标题 | `--fs-sec` | 60px |
| 页面主标题 | `--fs-h1` | 40px |
| 一级模块标题 | `--fs-h2` | 27px |
| 页面引导语 | `--fs-lead` | 23px |
| 卡片标题 | `--fs-card` | 23px |
| 正文 | `--fs-body` | 21px |
| 表格正文 | `--fs-td` | 20px |
| 表格表头 | `--fs-th` | 18px |
| 代码 | `--fs-code` | 18px |
| 注释 | `--fs-note` | 16px |
| 辅助标签 | `--fs-kick` | 15px |
| 页脚页码 | `--fs-foot` | 13px |

间距同理：`--pad-x` 46px、`--pad-t` 30px、`--gap` 16px；
内容区 `.sb` 从 y=150 到 y=662，**可用高度恒为 512px**，所有版式计算由这个数倒推。

## 配色 / Palette

| 变量 | 值 | 用途 |
|---|---|---|
| `--paper` | `#FAF6E9` | 页面底色（暖米纸） |
| `--paper-2` | `#F4EDDA` | 次级底 / 卡片 |
| `--green` | `#2F4A38` | 主色：标题、强调块、结语底 |
| `--gold` | `#A87F3F` | 辅助强调：编号、关键条 |
| `--ink` | `#22302A` | 正文墨色 |

换一套气质只改这三个主值即可，`--paper-2/3`、`--green-2` 等派生色会跟着变。

## 设计原则

内容优先级从高到低：**内容正确性 > 投影可读性 > 信息层级 > 空间利用率 > 视觉美观 > 装饰效果**。
文案分语言与结构两份，分别以 `references/copywriting-spec.md`（措辞/句式/标点）、
`references/content-structure-spec.md`（术语/层级/压缩/可视化）为验收标准，
视觉以 `references/typography-spec.md` 为验收标准；措辞冲突以前者为准、信息结构与术语命名以后者为准。
以准确传递信息为首要目标，以专业术语建立表达体系，以页面结构体现逻辑关系。

四条禁令（会掩盖问题，不是解决问题）：

1. 局部 `transform: scale()` 缩小内容
2. `zoom` 压缩页面
3. `overflow: hidden` 藏掉溢出的正文
4. 靠减小字号或滚动条承载放不下的内容

整页适配浏览器窗口的等比缩放是允许的，由 `deck.js` 统一处理。

## 兼容性

- Chromium / Chrome / Edge 现代版本；Firefox、Safari 亦可（渐变 `mask` 有轻微差异，不影响阅读）。
- 中文字体优先思源宋体 / 思源黑体 / 苹方 / 微软雅黑，缺失时回落到系统衬线 / 无衬线。
- 打印：`p` 键进入打印视图，每页一张 16:9；视频会显示首帧占位。

## 许可 / License

MIT，见 [LICENSE](LICENSE)。
