# PPT 模板与 Agent Skills

用 **Codex** 制作可编辑的 PowerPoint，也可以在 [WorkBuddy](#workbuddy) 导入技能，或把参考图和提示词交给[豆包](#豆包)。第一次使用，建议先下载、解压，在 Codex 中直接打开模板目录试做一份。

## 选模板

| 模板 | 适合的场景 | 预览与入口 |
| --- | --- | --- |
| [蓝白金路演](./robotics-ppt/) | 科技创业、机器人、项目答辩、成果展示。可按主题调整页数 | [使用说明](./robotics-ppt/README.md) · [版式指南](./robotics-ppt/references/layout.md) |
| [绿金农业](./agriculture-ppt/) | 智慧农业、农产品、乡村振兴。可做 18 页完整版或 16 页答辩版 | [版式总览](./agriculture-ppt/references/重绘总览.png) · [离线演示](./agriculture-ppt/references/离线演示.html) |
| 数字古建 | 建筑保护、文化遗产、数字化展示 | 若下载包中有 `heritage-ppt`，用 PowerPoint 打开 `Heritage.potx` 新建演示，从 `Layouts.pptx` 复制示例页 |

前两套是可安装的 Skill。古建是 PowerPoint 模板，不需要安装技能。不同版本收录的模板可能不同，以解压后的实际文件为准。

## 下载

不用自己下载 ZIP 或跑命令。把下面对应的话复制给你在用的 Agent（WorkBuddy / Codex / 豆包等），它会从仓库取到当前工作区。

**蓝白金路演**

> 仓库地址：https://github.com/grape-dot/grape-to-skills
> 帮我下载 robotics-ppt skill，放到当前工作区，保留 SKILL.md 和 references/、scripts/ 等原有子目录。

**绿金农业**

> 仓库地址：https://github.com/grape-dot/grape-to-skills
> 帮我下载 agriculture-ppt skill，放到当前工作区，保留 SKILL.md 和 references/ 等原有子目录。

**数字古建**（PowerPoint 模板，不需要装技能）

> 仓库地址：https://github.com/grape-dot/grape-to-skills
> 帮我下载 heritage-ppt 模板，放到当前工作区，保留 Cultural/ 里的 Heritage.potx、Layouts.potx 和 heritage-ppt/ 里的 SKILL.md。

一次全取：

> 仓库地址：https://github.com/grape-dot/grape-to-skills
> 帮我下载 ppt-model 下全部 skill 和模板（robotics-ppt、agriculture-ppt、heritage-ppt），各自放在原目录，保留所有子目录。

取回后，取**直接包含 `SKILL.md` 的那一层**安装（heritage-ppt 在 `heritage-ppt/heritage-ppt/`，多嵌套一层）；机器人版只给代码和版式规则，素材请自备。装成可反复使用的技能见下面 Codex / WorkBuddy 两节。

## Codex

### 直接试用

在 Codex 桌面端打开解压后的 `ppt-model` 文件夹，把自己的照片、文档放进工作区，复制下面的请求。只给主题也可以开始。

> 请读取当前目录的 robotics-ppt/SKILL.md，按其中的版式说明和参考稿制作一份《智慧仓储机器人》创业路演 PPT，共 12 页，面向产业评委。请自行拟定大纲并补齐配图，生成的场景注明示意。没有依据的经营数据改用验证计划。交付可编辑的 PPTX 和逐页预览，照片应能单独替换。

### 安装后反复使用

把整套技能文件夹复制到下列任一位置。以蓝白金路演为例，复制完成后应能直接找到下表中的文件。

| 使用范围 | 安装后的文件路径 |
| --- | --- |
| 当前项目 | `<项目根目录>/.agents/skills/robotics-ppt/SKILL.md` |
| Windows 全部项目 | `%USERPROFILE%\.agents\skills\robotics-ppt\SKILL.md` |
| macOS / Linux 全部项目 | `~/.agents/skills/robotics-ppt/SKILL.md` |

在 Codex 新对话里输入 `$` 选择技能，再说明主题、受众、页数和素材位置。若没有显示，检查是否多嵌套一层目录，再重启 Codex。详见 [Codex Skills 官方说明](https://developers.openai.com/codex/skills/)。

**有大纲和图片时**

> $robotics-ppt 按我上传的大纲制作项目答辩 PPT，保持章节顺序。优先使用“素材”文件夹里的照片，缺图时补充相关场景图。保留证书完整边缘，数据表和标题可编辑。输出 PPTX 和 PDF。

**只给农业主题时**

> $agriculture-ppt 以“山区茶园数字化管理”为主题，制作 16 页正式答辩版。自动组织大纲和配图，保留绿金风格，交付可编辑的 PPTX。

**只改一张图时**

> $robotics-ppt 将第 4 页右侧的企业现场照片替换为“素材/车间.jpg”，保留原图框、标题和其他图片，另存新版。

蓝白金版的组装脚本需要 Python 3.10 或更高版本。遇到缺少模块的提示，可在执行脚本的 Python 环境运行 `python -m pip install "python-pptx>=1,<2" Pillow`。脚本负责组装本地素材，检索或生成图片需要 Agent 有相应工具。详见[蓝白金使用说明](./robotics-ppt/README.md)和[农业使用说明](./agriculture-ppt/README.md)。

## WorkBuddy

1. 打开 **技能 → 添加技能 → 上传技能**。把单个技能目录单独压缩为 ZIP，保留 `SKILL.md` 和配套资源。不要上传整个仓库或示例素材包。
2. 在技能列表确认导入成功。在对话中指定技能名称，附上项目材料和预期格式。操作入口见 [WorkBuddy 官方指南](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)。

> 请使用已导入的 robotics-ppt 技能，以“校园配送机器人”为主题制作 10 页项目路演 PPT。先核对素材，再补缺图，最后导出可编辑的 PPTX 和预览。

## 豆包

建议使用**参考图加提示词**的方式，无需导入技能包。使用可公开的版式图，按需选取封面、图文页、数据页等代表页，与自己的素材一起上传。若当前入口支持生成 PPT，可直接提出文件要求。

> 参考我上传的版式图，为“智慧仓储机器人”制作 12 页中文路演 PPT。沿用蓝白金配色、深蓝标题和底部结论栏。按内容选择左右图文、三栏对比、流程或团队布局。只借鉴版式，换成我的项目文字与图片。每页都配相关图片，文字和照片分层，图表可编辑。不要把整页参考图贴进成品。若无法导出 PPTX，请给出逐页标题、正文、配图要求和版式建议。

如果只得到逐页文案，将它保存为大纲，连同图片交给 Codex 或 WorkBuddy 继续制作。

## 交付前检查

- 在 PowerPoint 中选中照片，右键选择 **更改图片**，确认其他元素不受影响。
- 检查标题换行、人物裁切、数据来源和图表可编辑性。合同与证书原件可作为独立图片保留。
- 参考稿含原项目人物和经营材料。对外分享或上传第三方平台前，请核对授权并移除敏感信息。
