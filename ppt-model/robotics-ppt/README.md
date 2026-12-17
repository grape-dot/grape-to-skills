# robotics-ppt

路演演示制作包——按《路演第十版》的蓝白金风格，直接产出**带图、可编辑**的
`.pptx`，而不是一份排版建议。

- **版本**：2.0.0（真源见 `manifest.json`）
- **许可**：MIT（见 `LICENSE`）
- **类型**：模板资产型——直接产出可编辑的 PPTX 文件

## 它做什么

接收「主题 + 分页大纲 + 素材图片」，逐页写清判断、图的作用、对应文件与来源，
用脚本组装成 1280×720 的 PPTX，再导出预览逐页核对后交付。

三条硬要求贯穿全流程：

1. **每页默认至少一张相关实图**——色块、图标、占位框和重复背景不能充当配图。
2. **配图与结论对得上**——图先看内容再按语义分配，用原图展示产品、人物与凭证。
3. **不编造**——数字、成交、背书、人物、证书一律不得虚构；无实绩时改用明确标注的示例、目标与验证方法。

## 目录

| 路径 | 内容 |
| --- | --- |
| `SKILL.md` | 核心逻辑：接收材料规则、原稿 27 页的内容组织、配图与交付四步 |
| `references/layout.md` | 《路演第十版》27 页的选页对照表（按原页号 → 版式类型）+ JSON 结构说明 |
| `references/overview.jpg` | 模板总览图，用于对照选页 |
| `scripts/build.py` | 组装脚本：JSON → `.pptx`（Python 3 + python-pptx + Pillow） |
| `agents/interface.yaml` | 跨平台接口：默认 prompt、激活方式、信任边界、降级策略 |
| `evals/trigger_cases.json` | 12 条路由用例（6 正例 + 6 近邻负例） |

## 快速上手

```bash
# 1. 写方案 JSON（图片路径相对 JSON 所在目录）
# 2. 组装
python scripts/build.py 方案.json
# 3. 导出预览，逐页核对标题换行、文字溢出、主体裁切、证据可读性、图文对应
```

## 复用与验证

在 references/layout.md 查看全套字段和示例。使用 references/cover.pptx 的原生飘带和可编辑文字，在同一文件内生成封面。单图、并列图、时间线、人物、矩阵、图表和证据有不同的布局。默认使用 PowerPoint 图片对象，支持焦点裁切和完整展示。凭证文字为原件的一部分。

安装 Python 3.10+、python-pptx 1.x 和 Pillow 后运行以下命令。

```bash
python scripts/build.py 方案.json 成品.pptx
python scripts/audit.py 方案.json 成品.pptx
python scripts/replace.py 成品.pptx 01-01 课堂.jpg 换图版.pptx
python evals/test_layout.py
```

选中照片右键“更改图片”也可以直接换图。请结合预览检查长文、裁切和表格。只有主题时，由调用技能的智能体准备大纲和配图，组装脚本本身不联网。参考图仅用于对照，不代表原稿中照片、人物和商标可供任意项目使用。
## 复用与验证

在 references/layout.md 查看全套字段和示例。使用 references/cover.pptx 的原生飘带和可编辑文字，在同一文件内生成封面。单图、并列图、时间线、人物、矩阵、图表和证据有不同的布局。默认使用 PowerPoint 图片对象，支持焦点裁切和完整展示。凭证文字为原件的一部分。

安装 Python 3.10+、python-pptx 1.x 和 Pillow 后运行以下命令。

```bash
python scripts/build.py 方案.json 成品.pptx
python scripts/audit.py 方案.json 成品.pptx
python scripts/replace.py 成品.pptx 01-01 课堂.jpg 换图版.pptx
python evals/test_layout.py
```

选中照片右键“更改图片”也可以直接换图。请结合预览检查长文、裁切和表格。只有主题时，由调用技能的智能体准备大纲和配图，组装脚本本身不联网。参考图仅用于对照，不代表原稿中照片、人物和商标可供任意项目使用。
