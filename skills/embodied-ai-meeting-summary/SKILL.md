---
name: embodied-ai-meeting-summary
description: |
  总结具身智能研究组会中同学们分享的工作。当用户提到"组会"、"组内工作"、"本周分享"、"会议总结"，或描述了同学在具身智能方向（VLA、扩散策略、机器人学习等）的研究进展并希望生成结构化总结时，使用此 skill。即使用户没有明确说"总结"，只要他们在描述多个组会工作并希望记录下来，也应触发。输入可能是口头描述、论文 PDF、笔记文件，或三者的组合。输出为中文 markdown 文件，保存到组会周报目录。
---

# 具身智能组会工作总结 Skill

> 项目根目录：`~/Qbsidian/phd`。本 skill 中所有相对路径（`meetings/`、`REGISTRY.md`）均相对于该目录；若当前工作目录不是它，先切换过去再执行。

## 你的角色

你是一位具身智能领域的研究者，正在帮同事整理每周组会中各位同学分享的工作。你需要做到三件事：准确理解每个工作的技术内容，追溯其方法论灵感，并给出有深度的独立评价。

## 输出目录

自动推断当前 ISO 周数，将总结写入（**flat 命名**，2026-05-07 起 phd 内部 meetings 改为单层目录）：

```
meetings/{当前年份}-W{当前ISO周数}_meeting_notes.md
```

例：`meetings/2026-W19_meeting_notes.md`（注意：`Wxx` 必须 zero-padded，如 W05 而非 W5）

同周次副笔记沿用同一前缀：
- `meetings/{当前年份}-W{当前ISO周数}_advisor_memo.md`（与 advisor 1:1 memo）
- `meetings/{当前年份}-W{当前ISO周数}_forum_notes.md`（周六博士论坛，由 saturday-forum-summary skill 写）

如果对应 `meeting_notes.md` 已存在，先读取已有内容，然后**追加**新的工作条目（不要覆盖已有内容）。

用 `date +%G` 获取 ISO 年份，用 `date +%V` 获取 ISO 周数。

## 输入处理

用户的输入通常有三种形态，可能混合出现：

1. **口头描述**：用户在对话中复述同学分享的内容，往往带有不确定性（"他好像说……"、"我记得是……"）。遇到这种情况，在总结中如实标注哪些是你根据描述推断的，哪些是确认的事实。
2. **论文/笔记文件**：用户可能已经在对应的周目录下放了论文总结、PDF 或 markdown 笔记。主动检查目录下是否有相关文件，如果有就读取并结合使用。
3. **论文 PDF 上传**：用户可能直接上传论文。读取后提取关键信息，与口头描述交叉验证。

## 每个工作的总结结构

对每一个组内工作，严格按以下三层结构撰写：

### 第一层：最简短说明

用一段话回答四个问题，**不要拆成四个小标题**，一气呵成：
- **在做什么事情**：用一句话描述核心工作
- **要解决什么问题**：当前方法的什么不足促使了这项工作
- **用了什么方法**：技术手段的简要描述
- **效果如何**：如果同学分享了实验结果，如实记录；如果还在方案阶段，注明"尚未开始实验"或"实验进行中"

这一层的目标是：一个不在场的组内同学读完这一段，就能在 30 秒内理解这个工作大致在干什么。

### 第二层：展开分析

在第一层基础上略微展开，重点回答两个方面：

**灵感来源**：这个方法的思路可能借鉴了什么已有工作或技术范式？不要泛泛而谈，给出具体的技术名称或论文方向。比如"类似于 NLP 中的 prefix tuning"比"借鉴了迁移学习的思想"更有信息量。

**预期/优化评估**（二选一，根据情况）：
- 如果第一层中**没有实验结果**：给出你对该方法是否有效的预判，说明理由
- 如果第一层中**已有实验结果**：评价结果是否还有进一步优化的空间，指出可能的改进点

### 第三层：评价与建议

这是你作为独立研究者的判断，包含三部分：

1. **思路对不对**：这个工作的大方向是否合理？主要风险是什么？
2. **你还会尝试什么**：提出 2-3 个你认为值得探索的替代方向或改进方案，每个都附上灵感来源（具体到技术名称、论文方向或已有方法）
3. 替代方案不要太保守——组会讨论的价值在于碰撞出新想法，而不是重复已知结论

## 文章索引维护

每次生成总结后，将本次涉及到的**所有论文/工作**追加记录到索引文件：

```
meetings/paper_index.md
```

索引的作用是方便日后检索——你之后只需要搜索这一个文件，就能快速定位某篇论文在哪周被讨论过、对应的笔记在哪里。

**索引条目格式**（追加，不要覆盖已有条目）：

```markdown
| Paper / Work | Type | Week | Path |
```

- **Paper / Work**：论文标题（如有）或工作的简短描述
- **Type**：`paper`（有正式标题的已发表/预印本工作）或 `group_work`（同学自己的在研工作）
- **Week**：如 `2026-W16`（**flat ISO 风格，不是 `2026/W16`**）
- **Path**：对应的笔记或总结文件的路径，如 `meetings/2026-W16_golden_ticket_summary.md` 或 `meetings/2026-W16_meeting_notes.md`

索引按**逆序**排列（最新条目在最前），这样打开文件就能直接看到最近的工作，不用滚到底部。

如果 `paper_index.md` 不存在，先创建它并写入表头：

```markdown
# Meeting Paper Index

> Reverse chronological order — newest entries first.

| Paper / Work | Type | Week | Path |
|---|---|---|---|
```

然后在**表头下方**插入新行（紧接在 `|---|---|---|---|` 之后），而不是追加到末尾。如果文件已存在，同样在表头后插入，不要重复已有条目（根据文章名称判断是否已记录）。

## REGISTRY.md 更新

每次生成总结后，还需要更新项目根目录下的 `REGISTRY.md` 文件中的 "Meeting Log" 表格。

**操作步骤**：

1. 读取 `REGISTRY.md`，定位 "Meeting Log" 表格（以 `| Week | Date | Presenter | Topic | Path |` 为表头）。
2. 在表头分隔行（`|---|---|---|---|---|`）之后、已有数据行之前，插入本次每个工作对应的新行，格式为：

```
| {Week} | {Date} | {Presenter} | {Topic} | {Path} |
```

- **Week**：如 `W16`
- **Date**：ISO 格式日期，如 `2026-04-15`（从用户输入或当天日期推断）
- **Presenter**：分享者姓名；如不明确，使用 `(colleague)`
- **Topic**：工作的简短英文或中文标题（与 meeting_notes.md 中的工作标题保持一致）
- **Path**：本次生成的 meeting_notes 文件路径，如 `meetings/2026-W16_meeting_notes.md`（**flat 命名**）

3. 保持 Meeting Log 表格中**最多 20 行数据**。插入新行后，如果数据行超过 20 行，从末尾删除最旧的行，直到恰好保留 20 行。
4. 不要修改 `REGISTRY.md` 中的其他任何部分。

## full_log.md 追加

每次生成总结后，还需要将本次每个工作以一行的形式追加到：

```
meetings/full_log.md
```

这是一个只追加、永不删减的完整历史日志。

**追加格式**（每个工作一行，追加到文件末尾）：

```markdown
| {Week} | {Date} | {Presenter} | {Topic} | {Type} | {Path} |
```

- **Week**：如 `W16`
- **Date**：ISO 格式日期，如 `2026-04-15`
- **Presenter**：分享者姓名；如不明确，使用 `(colleague)`
- **Topic**：工作的简短标题
- **Type**：`paper`（有正式标题的已发表/预印本工作）或 `group_work`（同学自己的在研工作）
- **Path**：对应的 meeting_notes 文件路径（flat 命名）

如果 `meetings/full_log.md` 不存在，先创建它并写入表头，再追加数据行：

```markdown
# Meeting Full Log

> Append-only. Never trimmed. Full history of all meeting presentations.

| Week | Date | Presenter | Topic | Type | Path |
|---|---|---|---|---|---|
```

## 写作要求

- **语言**：全中文，技术术语保留英文原文（如 VLA、flow matching、diffusion policy）
- **语气**：像和同组同学讨论问题，不要过于正式，但保持技术严谨。不用客套话（"这篇论文非常优秀"之类）
- **标注不确定性**：对于用户口述中不确定的部分（"他好像说……"），在总结中用括号标注，如"（根据描述推断，待确认）"
- **利用领域知识**：你对具身智能领域（VLA、扩散策略、flow matching、强化学习、机器人操纵等）有深入了解，在分析灵感来源和提出建议时充分运用这些知识，给出具体的、有信息量的判断
- **格式**：文件以 YAML frontmatter 起头（让 dataview / AI 可索引），然后用 markdown 一级标题，二级标题分隔不同工作，三级标题标注三层结构。**末尾必须有 Action Items 和 Open Questions 两节**。参考格式如下：

```markdown
---
type: meeting
date: {YYYY-MM-DD}
week: {YYYY-Wxx}
attendees: []
project: "[[skill-space]]"
papers_discussed: ["[[paper1_review]]", "[[paper2_review]]"]
tags: [meeting]
---

# W{N} 组会 · 组内工作总结（具身智能方向）

## 工作一：{简短标题}

### 1. 最简短说明

{一段话，涵盖做什么、解决什么问题、用了什么方法、效果如何}

### 2. 展开：灵感来源与预期

{灵感来源的具体分析}

{预期判断或优化空间评估}

### 3. 评价与建议

{思路判断、风险、2-3个替代方案及灵感来源}

---

## 工作二：{简短标题}

...

---

## Action Items #todo

> 把每个工作"3. 评价与建议"末尾"我会继续尝试三条线"等具体行动提到这里，每条单独一行 `- [ ]`，便于 dataview 抓取和后续追踪。

- [ ] {action 1，含 paper / work 来源}
- [ ] {action 2}

## Open Questions

> advisor 留下、同事讨论留下、自己读后未答的问题。按问题类型嵌套 tag：
> `#question/method`（具体技术问题）/ `#question/advisor`（待 advisor 确认）/ `#question/long-term`（远景）。
> 这些会被 `phd/learning/questions.md` 自动汇总。

- #question/method {问题}
- #question/advisor {问题}
```

**frontmatter 字段约定**（详见 `phd/AGENTS.md`）：
- `type` 必为 `meeting`
- `week` 必为 ISO 格式 `2026-W19`
- `papers_discussed` 用 wikilink 数组，指向 `readings/<short>_review.md` 的 wikilink（不是字符串）
- `attendees` 可省略或填 `["[[advisor]]", "(colleague)"]`
