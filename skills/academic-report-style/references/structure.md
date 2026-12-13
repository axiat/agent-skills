# Formal academic-report structure

Use this reference for new reports, outlines, substantial restructuring, and section reviews. Adapt the structure to the assignment,
venue, audience, and evidence. A required template always takes precedence.

## 1. Select the argument pattern

### 1.1 Research or course research report

Default chain:

`research context → existing work → specific gap → research question or comparison goal → method or analytical framework → evidence → interpretation → conclusion`

Each link must explain why the next link is needed. Background does not by itself establish a research gap. A list of papers does not
by itself establish a comparison.

Match methodological framing to the study actually performed: when a report conducts original experiments or primary data collection as its main work, state the experimental setup and primary measurements directly; for a course or survey report based on existing papers, state the primary method as literature synthesis and comparative mechanism analysis (`梳理并对比代表性理论与实证研究`) rather than original data collection or experimentation. In literature-based reports, specify the corpus, selection criteria, comparison dimensions, and any secondary recomputation procedure in the methods section, avoiding phrasing that presents literature synthesis, worked examples, or small checkoff demos as primary large-scale empirical collection (`结合大规模真实执行轨迹……开展定量复算`).

### 1.2 Literature-comparison report

Default chain:

`scope and selection criteria → open questions and comparable settings → representative evidence → cross-paper comparison → synthesis → unresolved questions`

Use a taxonomy inferred from the papers only after presenting the evidence for it.

Organize the main body around shared dimensions such as task formulation, role allocation, communication, decision rule, supervision,
budget, evaluation, and applicability. Per-paper summaries supply evidence for those dimensions; they do not constitute the whole report.

Every comparison needs comparable conditions. Where papers differ in task or budget, explain the limitation of direct numerical
comparison and compare mechanisms instead. When source papers evaluate multi-component or multi-agent methods only against weak baselines (such as single-pass generation or unpruned full-mesh communication), re-anchor the comparison against a budget-aligned strong baseline (such as multi-sample independent voting or asynchronous concurrent tool calls) and compute the resulting cost-gain trade-off from published token and score figures, marking the derived ratios clearly as the report's secondary calculation (§2.7, `language.md` §4.4).

### 1.3 Technical or project report

Default chain:

`requirements → current mechanisms → unmet requirements → design goals → architecture and key mechanisms → implementation → evaluation → applicable conditions`

Demand alone does not prove a technical gap. Derive requirements from use cases or quantified demand, then test existing mechanisms
against those requirements.

Design pages or sections state the increment over existing mechanisms, the baseline, and the evaluation metrics. Leave undecided targets
undecided rather than filling them with aspirational numbers.

### 1.4 Expert-facing formal report

The report should let an expert identify:

- why the problem matters;
- what requirement existing work fails to satisfy;
- what the proposed work changes at mechanism level;
- what evidence supports feasibility and effect;
- which claims remain untested.

When listing common shortcomings, use an authoritative taxonomy where available and support each item with evidence from more than one
external system. Distinguish an unreported validation from a missing capability.

## 2. Section functions

### 2.1 Title

For the report title, name the research object and, when useful, the analytical angle or main relationship. Avoid slogans, oversized claims, and titles that
promise more than the evidence delivers. Avoid uncommon abbreviations, acronyms, codes, and formulas in titles (GB/T 7713.2—2022).
A Chinese title generally stays within 25 characters (GB/T 7713.2—2022); a subtitle may carry the remaining qualification.

书面报告全部章、节标题与页眉统一采用无标点名词短语。逐级、跨章检查冒号、一字线连接号、问号等标点及“两类”“四类”等结构计数词。章名与对应页眉逐字一致。除“绪论”“总结与讨论”“主要结论”“研究局限与展望”等常规结构标题外，实质性章、节标题须保留核心研究对象并界定范围；任何章、节标题（含末章）提前写出具体实证结论、定理性质、优胜机制组合或未定义术语，以及实质性标题遗漏核心主语，均判为 `需修`（`language.md` §7）。

### 2.2 Abstract

Include only the information needed to understand the work independently:

- problem or object;
- gap or purpose;
- material, method, or analytical framework;
- principal evidence or result;
- bounded conclusion.

Do not add background that is not used later or generic significance statements.

Keep the abstract's framing sentence and closing synthesis aligned with the report's macro narrative hierarchy:

- **Honest methodological positioning**: describe what the work actually performs at top level (for example, reviewing and comparing representative theoretical and empirical studies vs. conducting original benchmark experiments). Keep local baseline-control mechanics (`对齐采样预算与工具权限`) and secondary calculations on published numbers out of the headline method statement.
- **Macro-level opening and closing sentences**: focus the abstract's opening purpose sentence and closing conclusion on the core research questions, principal mechanisms, and overarching synthesis (such as cost-benefit criteria and an architecture selection decision tree), rather than elevating secondary protocol sub-rules, illustrative toy calculations, or course-checkoff appendix verification experiments to primary conclusions.
- **Thesis-first paragraphing & sub-mechanism consolidation (`需修`)**: organize a multi-question or multi-dimension abstract into short functional paragraphs—(1) problem trade-off, baseline gap, and report purpose; (2..k) one paragraph per major analytical axis or research question, whose **first sentence directly states the governing thesis or factor list** (for example, opening the applicability paragraph directly with `多智能体系统的适用性主要取决于……`, rather than spending half the paragraph on one negative baseline sub-case before answering what governs applicability). Consolidate sub-phenomena that establish the same macro conclusion (such as minority conformity, majority interference, and multi-round degradation under role differentiation) into one concise synthesis statement, and keep each sentence limited to one core proposition (`language.md` §2.7, §6.1).

The abstract is independent and self-explanatory (GB/T 7713.2—2022): a reader understands it without the body. It uses no
non-common symbols or terms; an unavoidable non-common term or abbreviation is explained at its first occurrence in the abstract
(`language.md` §3.2a tier 3). It carries no equation, figure, table, or reference numbers (no “式（1）”, “图 2”, “[3]”); an
assignment or venue convention that explicitly allows citations in the abstract overrides the reference-number default.

### 2.3 Keywords

Select 3–8 established terms (GB/T 7713.2—2022) that carry genuine academic literature-retrieval selectivity across three levels, avoiding near-synonym padding:

1. **Top-level domain or foundation paradigm**: include the overarching discipline or model paradigm (for example, `大语言模型`, `具身智能`) whenever the specific object term alone (`多智能体协作`) spans multiple unrelated research communities.
2. **Core research object and primary mechanisms**: select the central paradigm and major technical mechanisms analyzed across main sections (for example, `多智能体协作`, `上下文隔离`, `通信机制`).
3. **Exclude non-selective generic labels and narrow sub-techniques**: omit empty general nouns (“方法”“分析”“研究”), generic analytical or structural aspect labels that name a question dimension rather than a technical concept (`适用条件`, `选型建议`, `性能评估`, `影响因素`), and local sub-components or implementation tools (`外部真值核验`, `共享黑板`) already covered by a primary mechanism keyword.

### 2.4 Introduction, chapter openings, and section leads

**顺读与直入核心要求**。摘要按 §2.2 独立概述全文结论。正文从第 1 章至末章按读者已知信息展开。绪论开篇宜用具体任务场景点出核心权衡并在前两段内简明交代全文要解决的研究问题（勿以泛泛的领域通史拖延核心问题），背景小节仅纳入后文论证实际依赖的执行机制与瓶颈（省去后文不使用的周边技术模块罗列），随后在问题节正式界定核心研究问题。问题句只提出待解释的现象或待比较的对象，删去自明修饰，禁止预设后文归纳的答案维度（`language.md` §3.4）。

| 位置 | 应写内容（正面契约） | 判为 `需修` 的内容 |
|---|---|---|
| 绪论文献总览表 | 末列用“研究切入点与本文分析维度”。每行从文献的任务、实验设置或理论假设引出对应章节待分析的问题 | 用“核心机制与本文对比重点”提前列出定理性质、胜负、上限、阈值、费用倍数或未引入的机制。只改列名仍属违规 |
| 基线对比原则 | 说明比较对象、需要对齐的条件、控制理由和待检验的差异 | 宣布哪种方案胜出，或为后文的具体场景提前定义专门机制 |
| 各章与各节导言 | 保持紧凑（1–2 短段，通常约 80–180 字）：用具体任务操作矛盾，或直接点名已引文献在通俗任务类别（如“财报检索任务”与“物品合成规划任务”，或前章已建立的派生结果表）上的实证反差，由任务差异引出本章（节）待分析的核心因素 | 充当目录预告，以“本章首先……其次……最后……”“本节依次考察……”“在[小节标题]层面，需考察……”“亟待从 A、B、C 等维度明确……”复述下级标题；用“以表 1.2 所列……为例”指向不含该数值的绪论总览表；提前抛出本节后文才界定的英文基准代号（如在章首直接写 `Finance Agent`、`PlanCraft`）、提前引入后节/后章才定义的专门机制与复算数据，或未经论证直接宣判本章总体结论 |
| 各小节首句 | 首句直接点明本节标题核心对象的关键区别、成因维度或核心张力（如“单智能体调用外部工具与多个智能体协作的关键区别，在于……”“多智能体系统的任务失败往往与……有关”），再展开文献或证据 | 标题已承诺分析具体主题（如失效成因、协议分工），开头却用整段编年式文献回顾（“早期研究……Du 等……Liang 等……同期学界……然而……”）铺垫，直至段末才引出节题核心对象 |

定量推导与机制展开放在对应分析节，保留原始数据、来源及决定性条件。具体改写见 `examples.md` §§40–42、§46。任一违反均为 `需修`。

### 2.5 Related work or research status

Group work by mechanism, task formulation, or evaluation dimension. For each group, explain representative approaches and the evidence
relevant to the report's gap.

Account for a system's own claims before stating a gap. When stating that a capability is absent or delegated, inspect the relevant
project, component documentation, and deployment description to check whether a similarly named mechanism exists at another level.

### 2.6 Methods or analytical framework

Define the objects, inputs, outputs, assumptions, procedure, metrics, baselines, and implementation or selection conditions needed to
reproduce the analysis.

For literature-based work, specify paper selection, inclusion criteria, data extraction, aggregation, recomputation, and treatment of
incomparable conditions.

Use notation consistently. Define each symbol in the body before relying on it. A notation table can collect these definitions.

### 2.7 Results or evidence analysis

Report observations before interpretation. Identify tables, figures, source values, units, baselines, budgets, and aggregation rules.

For derived values, give enough inputs and operations for the reader to reproduce them. Separate source-reported measurements from the
author's recomputation and illustrative deductions.

### 2.8 Discussion

Interpret what the results mean for the research question. Explain mechanisms, trade-offs, alternative explanations, applicability,
and necessary limitations. Do not repeat the results section with stronger adjectives.

### 2.9 Conclusion

Answer each research question concisely at the **macro synthesis level** (`5.1 主要结论`), introducing no new evidence or unsupported broad claim:

- **Direct subheading structure without meta-lead-ins or monolith blocks (`需修`)**: enter directly under `5.1 主要结论` with short numbered topic subheadings (`**（1）……**`, `**（2）……**`) rather than an empty throat-clearing sentence repeating the heading (`围绕……本文归纳出以下主要结论：`), and divide distinct applicability regimes or mechanism layers into short focused paragraphs (2–4 sentences each) rather than opening with a 70–120 character multi-mechanism `第一，……` summary sentence (bolded or plain) followed by a 300+ character block repeating every clause (`language.md` §1.5, §2.7).
- **Consolidate sub-mechanisms and omit body-level numerical tables (`需修`)**: merge parallel sub-phenomena that point to the same conclusion (such as minority conformity, majority interference, and multi-round degradation under role differentiation) into one synthesis statement. Omit per-benchmark/per-ablation accuracy and token breakdowns, proof-internal distributional assumptions (such as Dirichlet prior parameterizations), granular sub-effect decompositions, and domain-specific screening constants (`45%`, whose transferability belongs in `5.2 研究局限与展望`) so the conclusion synthesizes governing conditions rather than re-telling body chapters (`language.md` §6.1).
- **Separate theoretical results, empirical observations, and author engineering proposals (`需修`)**: keep each statement's epistemic basis explicit (`language.md` §4.4)—bind theoretical properties to their model assumptions (`在同质智能体的对称辩论模型中，……构成鞅 [13]`), bind empirical trends to tested benchmarks (`在图 2.1 所示的实验中……` / `在数学推理任务上也未表现出稳定优势 [13, 14]`), and mark the report's own architectural rules, decision trees, or operational advice explicitly as proposals or recommendations (`宜优先采用……`、`本文提出……`、`本文将上述条件归纳为……`).

Future work is included only when it follows from a specific unresolved issue (such as specifying a concrete controlled experiment in the closing paragraph of `5.2`) or is required by the assignment.

### 2.10 References

Use the required citation style consistently; when a Chinese report or thesis specifies none, use GB/T 7714—2015 (the reference
standard GB/T 7713.2—2022 points to). Verify that every in-text citation resolves to a reference and every listed reference is
used. Do not invent missing bibliographic fields.

### 2.11 Appendices

Place supplementary derivations, extended tables, screenshots, raw outputs, and required evidence that would interrupt the main
argument. The main text must state the conclusions it draws from important appendix material.

## 3. Paragraph models

### 3.1 Questions, topic-first leads, and evidence

Lead thematic sections and analytical paragraphs directly with the governing distinction, cause, or claim promised by the heading (§2.4); when introducing a new empirical comparison or theoretical test, state the specific question and relevant conditions immediately before presenting the evidence and what follows. Never open a thematic paragraph with a multi-paper chronological tour that delays the paragraph's actual point until the final sentence. Apply §2.4 to chapter and section openings.

### 3.2 Failure-pathology to design-mechanism (problem pathology → mechanism → why it works)

When explaining architectural, system, or protocol designs under a task scenario, build causal motivation rather than issuing prescriptive mandates (`面向……任务，系统须结合 A 与 B`):

1. **Problem pathology**: state the task condition and why failure occurs without intervention (for example, unverified intermediate errors compounding down a call chain; delayed asynchronous messages overwriting newer state).
2. **Design mechanism and causal resolution**. Explain the function needed to prevent each failure before naming the mechanism (`language.md` §3.4, `examples.md` §37).
3. **Bounded outcome or trade-off**: state the resulting system property or applicable cost/condition (`能够有效防止状态回退与长程任务偏离`) without exceeding the evidence.

(When merely reporting the measured behavior of an already-motivated component, the compact `operation → condition → observed outcome` sequence remains valid.)

### 3.3 Comparative and multi-factor applicability paragraphs

- **Single-dimension comparison**:
  1. Name the shared comparison dimension.
  2. State each method's mechanism or result under that dimension.
  3. Identify similarities, meaningful differences, and the implication for the research question.
- **Multi-dimensional applicability synthesis (orthogonal factors)** after the evidence for each factor has been presented: when positive applicability scenarios (such as context capacity or data access permissions) and negative/constrained scenarios (such as inter-step state dependency or single-model capability saturation) belong to **different orthogonal dimensions** rather than two poles of one variable, open with an umbrella clause naming the governing factors (`……的适用性主要取决于 A、B、C 与 D 等因素：`), then state each dimension's condition and mechanism effect in parallel clauses—avoiding a false binary pivot (`相反，` / `反之，`) across orthogonal axes (`references/language.md` §5.3).

### 3.4 Gap paragraph

1. State the requirement created by the problem.
2. Identify what existing mechanisms provide.
3. Name the specific missing or unreported capability and the evidence for that judgment.
4. Explain why the gap motivates the following analysis or design.

## 4. Evidence placement

正文逐节先完成概念的单次界定（先交代现象/作用再命名，或承接前句问题语境点出协议/方法/指标名称并在本句谓语或紧邻公式中一次性说明其作用，严禁正文与括注“，即……”双重释义），再引出图表。核对排版后的首次出现位置，图表及其题注、图例、标签和单元格均须位于相应正文定义之后。禁止跨节借用后文才引入的方法及其数据举例（前文或绪论文献总览表已引述的文献任务反差可用于章首引出待分析问题，但具体专门机制的数据随方法定义留在该节）。若前文证据不足以支持原结论，将判断移至证据齐备处或按实际证据收窄措辞。任一违规均为 `需修`（`language.md` §3.2a、§3.4、§4.1，`review.md` §8.2 第 3、7、9、11 项）。

- Place a citation next to the claim it supports, not at the end of a paragraph containing several unrelated claims.
- Keep experimental conditions near numerical results, either in the same sentence, the topic sentence, the table caption, or a shared
  methods statement.
- A figure or table must be discussed for its analytical content, not merely introduced as existing. The body cites each figure and
  table before it appears, and numbering is sequential (GB/T 7713.2—2022); the figure number and caption sit below the figure, the
  table number and title above the table.
- A figure or table reproduced or adapted from another work cites its source in the caption or table note (for example
  “（引自文献 [4] 图 3）” “（据文献 [4] 表 1 绘制）”).
- A caption identifies the system, condition, metric, and source convention needed to interpret the visual; it does not repeat the
  body paragraph.
- Primary sources belong in audience-facing citations. Local file paths and private notes remain working materials.
- When sources disagree, record the discrepancy and explain which source version is used instead of silently selecting the convenient
  value.

## 5. Macro-level concision

Remove a section when its content does not change the argument. Merge sections that perform the same function. Do not add generic
“future directions”“risks”“challenges”“significance” or “scope” sections to imitate a formal template.

In multi-chapter reports or multi-speaker presentations, map adjacent chapters' ownership before drafting. State only the brief handoff interface—what artifact is received from upstream and what artifact is delivered downstream—without re-explaining mechanisms, checks, or background owned by adjacent chapters or co-speakers.

Keep detail at the level where it is used, and foreground the core point at every level:

- main text: claims, mechanisms, comparisons, and conditions needed to understand them;
- methods: reproducible procedure and parameters;
- appendix: extended evidence and supplementary process;
- working notes: retrieval records and private paths;
- speaker notes and spoken scripts: natural verbal explanation matched to page type (`references/language.md` §1.6, §5.4) that separates slide-canvas precision (subsidiary sub-metrics, full multi-card lists, full test caveats, low-level protocol details) from the spoken high-level arc (formal resource phrasing, sole/primary quantitative results, and `等` sampling of parallel cards) while keeping each page focused on its single topic—rather than reciting chronological activity logs, peripheral preconditions, uncontextualized fault triggers, long entity/component inventories, low-level implementation tooling, table columns, or sample IDs. When revising a spoken section, check `.pptx`, legacy `.ppt`, and `.md` bidirectionally via `ppt_to_md.py` (`references/language.md` §1.6) and keep companion cue tables, headings, timings, and QA entries in sync.

## 6. Structural audit

1. The question is explicit and open. Check every introductory table row, baseline principle and chapter opening against §2.4.
2. Check all headings and running heads against §2.1 and each chapter title against its running head. Every major section addresses the research question or purpose without duplicating content owned by adjacent chapters or co-speakers.
3. Each section or slide stays focused on its single topic and follows its page-type skeleton, foregrounding the overall objective, core rationale, or delivered artifact rather than burying the main idea under activity logs, peripheral steps, long entity lists, low-level tooling, or field lists.
4. Existing work is compared on dimensions that matter to the question.
5. The stated gap follows from requirements and evidence.
6. Methods or analytical procedures can be reproduced, technical mechanisms and stage handoffs agree across sections, equations, and diagrams, and companion views (headings, summary/cue tables, timings, QA) stay synchronized with revised body or spoken text.
7. Results are separated from interpretation and proposals.
8. Conclusions do not exceed the evidence.
9. Abstract and conclusion perform different functions without generic repetition.
10. Verify reading order and figure placement under §4. Figures, tables, citations, and appendices have explicit roles, and the structure follows the required assignment or venue template.
