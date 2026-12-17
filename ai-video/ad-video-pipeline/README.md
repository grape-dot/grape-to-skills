# ad-video-pipeline

**AI 广告片 / 带货短视频的分段生成全链路**——把"一条 30–60 秒广告片"翻译成"3–6 次 10 秒的独立生成"，让几段拼起来是同一个世界、同一支产品、同一把嗓子。

这条链路交付的不是"更漂亮的提示词"，而是**能直接开跑的一整套素材 + 逐段可粘贴提示词 + 可量化验收**。

版本 `1.0.0`。许可 MIT。零第三方 Python 依赖（脚本只用标准库，需 `ffmpeg` / `ffprobe`）。

## 它解决的问题

四类废片与真因——改提示词基本无效，改**资产**才有效，所以 70% 的工作量在开工前：

| 症状 | 真因 |
| :-- | :-- |
| 产品越生成越扁、越来越像别的产品 | 尺寸口径错，且每次首帧把错口径继承下去 |
| 同一产品段 3 直立、段 4 变圆柱 | 方向与握持姿态没写死 |
| 口型对不上、下颌乱抖 | 嘴不在画框里，或被手指、头发挡掉一半 |
| 五段听起来是五个人 | 音色锁不住，形容词对模型没有任何可测效果 |

## 目录结构

```text
ad-video-pipeline/
├── SKILL.md                        # 主文件：十八条硬规则 + P0–P7 门禁 + 七项写法 + 返修决策树
├── manifest.json                   # 版本 / 归属 / 产出契约 / 已知限制
├── agents/
│   └── interface.yaml              # 跨平台接口（默认 prompt、激活方式、降级策略）
├── evals/
│   └── trigger_cases.json          # 12 条路由用例（6 正例 / 6 近邻负例）
├── references/
│   ├── workflow.md                 # 五阶段逐步操作（抽帧 / 量比例 / 断点 / 时间码取整）
│   ├── pitfalls.md                 # 工程坑与交付前自检（交付前必看）
│   ├── prompt-skeleton.md          # 七项骨架详版 + 段模板与真例
│   ├── reference-image-rules.md    # 参考图上传顺序、缺槽降级、换脸拆槽位
│   ├── product-lock.md             # 产品档案表、三条硬比例、变形禁止清单
│   ├── audio-lipsync.md            # 三轨分离、口型七条、声线复刻链路
│   ├── failure-catalog.md          # 症状 → 根因 → 改法全表
│   ├── transition-grammar.md       # 切点检测、碎段合并、硬切三语法、12 项必改清单
│   ├── qa-checklists.md            # 分段验收清单与全片终检
│   ├── 01-拆镜与分段.md             # P0–P2：算时长、拆对标、定断点
│   ├── 02-资产锁定.md               # P3：产品锁定块、角色单人裁图
│   ├── 03-提示词骨架.md             # P4：七段式结构与三种约束段
│   ├── 04-首帧与接片.md             # P3/P5：竖版首帧、抽末帧、尾帧槽
│   ├── 05-音频链路.md               # P3/P7：复刻四步、混音参数、退路三条
│   ├── 06-失败模式库.md             # P6：判据与补救三级
│   └── 07-验收清单.md               # P6：每段出片后的固定检查顺序
├── scripts/
│   ├── plan_segments.py            # 汉字数 / 按目标语速定时长 / 10 秒切点 / 节拍表
│   ├── last_frame.py               # 抽末帧（自动绕黑帧）
│   ├── prep_still.py               # 竖图裁水印 → 1080×1440（9:16 改 --h 1920）
│   └── voice_clean.py              # 复刻素材：切头尾 + 高通/低通 + 降噪 + 响度归一 → 48k 单声道
└── assets/
    ├── 分镜执行表.template.md       # 新项目起手骨架
    └── 单段提示词.template.md       # 每段提示词的填空骨架
```

> **两套 references 的裁决**：英文名组（`workflow / prompt-skeleton / reference-image-rules / product-lock / audio-lipsync / failure-catalog / transition-grammar / pitfalls / qa-checklists`）更新更晚，含整数时间码、零表格交付、段间硬切；`01–07` 组保留流程门禁、资产四件套与混音参数。**重叠时以英文名组为准。**

## 脚本用法

```bash
python scripts/plan_segments.py 台词.txt --cps 5.6     # 汉字数 / 定时长 / 10 秒切点 / 节拍表
python scripts/last_frame.py 段1.mp4 out.png           # 抽末帧（自动绕黑帧）
python scripts/prep_still.py in.png out.png --w 1080 --h 1440 --trim-bottom 85
python scripts/voice_clean.py 段4.mp4 out.wav          # 复刻素材清洗 → 48k 单声道
```

**成片 / 音频拼接不在本包内**：一律走 `media-merge` skill（先出参数表，三档 `copy / encode-minor / normalize`）。

## 核心约束（节选）

- 一段 = 一次生成 = 一个连续镜头，单次上限约 10 秒；不拆成 2–4 秒的子镜分别生成
- 时间码一律整数秒，不写 `5.2s`；取整后复核每段字/秒
- 段间默认硬切、不接末帧；只有同场景连续推镜的断点才接上段末帧
- 全片零叠化、零渐变、零白闪、零翻页
- 产品形态先锁死再出图：三条硬比例 + 逐条"不得是什么"
- 人物一旦入画不得消失；画面不闪、声音可以砸
- 描述外形 / 产品 / 构图 / 光线必须带 `（如图X）` 指认，图号不超出本段槽位
- 每段提示词整段粘进生成器就能跑，不另挂表格；验收集中到文末自检
- 音色锁不住就抽声线做后期复刻，不靠形容词抽卡

## 使用方式

把整个 `ad-video-pipeline/` 目录复制到 Agent 的技能目录（如 `~/.workbuddy/skills/`）即可；Agent 会根据 `SKILL.md` 的 description 自动匹配触发词（对标视频、分镜执行表、分段生成提示词、产品变形、口型对不上……）。
