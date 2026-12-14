---
template_id: buaa_forum_share
deck_id: buaa_forum_share
kind: deck
category: scenario
summary: 北航实验室/博士论坛学术分享复刻模板 —— 白底北航蓝、校徽页眉、标签式内容分块（背景/问题/核心想法/不足/Stage）
keywords: [北航, 学术分享, 组会汇报, 蓝白, 论坛]
primary_color: "#025196"
canvas_format: ppt169
replication_mode: standard
page_count: 8
reference_decks:
  - role: worked_example
    path: "~/Qbsidian/phd/presentations/templates/2025-10-17_<同学>_DSRL.pptx"
    note: "用户指定的后续组会PPTX参考模板；同学 DSRL原生14页16:9，保留报告原内容，vault正本"
  - role: worked_example
    path: "~/ppt-templates/references/buaa_forum_share/冻结VLA_RL控制面_示例终稿.pptx"
    note: "2026-07-29 生成的 11 页科研分享终稿（自己工作汇报）"
  - role: worked_example
    path: "~/Qbsidian/phd/presentations/2026-09-01_soma_三维物体记忆如何注入VLA/slides.pptx"
    note: "2026-09-01 生成的 13 页论文分享终稿（SOMA，讲他人论文；含隐藏页、主图复用淡出遮罩、原文未展开红块）"
placeholders:
  01_cover: ["{{TITLE}}", "{{SUBTITLE}}", "{{WORK_AUTHORS}}", "{{CORRESPONDING_AUTHORS}}", "{{AUTHOR_AFFILIATIONS}}", "{{AUTHOR}}", "{{DATE}}"]
  03a_content_background: ["{{PAGE_TITLE}}", "{{BACKGROUND_TEXT}}", "{{PROBLEM_TEXT}}", "{{PROBLEM_POINT_1}}", "{{PROBLEM_POINT_2}}", "{{CORE_IDEA}}", "{{DIAGRAM_AREA}}"]
  03b_content_related_matrix: ["{{PAGE_TITLE}}", "{{ITEM_1_TITLE}}", "{{ITEM_1_POINT_1}}", "{{ITEM_1_POINT_2}}", "{{ITEM_1_TAG_1}}", "{{ITEM_1_TAG_2}}", "{{ITEM_2_TITLE}}", "{{ITEM_2_POINT_1}}", "{{ITEM_2_POINT_2}}", "{{ITEM_2_TAG_1}}", "{{ITEM_2_TAG_2}}", "{{ITEM_3_TITLE}}", "{{ITEM_3_POINT_1}}", "{{ITEM_3_POINT_2}}", "{{ITEM_3_TAG_1}}", "{{ITEM_3_TAG_2}}", "{{ITEM_4_TITLE}}", "{{ITEM_4_POINT_1}}", "{{ITEM_4_POINT_2}}", "{{ITEM_4_TAG_1}}", "{{ITEM_4_TAG_2}}"]
  03c_content_related_compare: ["{{PAGE_TITLE}}", "{{METHOD_1_NAME}}", "{{METHOD_1_DESC}}", "{{METHOD_1_FORMULA}}", "{{METHOD_1_LIMIT}}", "{{METHOD_2_NAME}}", "{{METHOD_2_DESC}}", "{{METHOD_2_FORMULA}}", "{{METHOD_2_LIMIT}}", "{{METHOD_3_NAME}}", "{{METHOD_3_DESC}}", "{{METHOD_3_FORMULA}}", "{{METHOD_3_LIMIT}}"]
  03d_content_theory: ["{{PAGE_TITLE}}", "{{PROBLEM_STATEMENT}}", "{{SYMBOL_DEFS}}", "{{KEY_RULE_NAME}}", "{{KEY_RULE_DESC}}", "{{DIAGRAM_AREA}}", "{{FORMULA_AREA}}"]
  03e_content_design_principle: ["{{PAGE_TITLE}}", "{{RULE_NAME}}", "{{FORMULA_AREA}}", "{{POINT_1}}", "{{POINT_1_NOTE}}", "{{POINT_2}}", "{{POINT_2_NOTE}}", "{{POINT_3}}"]
  03f_content_design_overview: ["{{PAGE_TITLE}}", "{{LEFT_TAB}}", "{{RIGHT_TAB}}", "{{LEFT_SECTION_1}}", "{{LEFT_DIAGRAM_1}}", "{{LEFT_SECTION_2}}", "{{LEFT_DIAGRAM_2}}", "{{RIGHT_SECTION_1}}", "{{RIGHT_DIAGRAM_1}}", "{{RIGHT_SECTION_2}}", "{{RIGHT_DIAGRAM_2}}"]
  03g_content_design_stages: ["{{PAGE_TITLE}}", "{{OVERVIEW_DIAGRAM}}", "{{STAGE_1_TEXT}}", "{{STAGE_1_NOTE}}", "{{STAGE_2_TEXT}}", "{{STAGE_2_NOTE}}", "{{STAGE_3_TEXT}}", "{{STAGE_3_NOTE}}"]
---

# 北航论坛学术分享模板 — Design Specification

> 复刻自 2026-07-11 博士论坛同学汇报的截图（type C 视觉参考，standard 模式）。颜色为截图取色近似值；若日后拿到原始 .pptx，可用 `pptx_template_import.py` 走 fidelity 模式原地升级本包，接口不变。

## I. Template Overview

- 用途：实验室组会 / 博士论坛 / 学术研讨的研究方案分享。受众为同实验室研究生与导师，信息密度高，一页承载一个完整论点。
- 主题模式：浅色。白底 + 北航蓝，无多余装饰；识别特征是「校徽页眉 + 蓝粗页标题 + 短粗蓝条接细长蓝线的双线分隔」以及通篇「加粗标签起头」的段落写法。
- 分页节奏与叙事链路（新 deck 按此展开论证，可按内容增删；每页视觉分块见 §VI）：
  1. 封面
  2. 背景介绍：趋势一句 → 指出现状的固化矛盾 → 2 条具体痛点 → 核心想法收成一句研究问题（提问式如「如何在不依赖 X 的前提下把 Y 转化为 Z」是常见写法之一，不强制）；底部示意图画出角色间的双向交互关系
  3. 相关工作·四分类：把领域收拢为 4 类，每类给「做了什么 + 沉淀不下来什么」；分类要构造得让空缺处正好落在本工作的位置，收尾点明 focus 哪一类
  4. 相关工作·对比：逐 baseline「一句定义 + 公式 + 不足：」，不足按递进排列（不知道怎么做 → 知其然不知其所以然 → 代价太高），最后一条不足直接引出本方法要补的点
  5. 理论分析：先一句「现有工作关注 A，而我们关注 B」定调 → 符号定义 → 关键准则（单句陈述），再用对照图（原结构 vs 干预/改造后结构）+ 底部公式提供理论支撑
  6. 方案设计·原理：公式置顶，分点把公式的每一部分翻译成直觉解释，每点下挂一条蓝色口语化自问句（如「看到 X，应该给它哪一条建议？」）
  7. 方案设计·总览：双角色（如端/云）两栏 × 训练/推理两态的系统图
  8. 方案设计·阶段分解：总览图缩版压顶，Stage1-3 按数据流顺序给实现细节，末尾一条给可验证/可干预的检查手段
- **论文分享变体**（讲他人论文，按 ppt-master 分步确认流程展开）：封面 → 动机（任务例子 + 底部「共同点：」）→ 替代路线排除（提问式领起 + 否定式理由 + 「结论：」）→ 问题定义（背景：/问题：/想法：）→ 相关工作（分类判据 + 各缺什么 + 本文落点）→ 方法总览（论文主图整页）→ 方法细节（按论文自身分段一段一页，同图复用 + 白色半透明淡出遮罩）→ 实验（任务数据 / 训练评测 / 结果消融，Figure/Table 截图 + 边栏事实块 + 「原文未展开」红块）→ 定位与思考。具体页型契约见本文件 §VI，叙事模式参考 ppt-master `references/modes/pyramid.md` 与 `SKILL.md`。
- 若内容含实验结果、总结计划等本包未覆盖的页型，沿用 03x 内容页的页眉与正文规范自由设计，不破坏视觉语言。

## II. Color Scheme

| 角色 | HEX | 用法 |
|---|---|---|
| primary 北航蓝 | `#025196` | 封面横带、页标题、双线分隔条 |
| accent 强调蓝 | `#2E74B5` | 正文关键词、蓝色子问句、方法名 |
| 正文 | `#262626` | 正文文字（次级说明 `#595959`） |
| 背景 | `#FFFFFF` | 全部页面底色 |
| 分类蓝 | 边 `#8FAADC` / 题 `#4472C4` / 底 `#F6F9FE` | 四分类卡片 1 号（tab、面板同用） |
| 分类绿 | 边 `#A9D18E` / 题 `#538135` / 底 `#F5FAF2` | 四分类卡片 2 号 |
| 分类紫 | 边 `#B4A7D6` / 题 `#7030A0` / 底 `#F7F4FB` | 四分类卡片 3 号；双栏页内的小节标题也用紫 `#7030A0` |
| 分类橙 | 边 `#F4B183` / 题 `#ED7D31` / 底 `#FEF7F0` | 四分类卡片 4 号、右侧面板（如 LLM/云侧） |
| 虚线分隔 | `#BFBFBF`（`stroke-dasharray="4,4"`） | 方法对比段之间 |

应用规则：正文加粗标签（背景：/问题：/不足：/StageN：）用正文黑加粗，不用蓝；蓝色留给关键词与方法名，一句最多 1–2 处。

## III. Typography

- 全部文本：`'Microsoft YaHei', 'PingFang SC', Arial`。
- 页内标题 40px 加粗蓝；封面主标题 52px 加粗白；正文基线 22–24px；卡片条目 17px；次级备注 20–21px。
- 公式一律走 LaTeX 渲染管线出 PNG（`formula_policy: mixed` 起步），放入模板预留的公式区，不用文本硬拼。

## IV. Signature Design Elements

- 内容页页眉（每页固定）：左上校徽 66px + 蓝粗标题 + 双线分隔——短粗条（150×7）接通宽细线（2px），同为 `#025196`：

```xml
<g id="header">
  <image href="buaa_emblem.png" x="34" y="20" width="66" height="66"/>
  <text x="120" y="72" font-family="'Microsoft YaHei', 'PingFang SC', Arial" font-size="40" font-weight="bold" fill="#025196">{{PAGE_TITLE}}</text>
  <rect x="120" y="94" width="150" height="7" fill="#025196"/>
  <rect x="120" y="99" width="1110" height="2" fill="#025196"/>
</g>
```

- 封面：白底上 `#025196` 通宽横带（y=205，高 390），居中透明圆形校徽骑跨横带上缘，右上横版校名 logo。
- 标签式段落：一行 = 一个 `<text>`，加粗标签用 `<tspan font-weight="bold">背景：</tspan>` 起头，内容跟随其后。
- 图示/公式占位：圆角虚线框（`stroke="#C9D6EA"` 或 `#9CB3D9`，`fill="#FBFCFE"`）+ 居中灰字占位符。

## V. Voice & Tone（语言风格，生成内容时照抄）

- 每个论点段以加粗标签起头：**背景：** / **问题：** / **核心想法：** / **符号定义：** / **不足：** / **StageN：**（论文分享加 **想法：** / **共同点：** / **结论：**），标签后直接给结论句。排除式论证用提问式领起（「多放摄像头？」）。
- 短句高密度，一页一个完整论点；bullet 层级 ≤ 2，子层用蓝色 `#2E74B5` 写成口语化的自问句（如"看到模型现在的推理过程，应该给它哪一条改错建议？"）。
- 对比性内容（相关工作、baseline）逐条给「一句定义 + 不足：」，不足处直陈缺陷，不绕弯。论文没写清的地方用红色「原文未展开」小标题块直标缺什么（红 `#C0504D` 只用于缺口与警示）。
- 页标题用「节名 · 本页题」或「节名 ｜ 本页题」：节名从固定词表（背景/动机/问题定义/相关工作/理论分析/方案设计/论文解读/实验/定位），全 deck 统一一种分隔符。
- 中文为主，术语、方法名、会议名保留英文原文（TTL、CoT、NeurIPS 2025）。
- 关键词蓝色强调，一句最多 1–2 处；不给连接词、普通动词上色。
- 来源标注：引用论文的图、表时，可在图旁用 16px 灰字（`#595959`）标注其在原文中的位置（`原文 Fig. 1`、`Table 2`、`§4.1`；同页含多篇论文的图时加论文简称，如 `DSRL Fig. 1`）。论文本身的出处（标题、作者、会议、年份、arXiv 号）只在初次引入该论文的页面标注，其余页面禁止出现来源行或页脚来源。禁止本地仓库路径与个人笔记引用。页码右下角 16px 灰字。
- 详细语言规范（书面陈述句、否定式评价、术语动词、讲稿约定）以 academic-report-style `references/language.md` 与 ppt-master `workflows/expert-presentation.md` §5 为准。

## VI. Page Roster

`{{WORK_AUTHORS}}` 填论文原署名前三位作者及“等”，`{{CORRESPONDING_AUTHORS}}` 填全部通讯作者，`{{AUTHOR_AFFILIATIONS}}` 填论文署名机构；`{{AUTHOR}}` 仅填写汇报人。综合汇报按所选论文分别署名；纯进度汇报省略 `work-author-block`。

| 文件 | 页型 | 内容契约 |
|---|---|---|
| `01_cover.svg` | 封面 | 蓝色横带居中两行标题 + 骑跨带缘的圆形校徽；元信息按 frontmatter 字段顺序居中排布，作品署名区使用 22px 白字；右上横版校名 logo |
| `03a_content_background.svg` | 背景介绍 | 固定三段：背景：单句陈述 → 问题：单句陈述 + 2 条 bullet → 核心想法：单句概括；底部居中示意图区 |
| `03b_content_related_matrix.svg` | 相关工作·分类 | 2×2 彩色卡片（蓝/绿/紫/橙），每卡：圆形图标 + 编号分类名 + 2 条「现状/不足」bullet + 2 枚代表论文徽章（`论文名 (会议 年份)`） |
| `03c_content_related_compare.svg` | 相关工作·对比 | 3 段方法对比，段内：蓝粗方法名 + 一句定义 → 居中公式区 → 不足：一句缺陷；段间虚线分隔 |
| `03d_content_theory.svg` | 理论分析 | 问题： / 符号定义： / {{KEY_RULE_NAME}}： 三行 → 居中大图区（如 SCM 因果图）→ 底部公式区 |
| `03e_content_design_principle.svg` | 方案设计·原理 | 顶部「{{RULE_NAME}}：+ 公式区」→ 分点解释，每点下挂一条蓝色自问句 |
| `03f_content_design_overview.svg` | 方案设计·总览 | 左右双栏圆角面板（左蓝 tab / 右橙 tab，如 SLM/LLM），每栏两个紫色小节标题各配图区，中间横向虚线分隔 |
| `03g_content_design_stages.svg` | 方案设计·分解 | 上半总览图缩版 + Stage1/2/3 三段（加粗标签 + 正文 + 「– 备注」次级行） |

论文分享常用页型（本包无独立 SVG，按 03x 页眉与正文规范自由设计，实例见 §VIII SOMA 终稿）：

| 页型 | 内容契约 |
|---|---|
| 动机例子页 | 2–3 个任务例子图（论文 Figure 1 或自领域素材）+ 每例一句失败现象 + 底部 hairline 上「共同点：…」一行 |
| 替代路线排除页 | 每路线一行：提问式蓝粗领起（「多放摄像头？」）+ 否定式理由两句（可含量化数字）+ 行间 hairline；末尾「结论：…」 |
| 方法总览页 | 论文框架图整页居中（no-crop 保原比例），无其他文字块 |
| 方法细节页 | 同一主图同位复用 + 白色半透明矩形（`fill-opacity≈0.84`）淡出非本段面板；页内按论文步骤展开；公式走 LaTeX PNG |
| 实验证据页 | 顶部 26px 粗体黑设问/结论句 + Figure/Table 截图主体 + 边栏事实块（训练设置/评测口径：蓝粗小标题 + 两句事实）；论文缺失信息放红色「原文未展开」块 |
| 定位页 | 领域版图/层级图（自绘细线矢量或授权截图）+ 未来方向短列表 |

## VII. Assets

| 文件 | 尺寸 | 用途 |
|---|---|---|
| `buaa_emblem.png` | 292×292，透明圆形 | 封面居中校徽、内容页页眉（Step 3 后位于项目 `images/`，成品页引用 `../images/buaa_emblem.png`） |
| `buaa_logo_horizontal.png` | 860×160，浅色底 | 封面右上横版校名（同上，引用 `../images/buaa_logo_horizontal.png`） |

## VIII. Reference Decks

| 文件 | 角色 | 适用范围与使用限制 |
|---|---|---|
| `~/Qbsidian/phd/presentations/templates/2025-10-17_<同学>_DSRL.pptx` | 用户指定的组会 PPTX 参考模板；同学 2025-10-17 DSRL 分享，14 页、16:9、原生可编辑 | 用于后续组会版式与结构参考；原生模板填充以此 PPTX 为输入；vault 正本，勿复制进运行时 SVG 资产目录 |
| `~/ppt-templates/references/buaa_forum_share/冻结VLA_RL控制面_示例终稿.pptx` | 11 页完整科研分享实例（自己工作汇报）；覆盖封面、背景、相关工作、理论、方案、实验与结论页的组合 | 用于版式与叙事参考；不作为原始 BUAA 模板或 fidelity 复刻源 |
| `~/Qbsidian/phd/presentations/2026-09-01_soma_三维物体记忆如何注入VLA/slides.pptx` | 13 页论文分享实例（SOMA，讲他人论文）；覆盖动机例子、替代路线排除、问题定义、分类树、方法总览/细节（主图复用 + 淡出遮罩）、实验证据、定位页与隐藏页 | 用于论文分享页型与讲稿（页内 notes）参考；vault 正本，勿复制 |
