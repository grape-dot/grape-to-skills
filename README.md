# grape-to-skills

AI Agent Skill 集合仓库。遵循 `SKILL.md` + 资源文件的标准结构，可整体复制到 Agent 的技能目录（如 WorkBuddy 的
`~/.workbuddy/skills/`、Claude 的 `~/.claude/skills/`）直接使用。

目录分两层：

- **顶层**是完整的 skill 包，一个目录即一个可独立安装的 Agent Skill；
- **分类目录**（`ai-video/`、`ppt-model/`）按领域归拢同类 skill，其下每个子目录同样是一个完整 skill 包。

## 包含的 Skills

| 目录 | 名称 | 用途 | 版本 | 许可 |
| --- | --- | --- | --- | --- |
| [`img-antiquity/`](img-antiquity/) | 东方文化编辑设计图像生成 | 组装「中国古典水墨卷轴 × 现代杂志编辑设计」风格的出图提示词，用于海报、封面、图录跨页等 | 1.1.0 | MIT |
| [`storyboard-sheet-prompt/`](storyboard-sheet-prompt/) | 手绘分镜脚本提示词 | 把一段情景转成 16:9 九宫格手绘分镜脚本页的中英双语出图提示词，内置 Scene Bible 防止九格漂移，角色强制皮克斯风格化写实 | 1.4.0 | 见目录内 LICENSE |
| [`rice-paper-ppt/`](rice-paper-ppt/) | 米纸质感 HTML 幻灯片（风格系统） | 暖米纸 + 深林绿 + 哑光金的中文编辑版式，投影级字号与十种版式配方；不限用途，汇报 / 路演 / 分享 / 课程皆可用，附 Playwright 逐页版式审计脚本 | 1.12.2 | MIT |
| [`ai-video/ad-video-pipeline/`](ai-video/ad-video-pipeline/) | AI 广告片分段生成全链路 | 把 30–60 秒广告片拆成 3–6 次 10 秒生成：产品形态 / 角色 / 首帧 / 声线四类资产定案 → 逐段可整段粘贴的提示词 → 出片接片 → 可量化验收返修 | 1.0.0 | MIT |
| [`wechat-tech-tutorial/`](wechat-tech-tutorial/) | 公众号技术教程写作 | 产出「手把手教你做 X」型微信公众号技术教程长文，第一人称叙述 + 五段式骨架 + 十条语言硬规则 + 发布前自检 | 1.0.0 | MIT |
| [`ppt-model/agriculture-ppt/`](ppt-model/agriculture-ppt/) | 农业主题 PPT（乡村振兴创赛答辩） | 沿用绿金版式与 18 页逐页锁定，把智慧农业 / 农产品 / 乡村振兴演示直接做成品；含 3×6 总览对照与 14MB 离线演示 | 1.1.0 | MIT |
| [`ppt-model/robotics-ppt/`](ppt-model/robotics-ppt/) | 蓝白金路演 PPT | 按《路演第十版》蓝白金风格产出带图、可编辑的 .pptx；每页至少一张实图 + 六种版式 + 脚本组装 | 2.1.0 | MIT |
| [`ppt-model/heritage-ppt/`](ppt-model/heritage-ppt/) | 古建文博演示 | 暖金文化展陈风、可编辑的 PPT；古建数字化 / 非遗 / 文博展览 / 科研答辩，36 种图文及图表版式任选；附 PowerPoint 母版，不装技能也能改 | 未标注 | 见目录内 |

## Skill 包规范

所有 skill 共用同一套工程契约，新增 skill 请照此对齐：

| 文件 / 目录 | 作用 | 是否必需 |
| --- | --- | --- |
| `SKILL.md` | frontmatter（`name` / `description`）+ Skill type 声明 + 工作流、硬约束、边界 | 必需 |
| `manifest.json` | `version` / `owner` / `updated_at` / `status` / `maturity_tier` / `lifecycle_stage` / `review_cadence` + 产出契约与已知限制 | 必需 |
| `agents/interface.yaml` | 跨平台接口：默认 prompt、激活方式、信任边界、降级策略 | 必需 |
| `evals/trigger_cases.json` | 机器可读路由用例（正例 + 近邻负例） | 可分发即必需 |
| `references/` | 按需查阅的领域规格（不塞进 `SKILL.md`） | 视内容 |
| `scripts/` | 确定性逻辑（校验、组装、审计），须可独立运行并有退出码 | 视内容 |
| `examples/` | 效果样张或完整输入范例 | 建议 |
| `LICENSE` / `README.md` | 许可与对外说明 | 必需 |

约定：`name` 必须等于所在目录名（分类目录内的包用短名，如 `ai-video/ad-video-pipeline` 的 `name` 为 `ad-video-pipeline`）；
`version` 以 `manifest.json` 为唯一真源，`SKILL.md` 正文开头第二行写「当前版本 x.y.z」，frontmatter 不再放 `version` 键；
`maturity_tier` 与 `lifecycle_stage` 取值只能是 `scaffold` / `production` / `library` / `governed`；
`review_cadence` 只能是 `monthly` / `quarterly` / `semiannual` / `annual` / `per-release`。


## img-antiquity

一句话：给出主题和用途，产出一段可直接粘贴进 Midjourney / SD / DALL·E / 即梦 /
通义万相的东方编辑设计风格提示词。

- 核心逻辑在 `SKILL.md`（风格定位、何时不用、工作流程、硬规则、纠错）
- 提示词模板在 `prompts/`（中/英两套，含变量表与负面提示词）
- 效果参考在 `examples/`（刺绣封面、青花瓷图录跨页两张样图，JPEG）
- 工程外壳：`manifest.json`（版本/契约/限制）、`agents/interface.yaml`、
  `evals/trigger_cases.json`（12 条路由用例）

## storyboard-sheet-prompt

一句话：一段故事情景 → 一张 16:9 手绘分镜脚本页提示词（3×3 红框九格分镜 +
右侧角色设计面板 + 底部三个手写笔记框），默认交付英文 + 中文两段可直接粘贴的提示词。

- 核心逻辑在 `SKILL.md`（交付规则、四条硬前提、皮克斯六轴风格规格）
- `references/` 下的规格文档按需查阅：板式 schema、Scene Bible、皮克斯风格、
  提示词模板、交付清单、选角配音等
- `scripts/assemble.py`：九格 JSON → 完整提示词的组装脚本（仅用户明确要文件时使用），
  校验方式：`python scripts/assemble.py examples/nut-crisis.json --stdout`
- `examples/`：完整九格示例（nut-crisis）、样张渲染图（`renders/`）
- `evals/`、`tests/`：质量评估用例与测试（`trigger_cases.json` 12 条路由 + 16 项单元测试）
- `agents/interface.yaml`、`manifest.json`：跨平台接口与治理元数据
- 另有 `README.zh-CN.md`、`CHANGELOG.md`、`CONTRIBUTING.md`、`.github/workflows/ci.yml` 等仓库元文档与 CI

## rice-paper-ppt

一句话：一套「暖米纸 + 深林绿 + 哑光金」的中文编辑版式系统，产出 1280×720、
双击即讲、可离线分发的 HTML 幻灯片，并把「字够大、页够满、不裁切」变成可自动验证的指标。

**它是一套风格，不是一个用途**——汇报、路演、方案宣讲、复盘、培训、分享会、
文化展陈、课程都适用；换气质只需改 `:root` 里的三个主色值。

- 核心逻辑在 `SKILL.md`（五步工作流、三条硬约束、按页面作用选版式的对照表）
- `assets/`：`theme.css`（版式系统，字号间距全在 `:root` 变量里）+ `deck.js`
  （缩放 / 翻页 / 全屏 / 打印）+ `starter.html`（六页可运行骨架）
- `references/`：`typography-spec.md` 排版字号规范原文（验收标准）、
  `components.md` 类名词典、`page-patterns.md` 十种版式配方与空旷/拥挤症状表
- `scripts/audit.js`：Playwright 逐页真实渲染，检出内容区溢出、元素越界、
  `overflow` 静默裁切、容器内溢、过小字号；有问题返回退出码 1，可当 CI 闸门
- `scripts/contact-sheet.py`：把逐页截图拼成缩略图总览，先扫总览再放大单页
- 校验方式：`cd rice-paper-ppt && node scripts/audit.js http://localhost:8000/index.html ./shots`
- 运行依赖仅验收环节需要：Node ≥ 18 + `playwright-core`（或本机 Chrome），
  拼图另需 Python 3 + Pillow；幻灯片本身零依赖
- 工程外壳：`manifest.json`、`agents/interface.yaml`、
  `evals/trigger_cases.json`（12 条路由用例，含 6 条近邻负例）

## ppt-model/agriculture-ppt

一句话：把「智慧农业 / 农产品 / 乡村振兴」的创赛答辩演示，**按锁定的绿金版式直接做成品**，
而不是给一份排版建议。

核心约束是**优先保持大块形状和位置**——原图只用来测量与对照，
不得把参考图的标题、背景、图标、人物、表格或页面局部截图拼回成品；
形状对了文字可以换，形状错了成品就是另一份东西。

- 核心逻辑在 `SKILL.md`（固定画布与字体表、立体效果与对象关系、
  01–18 逐页版式锁定、检验清单、曲线与单行标题校验）
- `references/版式.js`：版式的独立实现与坐标参考
- `references/目标总览.png`：目标稿 3×6 总览（1200×1350），逐页测量与对照用
- `references/重绘总览.png`：按本包版式重绘后的 3×6 总览，交付效果参考
- `references/离线演示.html`：14MB 单文件离线演示，内嵌 13 张 base64 图，
  含「重绘 / 参考图对照 / 原图」三种模式与逐页导出，双击即可核对
- 固定 600×337.5 逻辑画布；转 1920×1080 像素 × 3.2、转 960×540 磅 × 1.6；
  主题绿 `#165E1B`、橙金 `#BB6215`
- 无构建脚本：版式由 SKILL.md 的逐页坐标描述约束，需按描述手工落版；
  字体依赖本机已装字体，换字体后必须重新按字宽实测
- 工程外壳：`manifest.json`、`agents/interface.yaml`、
  `evals/trigger_cases.json`（12 条路由用例，含 6 条近邻负例）

## ppt-model/robotics-ppt

一句话：按《路演第十版》的蓝白金风格，产出**带图、可编辑**的 `.pptx`——
每页默认至少一张相关实图，配图与结论对得上，不编数字、不编背书。

- 核心逻辑在 `SKILL.md`（接收材料规则、六种版式的内容组织、配图与交付四步）
- `references/layout.md`：《路演第十版》27 页的选页对照表（按原页号 → 版式类型）
  与 JSON 结构说明
- `references/spatial.md`：空间构图与分层验收指南
- `scripts/build.py`：JSON → `.pptx` 组装脚本；
  脚本路径相对技能目录，图片路径相对 JSON 所在目录
- 六种版式：`cover` / `end`（一图）、`split` / `focus`（一图三项）、
  `three` / `steps`（三图三项）；特殊页面自行改写脚本
- 运行依赖：Python 3 + `python-pptx` + `Pillow`
- 工程外壳：`manifest.json`、`agents/interface.yaml`、
  `evals/trigger_cases.json`（12 条路由用例，含 6 条近邻负例）

## ppt-model/heritage-ppt

一句话：制作或改写可编辑的暖金文化展陈风 PPT，适用于古建数字化保护、非遗传承、文博展览与科研答辩，按需组合 36 种图文及图表版式。

- 技能本体在嵌套的 `heritage-ppt/heritage-ppt/`（直接含 `SKILL.md`），安装时取这一层；外层目录名与技能名重复，旧版压缩包可能整体多套一层
- 核心逻辑在 `SKILL.md`（编辑流程、H01–H20 + L01–L16 版式索引、视觉规范）
- `references/slots.md`：各版式的对象编号对照；`scripts/build.py`：JSON → `.pptx` 组装（Python 3.9+ / `lxml`）
- `Cultural/`：可独立使用的 PowerPoint 母版（`Heritage.potx` / `Layouts.potx`）与预览图，**不装技能也能直接改**；配套 `空间构图.md` 为构图规范
- 尚未按仓库工程契约补齐 `manifest.json` / `agents/interface.yaml` / `evals`，故版本与许可暂标「未标注 / 见目录内」

## ai-video/ad-video-pipeline

一句话：把"一条 30–60 秒广告片"翻译成"3–6 次 10 秒的独立生成"，交付**能直接开跑的
一整套素材 + 逐段可粘贴提示词 + 可量化验收**，而不只是"更漂亮的提示词"。

**核心主张：产品变形、口型对不上、跨段音色不一致这类废片，改提示词基本无效，改资产才有效**，
所以 70% 的工作量放在开工前的资产定案（P3）。

- 核心逻辑在 `SKILL.md`（十八条硬规则、P0–P7 七阶段门禁、资产四件套、
  七项提示词写法顺序、返修决策树、症状速查表、用户口味校准）
- `references/` 共 16 篇，分两套命名：英文名组（`workflow` / `prompt-skeleton` /
  `reference-image-rules` / `product-lock` / `audio-lipsync` / `failure-catalog` /
  `transition-grammar` / `pitfalls` / `qa-checklists`）更新更晚，
  `01–07` 组保留流程门禁与混音参数；**重叠时以英文名组为准**（裁决写进 SKILL.md 第九节）
- `scripts/`：`plan_segments.py`（汉字数 → 按语速定时长 → 10 秒切点 → 节拍表）、
  `last_frame.py`（抽末帧，自动绕黑帧）、`prep_still.py`（竖图裁水印 → 1080×1440）、
  `voice_clean.py`（复刻素材清洗 → 48k 单声道）
- `assets/`：`分镜执行表.template.md`（新项目起手骨架）、
  `单段提示词.template.md`（每段提示词填空骨架）
- 运行依赖仅脚本环节需要：`ffmpeg` / `ffprobe` + Python 标准库，无 numpy / PIL
- **成片与音频拼接不在本包内**，走 `media-merge` skill
- 工程外壳：`manifest.json`、`agents/interface.yaml`、
  `evals/trigger_cases.json`（12 条路由用例，含 6 条近邻负例）

## wechat-tech-tutorial

一句话：产出可直接发布的「手把手教你做 X」型微信公众号技术教程长文，
判断成败的**唯一标准是复现率**——读者能不能照着步骤在自己机器上做出来，中途不卡住。

- 核心逻辑在 `SKILL.md`（六步工作流、五段式骨架与字数配比、发布前 12 项自检）
- `references/` 六篇：`persona.md`（默认人设「小葡萄」与我/你人称分工）、
  `structure.md`（五段式详解与步骤粒度）、`hooks.md`（标题公式与开头范式）、
  `language-logic.md`（十条语言硬规则）、`layout.md`（排版与配图规格）、
  `example.md`（约 2800 字第一人称完整范文，逐段标注字数）
- 零依赖，不跑脚本、不联网；**不得臆造 API、参数、报错文本与性能数字**
- 工程外壳：`manifest.json`、`agents/interface.yaml`、
  `evals/trigger_cases.json`（12 条路由用例，含 6 条近邻负例）

## 下载

仓库地址：`https://github.com/grape-dot/grape-to-skills`（主分支 `main`）。

- **整仓下载**：仓库首页 **Code → Download ZIP**，或直接取
  <https://github.com/grape-dot/grape-to-skills/archive/refs/heads/main.zip>，解压后所有 skill
  都在 `grape-to-skills-main/` 下。
- **只要一个 skill**：有 Git 的话用稀疏检出，例如只取蓝白金路演：
  ```bash
  git clone --depth 1 --filter=blob:none --sparse https://github.com/grape-dot/grape-to-skills.git
  cd grape-to-skills
  git sparse-checkout set ppt-model/robotics-ppt
  ```
  把路径换成对应目录即可。没有 Git 就整包下载后删掉不要的目录。

安装时取**直接含 `SKILL.md` 的那一层目录**，连同 `references/`、`scripts/` 等子目录一起保留；
安装后的目录名须与 `SKILL.md` 的 `name` 一致。旧版压缩包可能多套一层同名目录，需先去掉多余的一层。

## 各 Agent 的用法

**Codex（可导入 Skill）**：把 skill 目录复制到下列任一位置——当前项目
`<项目根>/.agents/skills/<name>/`，或全局 `~/.agents/skills/<name>/`（Windows 为
`%USERPROFILE%\.agents\skills\<name>\`）。新对话输入 `$` 选择技能，再说明主题与素材。
没有列出时检查是否多套了一层目录并重启 Codex。也可不安装，直接在解压目录里让 Codex
读取 `SKILL.md` 试做。详见 [Codex Skills 官方说明](https://developers.openai.com/codex/skills/)。

**WorkBuddy（可导入 Skill）**：进入 **技能 → 添加技能 → 上传技能**，把单个 skill
目录压成 ZIP 上传（保留 `SKILL.md` 和配套资源，不要传整个仓库或示例素材包），也可解压后
放进 `~/.workbuddy/skills/`。在对话里点名技能并附材料。详见
[WorkBuddy 技能市场指南](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)。

**豆包（不导入 Skill，走「参考图 + 提示词」）**：把版式总览图与自己的素材一起上传，
在对话里写明配色、版式和交付要求；若入口支持生成 PPT/文档就直接提出文件要求，
否则先拿到逐页大纲，再交给 Codex 或 WorkBuddy 落成文件。

## 使用方式

已安装 Skill 的 Agent 会根据 `SKILL.md` 的 description 自动匹配触发词（如「水墨国风海报」
「分镜脚本」「米纸风 PPT」「分段生成提示词」「公众号技术教程」「农业创赛答辩 PPT」
「蓝白金路演」「古建文博演示」）。

分类目录下的包需连同分类目录一起取，例如 `ai-video/ad-video-pipeline/` 复制到
`~/.workbuddy/skills/ad-video-pipeline/`（安装后的目录名须与 `SKILL.md` 的 `name` 一致）。
`heritage-ppt` 取嵌套层 `ppt-model/heritage-ppt/heritage-ppt/`。

- `img-antiquity`、`storyboard-sheet-prompt` 为提示词工程型——**只产出提示词，
  不直接生成图片**，出图由当前环境的图像生成工具完成。
- `rice-paper-ppt` 为模板资产型——**直接产出可运行的 HTML 幻灯片文件**，
  不需要 Office、不需要构建工具，浏览器打开即可放映。
- `ad-video-pipeline` 为流程资产型——**产出可直接开跑的素材集 + 逐段提示词**，
  视频与音频本身由外部视频模型生成。
- `agriculture-ppt`、`robotics-ppt`、`heritage-ppt` 为模板资产型——**直接产出成品演示文件**
  （agriculture 为 HTML 或 PPTX，后两者为可编辑 PPTX），按锁定版式落版后逐页核对交付。
- `wechat-tech-tutorial` 为写作型——**直接产出可发布的 Markdown 长文**。

