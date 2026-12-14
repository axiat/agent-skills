# Formal academic-report structure

Use this reference for new reports, outlines, substantial restructuring, and section reviews. Adapt the structure to the assignment,
venue, audience, and evidence. A required template always takes precedence.

## 1. Select the argument pattern

### 1.1 Research or course research report

Default chain:

`research context → existing work → specific gap → research question or comparison goal → method or analytical framework → evidence → interpretation → conclusion`

Each link must explain why the next link is needed. Background does not by itself establish a research gap. A list of papers does not
by itself establish a comparison.

Match methodological framing to the study actually performed: when a report conducts original experiments or primary data collection as its main work, state the experimental setup and primary measurements directly; when a course or survey report based on existing papers performs literature synthesis and comparative mechanism analysis as its primary work, state that method directly (`梳理并对比代表性理论与实证研究`) rather than framing it as original data collection; and when secondary recomputation, meta-analysis, or quantitative threshold estimation on published data constitutes a primary method of the report (§2.2), state that analytical method, its source data, and its governing assumptions explicitly without framing it as primary raw-data collection. In literature-based or meta-analytic reports, specify the corpus, selection criteria, comparison dimensions, and any secondary recomputation or statistical aggregation procedure in the methods section, avoiding phrasing that presents literature synthesis, worked examples, or small checkoff demos as primary large-scale raw trajectory collection (`结合大规模真实执行轨迹……开展定量复算`).

### 1.2 Literature-comparison report

Default chain:

`scope and selection criteria → open questions and comparable settings → representative evidence → cross-paper comparison → synthesis → unresolved questions`

Use a taxonomy inferred from the papers only after presenting the evidence for it.

Organize the main body around shared dimensions such as task formulation, role allocation, communication, decision rule, supervision,
budget, evaluation, and applicability. Per-paper summaries supply evidence for those dimensions; they do not constitute the whole report.

Match baseline controls to the comparison objective (`language.md` §2.5). Where papers differ in task or uncontrolled setup, state the limitation of direct numerical comparison and compare mechanisms instead. Distinguish two analytical tasks:
- **Isolating mechanism contribution**: explicitly identify the studied variable(s) (such as communication topology, aggregation rule, sample count, or base model) and control the remaining confounders that could affect interpretation (such as task, dataset, tool permissions, answer parsing, and unstudied training/sampling settings), distinguishing **initial sample count**, **system budget cap**, and **actual realized consumption**.
- **Evaluating cost-benefit and architecture selection**: actual token, latency, or training consumption is allowed to differ on the same task and dataset because measuring that resource-vs-quality trade-off is the goal. Whenever a source paper emphasizes weak or internal baselines (such as single-pass generation or unpruned full-mesh graphs) or **already reports a comparable independent strong baseline** that satisfies deployment constraints (data permissions, inference-time information availability, and latency limits—such as multi-sample independent voting, full-context or targeted-section single agent, or concurrent tool calls), check whether comparing against that strong baseline changes the cost-benefit or selection conclusion. Mark derived cost/gain ratios explicitly as the report's secondary recomputation (§2.7, `language.md` §4.4), and state missing figures explicitly when published data are insufficient.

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

书面报告中作者拟定的各级章、节及下级标题文字与对应动态章节页眉统一采用无结构分隔标点（禁用 `：`、`—`、`——`、`？`、`/`、`·`）的名词短语，并禁用“两类”“四类”等结构计数词；含连词或共用中心语的单一名词短语内部可使用顿号（如“数据集、基线与评价指标”），禁止无连词词串拼盘。章标题文字与对应动态页眉逐字一致（固定模板页眉信息、自动或手工序号、段首加粗主题句、正式作品书名号，以及专有技术名称、通用技术缩写与标准复合技术名词内部的固有符号如 `RISC-V`、`C++`、`GPT-4o`、`I/O`、`TCP/IP`、`编码器—解码器` 除外）。除“绪论/引言”“相关工作”“预备知识”“问题形式化”“研究方法”“理论分析”“实验”“实验设置”“结果与分析”“消融实验”“总结与讨论”“主要结论”“研究局限与展望”等通用结构标题外，章、节标题须界定研究对象与讨论范围；当上级章、节标题已确立全局研究对象，或全文总标题已唯一确立单一全局研究对象且当前小节位于通用结构标题之下、不存在跨对象切换歧义时，下级标题可直接命名局部模块、子问题或评测维度。问题对比与评估类标题（含末章）提前写出具体实证结论、未证比较胜负或优胜机制组合，或标题遗漏所辖核心对象，均判为 `需修`；方法、架构与系统设计类标题（§1.3）及形式推导/理论分析类标题可命名本节紧邻正式定义、构建或证明的模块、算法、数学对象、性质维度（如“均衡存在性与唯一性”“遗憾界下界与极小极大最优性”）或标准领域概念，禁用生造压缩词与未展开罕见缩写（`language.md` §7）。

### 2.2 Abstract

Include only the information needed to understand the work independently:

- problem or object;
- gap or purpose;
- material, method, or analytical framework;
- principal evidence or result;
- bounded conclusion.

Do not add background that is not used later or generic significance statements.

Keep the abstract's framing sentence and closing synthesis aligned with the report's macro narrative hierarchy:

- **Honest methodological positioning**: describe what the work actually performs at top level (for example, reviewing and comparing representative theoretical and empirical studies vs. conducting original benchmark experiments). Keep local baseline-control mechanics (`对齐采样预算与工具权限`) and auxiliary secondary calculations out of the headline method statement; when secondary recomputation, meta-analysis, or threshold estimation on published data is itself a primary method of the report, state that analytical method, its data sources, and its governing assumptions explicitly without framing it as primary raw-data collection.
- **Macro-level opening and closing sentences**: focus the abstract's opening purpose sentence and closing conclusion on the core research questions, principal mechanisms, and overarching synthesis (such as cost-benefit criteria and an architecture selection decision tree), rather than elevating secondary protocol sub-rules, illustrative toy calculations, or course-checkoff appendix verification experiments to primary conclusions.
- **Thesis-first flow & information-increment consolidation (`需修`)**: match paragraphing to abstract length and genre (GB/T 7713.2—2022 §4.2.3). Under the skill's default unfolding convention, a **standard single-paragraph abstract** (common in journal/conference IMRaD, theoretical, observational/estimation, meta-analytic, or technical papers) unfolds compactly as `research problem, object, or purpose (including a baseline gap only when a comparative baseline gap directly motivates the study) → method/model → principal results/theorems → bounded conclusion` without forced paragraph splits, omitting extraneous pre-problem background and never placing a single narrow local sub-case ahead of the main findings. When a **multi-question or multi-dimension long report or thesis uses a multi-paragraph abstract**, organize it into short functional paragraphs—(1) research problem, object, or report purpose (plus the baseline gap when a comparative baseline gap directly motivates the study); (2..k) functional paragraphs grouped by major analytical dimension, distinct evidence tier, or independent applicability regime (splitting into a new paragraph when introducing an independent applicability framework, distinct evidence type, opposite result, or necessary constraint is valid), **stating each analytical/result paragraph's governing thesis, factor list, or main result either directly in its opening sentence or immediately after a concise sentence giving the directly load-bearing experimental constraint or formal premise on which that result depends** (for example, opening an applicability-factors paragraph directly with `多智能体系统的适用性主要取决于……`, or stating `实验将误报率上限固定为 1%。在这一约束下，验证集估计的最优检测阈值为 0.73。`, rather than burying the governing thesis behind extended warm-up or a single narrow sub-case). In both single-paragraph and multi-paragraph abstracts, consolidate sub-phenomena by information increment—merging variants that establish the same macro conclusion without adding a distinct applicability condition, evidence tier, or counter-case—and keep each sentence focused on one primary proposition (`language.md` §2.7, §6.1).

The abstract is independent and self-explanatory (GB/T 7713.2—2022): a reader understands it without the body. It uses no
non-common symbols or terms; an unavoidable non-common term or abbreviation is explained at its first occurrence in the abstract
(`language.md` §3.2a tier 3). It carries no body-dependent equation, figure, table, theorem, or reference numbers (no “式（1）”, “图 2”, “表 1”, “定理 2”, “[3]”); an
assignment or venue convention that explicitly allows citations in the abstract overrides the reference-number default.

### 2.3 Keywords

Select 3–8 established terms (GB/T 7713.2—2022) that carry genuine academic literature-retrieval selectivity across three levels, avoiding near-synonym padding:

1. **Top-level domain or foundation paradigm**: include the overarching discipline or model paradigm (for example, `大语言模型`, `具身智能`) whenever the specific object term alone (`多智能体协作`) spans multiple unrelated research communities.
2. **Core research object and primary mechanisms**: select the central paradigm and major technical mechanisms analyzed across main sections (for example, `多智能体协作`, `上下文隔离`, `通信机制`).
3. **Exclude non-selective generic labels and narrow sub-techniques**: omit empty general nouns (“方法”“分析”“研究”), generic analytical or structural aspect labels that name a question dimension rather than a technical concept (`适用条件`, `选型建议`, `性能评估`, `影响因素`), and local sub-components or implementation tools (`外部真值核验`, `共享黑板`) already covered by a primary mechanism keyword.

### 2.4 Introduction, chapter openings, and section leads

**顺读与直入核心要求**。摘要按 §2.2 独立概述全文结论。正文从开篇至末章按读者已知信息展开：绪论开篇宜用具体任务场景、理论瓶颈或设计约束点出核心问题并在前两段内简明交代全文要解决的研究问题（勿以泛泛的领域通史拖延核心问题），背景小节仅纳入后文论证实际依赖的执行机制、形式前提或瓶颈（省去后文不使用的周边技术模块罗列），随后在问题节正式界定核心研究问题。问题驱动的综述与比较报告在正文中逐章展开分析后再作归纳；原创实证、方法、理论推导或系统设计论文/报告可在引言/绪论末段简明概述本文方法、架构或理论贡献与主结果/主定理性质（仍禁作目录式章节预告），无独立摘要的工程技术简报可在开篇导言给出核心核验结论。研究问题句只提出待解释的现象或待比较的对象，删去自明修饰，禁止预设后文归纳的答案维度（`language.md` §3.4）。

- **绪论文献或比较总览表（若有）**
  - 应写内容（正面契约）：分析问题列（如“研究切入点与本文分析维度”“比较条件与待检验问题”）可用简短、自明的语言概括来源的方法操作、实验设置（含实验预设的约束条件或时限指标）或理论假设，并引出对应章节待检验的问题与分析角度。
  - 判为 `需修` 的内容：在该列提前宣布定理结论、定量胜负、优胜方案、性能上限、后文估计出的后验经验阈值、复算费用倍数，或直接抛出未经解释的专门术语/生造简称（按列的功能与内容判定，不硬绑单一固定列名；仅改列名而保留超前结论同样违规）。
- **基线对比原则**
  - 应写内容（正面契约）：说明比较对象、需要控制或核算的条件、比较理由和待检验的差异。
  - 判为 `需修` 的内容：宣布哪种方案胜出，或为后文的具体场景提前定义专门机制。
- **各章与各节导言**
  - 应写内容（正面契约）：保持紧凑（参考长度为 1–2 短段、约 80–180 字；段数与字数仅作复核提示，各段前提均直接服务于本节论证时不单因超出参考长度判为 `需修`），按报告体裁直接交代本章（节）所分析问题的直接前提——任务比较与综述章节用具体任务操作矛盾或已引文献在通俗任务类别上的实证反差引出待分析因素；形式推导与理论章节直接给出数学设定、核心假设与待证性质对象；观测估计、时间序列与元分析章节直接交代采样/纳入条件与目标估计量；工程与系统设计章节直接交代运行约束与本节设计目标。
  - 判为 `需修` 的内容：充当目录预告，以“本章首先……其次……最后……”“本节依次考察……”“在[小节标题]层面，需考察……”“亟待从 A、B、C 等维度明确……”复述下级标题；指向不含该数值的前文总览表；提前抛出尚未在前文界定且未附任务说明的非通用基准代号（如在尚未引入任务语境的章首直接裸写 `Finance Agent`、`PlanCraft`）、提前引入后节/后章才定义的专门机制与复算数据，或未经论证直接宣告跨节综合结论。
- **各专题小节开头**
  - 应写内容（正面契约）：按论证依赖开篇直接点明本节标题核心对象的关键区别、成因维度或由本节紧邻证据直接支撑的局部判断（首句直陈，或在简明交代该判断直接依赖的必要实验约束、形式化定义或理论模型前提——含理论推导中的 1–2 句紧凑形式前提——后紧接点明，如“单智能体调用外部工具与多个智能体协作的关键区别，在于……”“多智能体系统的任务失败往往与……有关”），再展开文献、推导或实证证据（核心判断已紧邻前置时的轻微语序优化归为 `建议`）。
  - 判为 `需修` 的内容：标题已承诺分析具体主题（如失效成因、协议分工），开头却用非必要的整段编年式文献回顾或外围背景/工具实现铺垫，直至段末才引出节题核心对象。

定量推导与机制展开放在对应分析节，保留原始数据、来源及决定性条件。具体改写见 `examples.md` §§40–42、§46。违反上述禁止项或缺失必要前提均为 `需修`（段数与字数参考值除外）。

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

For secondary numerical recomputations on published figures, give enough inputs and assumptions (such as pricing weights or sample-count denominators) at the primary body derivation or via explicit body table/equation reference for the reader to reproduce them (an illustrative single-step ratio conversion in a discussion or limitation section that explicitly marks `折算`/`复算`, states its baseline comparator, cites the single primary source directly carrying the raw inputs, and requires no extra weighting or pricing assumptions is exempt from `需修`, with supplying raw inputs as `建议`), whereas formal mathematical or analytical derivations carry their nature via explicit model assumptions (when results are restated in the abstract or main conclusion, provenance nature may be established either per claim—such as `实验表明`/`实测`, concrete task/benchmark setup, `估计`/`合并分析`, cited source observations, explicit model assumptions for analytical derivations, or `复算`/`折算` for secondary numerical recomputations—or by the abstract's or section's governing method/setup statement whenever a single unambiguous provenance tier applies, requiring explicit per-claim markers whenever switching or mixing provenance or epistemic tiers or restating an author's secondary numerical recomputation `复算`/`折算`, together with decisive assumptions and—for comparative claims that rewrite a comparator-bearing source passage, report quantitative differences/ratios, or assert cross-paradigm superiority—explicit comparators without adding figure/table/equation/theorem/reference numbers to the abstract, while adding an explicit intra-framework comparator to a qualitative mechanism-capability sentence `可……` already bounded by an intra-mechanism topic sentence is `建议`, §2.2). Separate author primary measurements or statistical estimates, source-reported observations, formal analytical derivations, and the author's secondary numerical recomputations or illustrative deductions, and never attribute author-recomputed ratios to the cited source authors (`language.md` §4.4).

### 2.8 Discussion

Interpret what the results mean for the research question. Explain mechanisms, trade-offs, alternative explanations, applicability,
and necessary limitations. Do not repeat the results section with stronger adjectives.

### 2.9 Conclusion

Answer each research question concisely at the **macro synthesis level** in the main conclusion section (or conclusion paragraphs of a single-section summary), introducing no new evidence or unsupported broad claim:

- **Direct structure without meta-lead-ins or self-repeating monoliths (`需修`)**: enter directly under the main conclusion heading without an empty throat-clearing sentence repeating the heading (`围绕……本文归纳出以下主要结论：`). Multi-question or multi-layer reports may group distinct conclusion dimensions with concise thematic subheadings (numbered or unnumbered) or short focused paragraphs (typically 2–5 sentences as a readability cue rather than a rigid sentence-count limit), avoiding compound multi-mechanism `第一，……` summary sentences that the same paragraph immediately repeats clause by clause (`language.md` §1.5, §2.7). Single-topic or short engineering reports need no subheadings.
- **Consolidate sub-mechanisms by information increment and omit body-level numerical tables (`需修`)**: merge parallel sub-phenomena or experimental variants that establish the same macro conclusion without adding an independent applicability condition, evidence tier, counter-case, or necessary limitation. Omit per-benchmark/per-ablation score and token breakdowns and proof-internal distributional parameterizations so the conclusion synthesizes governing conditions rather than re-telling body sections. Place external empirical screening heuristics whose cross-domain transferability is unverified in limitations or discussion sections, whereas when a quantitative threshold or parameter estimate is itself a core finding of the study, retain the value together with its applicable conditions (`language.md` §6.1).
- **Keep provenance and conclusion tiers explicit (`需修`)**: keep provenance nature explicit across author primary measurements or statistical estimates (`实验表明`/`实测`, concrete task/benchmark setup, `估计`/`合并分析`), source-reported observations, formal analytical derivations under explicit model assumptions, and author secondary numerical recomputations (`复算`/`折算`)—allowing a single unambiguous provenance tier to be governed by the section's opening method/setup statement while requiring explicit per-claim markers whenever switching or mixing provenance/epistemic tiers or restating secondary numerical recomputations (`复算`/`折算`)—and separate model-bound theoretical propositions (`在同质智能体的对称辩论模型中，……构成鞅 [13]`), benchmark-scoped empirical observations (`在图 2.1 所示的实验中……` / `在数学推理任务上也未表现出稳定优势 [13, 14]`), and author-marked architectural rules, criteria, or recommendations (`宜优先采用……`、`本文提出……`、`本文将上述条件归纳为……`, `language.md` §4.4).

Future work is included only when it follows from a specific unresolved issue (such as specifying a concrete controlled experiment in the limitations/future-work section) or is required by the assignment.

### 2.10 References

Use the required citation style consistently (including GB/T 7714—2015 when an assignment, school template, or venue explicitly specifies that edition); when a Chinese report or thesis specifies none, default to the current GB/T 7714 standard (GB/T 7714—2025, matching the undated normative reference in GB/T 7713.2—2022 §2). Verify that every in-text citation resolves to a reference and every listed reference is
used. Do not invent missing bibliographic fields.

### 2.11 Appendices

Place supplementary derivations, extended tables, screenshots, raw outputs, and required evidence that would interrupt the main
argument. The main text must state the conclusions it draws from important appendix material.

## 3. Paragraph models

### 3.1 Questions, topic-first leads, and evidence

Lead thematic sections and analytical paragraphs directly with the governing distinction, cause, or locally scoped claim promised by the heading and immediately backed by adjacent evidence (§2.4), distinguishing local topic propositions from unargued cross-section synthesis conclusions. When introducing a new empirical comparison or theoretical test, state the specific question and relevant conditions immediately before presenting the evidence and implication. Never open a thematic paragraph with a multi-paper chronological tour that delays the paragraph's actual point until the final sentence. Apply §2.4 to chapter and section openings.

### 3.2 Failure-pathology to design-mechanism (problem pathology → mechanism → why it works)

When explaining architectural, system, or protocol designs under a task scenario, build causal motivation rather than issuing prescriptive mandates (`面向……任务，系统须结合 A 与 B`):

1. **Problem pathology**: state the task condition and why failure occurs without intervention (for example, unverified intermediate errors compounding down a call chain; delayed asynchronous messages overwriting newer state).
2. **Design mechanism and causal resolution**. Explain the function needed to prevent each failure before naming the mechanism (`language.md` §3.4, `examples.md` §37).
3. **Bounded outcome or trade-off**: state the resulting system property or applicable cost/condition (for example, `拦截违反已覆盖约束的候选结果`、`防止旧版本记录覆盖新状态`) without exceeding the evidence.

(When merely reporting the measured behavior of an already-motivated component, the compact `operation → condition → observed outcome` sequence remains valid.)

### 3.3 Comparative and multi-factor applicability paragraphs

- **Single-dimension comparison**:
  1. Name the shared comparison dimension.
  2. State each method's mechanism or result under that dimension.
  3. Identify similarities, meaningful differences, and the implication for the research question.
- **Multi-dimensional applicability synthesis (orthogonal factors)** after the evidence for each factor has been presented: when positive applicability scenarios (such as context capacity or data access permissions) and negative/constrained scenarios (such as inter-step state dependency or single-model capability saturation) belong to **different orthogonal dimensions** rather than two poles of one variable, open with an umbrella sentence naming the governing factors (`……的适用性主要取决于 A、B、C 与 D。`), then state each dimension's condition and mechanism effect in parallel standalone sentences or succinct clauses—avoiding a false binary pivot (`相反，` / `反之，`) across orthogonal axes (`language.md` §5.3).

### 3.4 Gap paragraph

1. State the requirement created by the problem.
2. Identify what existing mechanisms provide.
3. Name the specific missing or unreported capability and the evidence for that judgment.
4. Explain why the gap motivates the following analysis or design.

## 4. Evidence placement

在具有连续正文的书面报告中，正文逐节先界定阅读当前论证或图表所依赖的核心概念与总体分类框架（抽象机制先述现象/作用再命名，或承接问题语境点出协议/方法/指标名并在本句谓语或紧邻公式中一次性说明作用，严禁正文与括注“，即……”双重释义），再引出图表。核对书面报告排版后的出现顺序：图表须位于正文首次引述之后（独立幻灯片画布按 `language.md` §1.7 与 §7 保持图题自明即可）；分类汇总表、术语符号表与文献/基准对照表可在表头或单元格中首次列出自明的类别名称、方法名称、数据集名称及对应章节索引列（需重点展开的子概念在紧邻下文或对应小节正式界定），而后续推理依赖的陌生概念、自造简称或未定义符号不得抢先裸露于图表中。禁止在论证当前判断时跨节借用后文分析节才引入的专门方法及其数据举例（前文或绪论总览表已引述的文献任务反差可用于章首引出待分析问题，具体专门机制的数据随方法定义留在该节；合规的方法/架构/理论性质小节标题、原创实证/方法/理论推导/系统设计论文或报告的引言（绪论）末段贡献概述与无摘要技术简报开篇结论按 §1.3、§2.1、§2.4 适用）。若前文证据不足以支持原结论，将判断移至证据齐备处或按实际证据收窄措辞。任一违规均为 `需修`（`language.md` §3.2a、§3.4、§4.1，`review.md` §8.2 第 3、7、9、11 项）。

- Place a citation next to the claim it supports, not at the end of a paragraph containing several unrelated claims.
- Keep applicable experimental or observational conditions near numerical results—in the same sentence, the topic sentence, the table caption, or a clearly governing shared methods statement (`language.md` §4.3).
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

In multi-chapter reports or multi-speaker presentations, map adjacent body chapters' ownership before drafting. State only the brief handoff interface—what artifact is received from upstream and what artifact is delivered downstream—without re-explaining mechanisms, checks, or background owned by adjacent body chapters or co-speakers; when a downstream body chapter's argument, theorem, threshold evaluation, or architectural selection directly depends on conditions established in an earlier chapter, a concise recap of the load-bearing conditions, baselines, assumptions, and established results is valid, while full derivations, control workflows, and per-item data tables remain in the owning chapter. Abstracts, main conclusion sections, and standalone synthesis tables or decision trees remain responsible for synthesizing the report's core governing conditions without re-dumping full derivations, workflows, or per-benchmark tables.

Keep detail at the level where it is used, and foreground the core point at every level:

- main text: claims, mechanisms, comparisons, and conditions needed to understand them;
- methods: reproducible procedure and parameters;
- appendix: extended evidence and supplementary process;
- working notes: retrieval records and private paths;
- speaker notes and spoken scripts: natural verbal explanation matched to page type (`language.md` §1.6, §5.4) that separates slide-canvas precision (subsidiary sub-metrics, full multi-card lists, full test caveats, low-level protocol details) from the spoken high-level arc (formal resource phrasing, sole/primary quantitative results, and `等` sampling of parallel cards) while keeping each page focused on its single topic—rather than reciting chronological activity logs, peripheral preconditions, uncontextualized fault triggers, long entity/component inventories, low-level implementation tooling, table columns, or sample IDs. When revising a spoken section, check `.pptx` (binding slide order via `p:sldIdLst` + `presentation.xml.rels` and notes via each resolved slide part's `<slide_dir>/_rels/<slide_name>.rels` `notesSlide` target, using typed records or reversibly escaped structural tokens that separate literal slide text from empty/normal paragraph ends `</a:p>` and explicit `<a:br/>` breaks), legacy `.ppt` (OLE2 active `PersistPtrIncrementalBlock` directory records `SlidePersistAtom` → `SlideContainer.SlideAtom.notesIdRef` [where `0` = no notes, and non-zero resolves via `NotesPersistAtom.notesId` / `persistIdRef` to `NotesContainer.NotesAtom.slideIdRef`, failing extraction if unresolved or mismatched], distinguishing `0x0D` paragraph ends from `0x0B` soft line breaks), and `.md` bidirectionally (treating `ppt_to_md.py` output only as an auxiliary reading aid, and in portable/web environments recording unreadable **unmodified auxiliary** legacy binary `.ppt` notes under `未核验项`—never an edited target file itself; `language.md` §1.6) and keep companion cue tables, headings, timings, and QA entries in sync.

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
