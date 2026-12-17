# 范文：40 行 CSS，给 4 年前的老项目加上暗色模式

> 本文是第一人称结构示范，约 2800 字，默认人设「小葡萄」。HTML 注释标注了每段的字数与所用技巧，复制到公众号前删掉注释即可。技术细节已核对：方案基于原生 CSS 自定义属性与 `matchMedia`，不依赖任何 UI 库。注意口吻分工——叙述用"我"，步骤与验证仍用"你"/祈使句。

---

<!-- ① 开头钩子 · 约 230 字 · 人设登场句 + 范式二（痛点复现）+ 三句半 -->

大家好，我是小葡萄，一个专写后台项目的独立开发者。

上个月我在改一个 2021 年的后台项目，运营提了一句：夜里值班盯白底，眼睛发酸。

后来我给它加上了暗色模式。全部改动是 40 行 CSS 加 20 行脚本，没有动任何一个组件，也没有新增依赖。

不需要换 UI 库，不需要给每个组件补一套暗色样式，设计稿也不用重画。

下面按改动顺序来。五步，每一步你都能单独提交、单独回滚。

---

<!-- ② 成果与前提 · 约 330 字 · 先成品后条件 + 文件树 + 前置表 + 跳读指引 -->

## 先看要做出什么

我做出来的成品是三种状态：跟随系统、手动强制亮色、手动强制暗色。亮暗切换在 0.18 秒内完成，刷新后保持上次选择，首屏不会闪一下白。

新增三个文件：

```text
src/theme/
├── tokens.css     ← 5 个颜色变量，替换掉散落的硬编码色值
├── dark.css       ← 一份暗色覆盖
└── theme.js       ← 初始化与切换，约 20 行
```

再加一处改动：`index.html` 的 `<head>` 里插入一段同步脚本。

前置条件：

| 项 | 要求 | 说明 |
|---|---|---|
| 构建工具 | Vite 或 Webpack 均可 | 只需能引入 CSS |
| 项目形态 | Vue / React / 原生均可 | 方案不碰框架 |
| 样式写法 | 能改成 CSS 变量 | 若颜色全写在 `style` 内联里，第 1 步工作量会翻倍 |
| 耗时 | 约 30 分钟 | 不含逐个页面校对 |

只想看防闪白怎么做的，直接跳到第 5 步；想连跟随系统一起做，从第 3 步开始。

---

<!-- ③ 步骤拆解 · 约 1400 字 · 5 步 × 四件套 -->

## 第 1 步 · 把写死的颜色收成 5 个变量

先数一下要改多少处。在项目根目录执行：

```bash
grep -rn "#[0-9a-fA-F]\{3,6\}" src --include="*.vue" --include="*.css" | wc -l
```

我这项目出来 217 处。不用全改，只改 5 个语义色：背景、正文、次要文字、边框、主色。其余的相近色值在替换时归并进去。

新建 `src/theme/tokens.css`：

```css
:root {
  --c-bg: #ffffff;
  --c-fg: #1a1a1a;
  --c-muted: #6b6b6b;
  --c-line: #e5e5e5;
  --c-brand: #2f6f4e;
}
```

关键在命名：**按用途命名，不按颜色命名**。写 `--c-bg` 而不是 `--c-white`，因为暗色模式下它就是黑的。名字里带颜色，第二步一定会改得很难受。

然后在入口文件引入，并把组件里的 `background: #fff` 换成 `background: var(--c-bg)`。

**验证**：随便打开一个页面，颜色应该和改之前完全一样。有任何一处变浅或变深，说明你把两个不同的色值归并成了一个，回去对比一下。

## 第 2 步 · 用属性选择器覆盖暗色值

新建 `src/theme/dark.css`，只写一份暗色：

```css
html[data-theme="dark"] {
  --c-bg: #141414;
  --c-fg: #ededed;
  --c-muted: #949494;
  --c-line: #2a2a2a;
  --c-brand: #6fbf95;
}
```

为什么用 `data-theme` 属性而不是 `.dark` 类：属性可以带值，将来要加第三套主题（比如护眼黄）时直接 `data-theme="sepia"`，不用再加类名。而且属性选择器的优先级比单个类高一点点，覆盖第三方组件时更省事。

注意主色：亮色的深绿 `#2f6f4e` 放到暗底上对比度不够，要提亮到 `#6fbf95`。**主色几乎永远不能直接复用**，这是暗色模式里最容易漏的一处。

**验证**：手动在控制台执行下面这行，页面应该立刻变暗。

```js
document.documentElement.setAttribute("data-theme", "dark")
```

没变说明 `dark.css` 没被引入，或者组件的颜色还没换成变量。

## 第 3 步 · 让系统偏好成为默认值

用户第一次进来时，应该跟着系统走。用 `matchMedia` 读，不要让 CSS 去处理——CSS 那套 `@media (prefers-color-scheme)` 没法同时兼顾"用户手动选过亮色"的情况，最后会写出两份重复的暗色值。

新建 `src/theme/theme.js`：

```js
const KEY = "theme";
const root = document.documentElement;
const mq = matchMedia("(prefers-color-scheme: dark)");

function read() {
  try { return localStorage.getItem(KEY); } catch { return null; }
}

function apply(theme) {
  root.setAttribute("data-theme", theme);
}

export function initTheme() {
  apply(read() || (mq.matches ? "dark" : "light"));
  mq.addEventListener("change", (e) => {
    if (!read()) apply(e.matches ? "dark" : "light");
  });
}
```

`read()` 外面套 `try/catch` 不是多余：Safari 隐私模式下访问 `localStorage` 会直接抛异常，整个应用白屏。这个坑我在别的项目上踩过。

`mq.addEventListener` 那一行处理的是"用户没手动选过，但中途把系统切到暗色"。如果用户选过，就不该被系统覆盖，所以判断 `!read()`。

在入口调用一次 `initTheme()`。

**验证**：清掉站点数据后刷新，页面应该跟着系统外观走；在系统设置里切换外观，页面实时变化。

## 第 4 步 · 加一个开关

在 `theme.js` 末尾追加：

```js
export function toggleTheme() {
  const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
  root.classList.add("theme-anim");
  apply(next);
  try { localStorage.setItem(KEY, next); } catch {}
  setTimeout(() => root.classList.remove("theme-anim"), 200);
  return next;
}
```

`theme-anim` 这个类只在这一刻加上，200 毫秒后摘掉。原因见第 4 段坑 2——过渡如果常驻，首屏加载时所有元素会一起"渐变入场"，比不闪还难看。

配套的 CSS 放进 `dark.css`：

```css
html.theme-anim,
html.theme-anim *,
html.theme-anim *::before,
html.theme-anim *::after {
  transition: background-color .18s ease, color .18s ease, border-color .18s ease;
}
```

**验证**：点一下开关，颜色应该在 0.18 秒内平滑过渡，不是硬切。松手后再点一次，能切回亮色。

## 第 5 步 · 在 head 里插一段，消掉首屏闪白

到这一步功能已经完整了，但有个体验问题：刷新时页面会先白一下再变暗。原因是 `initTheme()` 在 JS bundle 执行时才跑，那时浏览器已经按亮色画完第一帧了。

解决方法是把"读存储、设属性"提到解析阶段，在 `<head>` 里同步执行：

```html
<script>
  try {
    var s = localStorage.getItem("theme");
    var d = s || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
    document.documentElement.setAttribute("data-theme", d);
  } catch (e) {}
</script>
```

三个要点：放在 `<head>` 内、不加 `defer` 或 `async`、不要包在 `DOMContentLoaded` 里。这三条任一条破了，闪白就会回来。

代价是这段逻辑和 `theme.js` 里的 `initTheme()` 重复了一次。接受它——防闪必须在 bundle 之前执行，没法复用模块。改逻辑时记得两处同步改，可以在 `theme.js` 顶部写一行注释提醒自己。

**验证**：把系统设为暗色，强制刷新（Ctrl+Shift+R）十次，一次白帧都不该出现。如果偶尔还闪，检查是否有其他脚本在 `<head>` 里同步插入样式。

---

<!-- ④ 踩坑与排查 · 约 560 字 · 4 条，按频率排序，报错原文 -->

## 我踩过的四个坑

这四个坑都是我自己踩出来的，按遇到的人多少排。如果你的症状对不上，往下找。

### 坑 1 · 刷新时仍闪一下白

最常见的成因不是脚本没写，而是写了但位置不对：放在 `</body>` 前、加了 `defer`、或者在 Vue 的 `mounted` 里调用。

判断方法：打开 DevTools 的 Network 面板，勾上 "Disable cache"，刷新时看首帧截图。如果首帧就是暗色，问题在别处（通常是有个 CSS 文件异步加载完成后才注入变量）。

另一种可能：变量定义在异步加载的 CSS 里。`tokens.css` 必须同步引入，不要用 `import()` 动态加载。

### 坑 2 · 首屏所有元素一起渐变入场

症状是页面加载时，文字和背景从白慢慢变成目标色，像动画一样。

**为什么**：过渡写在了 `*` 上而不是 `.theme-anim` 上。首屏渲染时属性从无到有，浏览器把它当成一次变化，于是播放了一遍过渡。

**怎么办**：确认选择器是 `html.theme-anim *` 而不是 `*`。如果已经改了还这样，检查有没有别的全局样式写了 `transition: all`——`all` 会把 `color` 也算进去。

### 坑 3 · 部分用户打开就白屏

报错长这样：

```text
SecurityError: Failed to read the 'localStorage' property from 'Window':
Access is denied for this document.
```

**为什么**：Safari 无痕模式、部分企业策略浏览器、以及 `<iframe>` 沙箱环境下，访问 `localStorage` 会直接抛异常。不是返回 `null`，是抛错。

**怎么办**：所有 `localStorage` 读写都包 `try/catch`，失败时退化成"不记忆选择"。上面 `read()` 和 `toggleTheme()` 里已经这么写了，照抄即可。

### 坑 4 · 图表和 canvas 不跟着变

ECharts、Chart.js、以及自己画的 canvas，颜色是初始化时算好画进像素的，CSS 变量对它无效。

**为什么**：canvas 一旦绘制，内容就是位图，不会响应变量变化。

**怎么办**：切换主题后重新 `setOption`，颜色从 `getComputedStyle` 里读：

```js
function chartColors() {
  const s = getComputedStyle(document.documentElement);
  return {
    text: s.getPropertyValue("--c-fg").trim(),
    line: s.getPropertyValue("--c-line").trim(),
  };
}
```

切换时调一次即可。这一点没有更优雅的解法，接受"重绘一次"。

---

<!-- ⑤ 进阶与收尾 · 约 280 字 · 三个方向 + 一个边界 + 资源 -->

## 还能往哪改

三个方向，按投入从小到大：

1. **加第三套主题**。给 `dark.css` 加一段 `html[data-theme="sepia"]`，改 5 个值就行，脚本不用动。
2. **多标签页同步**。监听 `storage` 事件，一个标签切了主题，其他标签跟着变，不再出现"这个页暗那个页亮"。
3. **接到设计系统**。把 5 个变量扩成完整 token（间距、圆角、阴影），这一步之后就不该再在组件里写死任何色值。

## 一个边界

这套做法适合组件数量在几十个、样式仍以手写 CSS 为主的项目。如果你的项目已经接了组件库并且深度定制，或者有几十套主题需求，别自己维护变量表——换成 CSS-in-JS 的主题 Provider 或者 `tailwind` 的 `dark:` 变体更省事。自己维护到第三十种状态时，一定会失控。

另外提醒：部分安卓机型的微信内置浏览器对 `prefers-color-scheme` 支持不稳定，会一直返回亮色。所以默认值要优先取存储值，别只依赖系统判断。

## 资源

完整示例：`<仓库链接>` ／ CSS 自定义属性文档：`<MDN 链接>` ／ 上一篇：`<相关文章>`

---

我建议你先挑最旧的那个项目，只做第 1、2 步，看看能不能在半小时内让首页变暗。跑通了再动第 5 步——防闪白是这套方案里唯一需要改 HTML 的地方，也是我当时卡最久的地方。

---

## 范文技巧标注

| 位置 | 用了什么 | 为什么 |
|---|---|---|
| 标题 | B1 公式（40 行 + 具体成果） | 给出规模感，读者能预估成本 |
| 开头第 1 句 | 人设登场「大家好，我是小葡萄，一个……」 | 第一人称固定起手，一句 25 字内，立刻建立讲述者 |
| 第 2 段 | 痛点复现 + 精确时间地点 + "我在改" | 场景可感，第一人称带出真实经历，非"随着业务发展" |
| 第 2 段 | 结果前置 + 极简成本（40 行 / 零依赖） | 先证明值得读 |
| 第 3 段 | 门槛拆除，连续三个"不需要" | 拆掉"怕工程浩大"的顾虑 |
| 第 4 段 | 路线句 + 可回滚承诺 | 降低动手风险 |
| 成果段 | 三种状态先描述 + 文件树 | 先成品后条件 |
| 前置表 | 版本 + 形态 + 耗时 | 数字替代"配置很简单" |
| 跳读指引 | 按目的分流 | 技术读者是跳读的 |
| 全程 | 叙述用"我"、操作用"你"/祈使句 | 步骤命令保持可执行，没被第一人称污染 |
| 第 1 步 | 先给计数命令再给方案 | 让读者知道自己的工作量 |
| 第 2 步 | 解释"为什么不用 .dark 类" | 给结论同时给理由，体现"能改"层 |
| 第 3 步 | 解释为什么不走纯 CSS 媒体查询 | 预判读者会问"为什么要 JS" |
| 第 4 步 | 注释指向坑 2 | 步骤与踩坑段互相索引，减少跳读成本 |
| 第 5 步 | 主动承认代码重复 + 代价 | 诚实换信任 |
| 每步结尾 | 验证块 | 五步五个确认点 |
| 坑段标题 | "我踩过的四个坑" | 第一人称主战场，真实经历建立信任 |
| 坑 1 | 给判断方法而非只给答案 | 教排查思路，不只教修 |
| 坑 3 | 贴真实报错原文 | 可复制搜索 |
| 收尾 | 三个方向 + 一个边界 + "我建议" | 体现"能判断"层，口吻一致 |
| 结尾 | 一句具体行动建议 | 不是"以上就是全部" |
