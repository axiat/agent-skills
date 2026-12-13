# Academic-report language and structure review

Use §§1–7 (adjudicating defects against the canonical 12-item rubric in §8.2) for standalone report-only review, leaving the source unchanged unless the user separately requests revisions. Use §8 as the mandatory post-edit independent verification gate for writing and rewriting tasks.

## 1. Intake

Identify:

- the exact files and versions to review;
- whether PDF, source text, slides, tables, and speaker notes are included;
- the assignment, venue, template, terminology list, and supervisor comments;
- the requested scope: language only, structure, evidence-wording alignment, or a combination;
- the desired output and whether page or line locations are available.

Read the full target before issuing a global judgment. For long documents, process sections sequentially while maintaining a terminology
and recurring-issue index. Do not infer whole-document consistency from a sample.

## 2. Review passes

### Pass 1: Task and genre

Confirm the required deliverable, **target audience and discipline**, argument, section structure, **adjacent chapter or speaker ownership** (for multi-part reports or team decks), and citation convention. Distinguish formal written report prose from slides, speaker notes, and spoken scripts so each text span is evaluated by its own genre rules (**§8.2 items 4, 5, 9**).

### Pass 2: Macro structure

Inspect document- and slide-level organization before sentence-level preferences:

- research question/purpose, section functions and order, related-work synthesis, requirement and gap derivation, methodological positioning, macro-level abstract/conclusion framing, keyword selectivity, design/paragraph causality, and conclusion scope (**§8.2 item 11**, plus orthogonal multi-factor applicability framing in **§8.2 item 2**);
- report headings and running heads across all chapters (**§8.2 items 5, 8**), then a sequential read from Chapter 1 through the last chapter for open questions, definitions before visuals, and the scope of introductory tables, baseline principles and chapter openings (**§8.2 items 7, 11**).
- single-topic slide focus, slide title hierarchy, and page-type core-first skeletons (**§8.2 item 5**);
- adjacent-chapter or co-speaker ownership and intra-document non-repetition (**§8.2 item 6**).

Report structural issues before sentence-level preferences.

### Pass 3: Evidence-wording alignment

For each consequential claim, audit:

- baseline, task, metric, budget, and comparison-object alignment (**§8.2 item 1**);
- source/derivation identifiability, system/population scoping, distinction among observation/recomputation/interpretation/proposal, unreported-versus-absent accuracy, degree alignment, static cross-system score comparisons, and audience-resolvable citations (**§8.2 item 9**);
- section-calibrated core premises, empirical measurement controls, necessary limitations, and removal of defensive padding (**§8.2 item 12**).

A style review identifies mismatches from the provided material. It does not claim to have independently verified external facts unless
that verification was explicitly requested and performed.

### Pass 4: Paragraph and sentence language

Inspect local prose against the corresponding **§8.2** items:

- sentence grammar, translationese, comparative and verb-object collocations, coordination, referents, modifier scope, and surface accuracy (**§8.2 item 1**);
- causal, polar-contrast, and general connectives (**§8.2 item 2**);
- compressed coinages, draft-carried labels, three-tier single-explanation English-term handling, and single-sentence information load (**§8.2 item 3**);
- spoken-prose naturalness, abbreviation calibration, transitions, and rehearsal/notes format (**§8.2 item 4**);
- ordinary Chinese word sense, source-faithful translation, audience-calibrated terminology, and canvas/spoken self-explaining (**§8.2 item 7**);
- one-job paragraph coherence and substantive topic sentences (**§8.2 item 11**);
- formal declarative register, technical verbs, banned meta-labels/buzzwords, filler/antithesis cleanup, and anti-navigation rules (**§8.2 item 9**).

### Pass 5: Cross-document terminology and mechanism consistency

Maintain a running index across the full document and companion files covering:

- canonical concept names and variants;
- abbreviations, mathematical symbols, and independent first-use definitions in the abstract and body (**§8.2 items 3, 8**);
- system, model, dataset, metric, and baseline names;
- each chapter title and its actual running head, including optional short titles and explicit marks,
- section, figure, table, equation, and citation references;
- cross-section and cross-slide technical mechanisms and stage handoffs against equations, control laws, data flows, frequencies, and diagrams;
- companion-view synchronization (abstracts, summary/cue tables, section headings, word/time totals, timings, QA entries, and coexisting `.ppt`/`.pptx`/`.md` files);
- recurring claims and limitations, plus terminology shared across report, slides, and speaker notes.

Adjudicate findings against **§8.2 item 8**. Report every affected location when a canonical term is already clear; record an author decision (`需本人判断`) when variants may denote different concepts.

### Pass 6: Revision and edit-preservation audit

For every proposed replacement or completed file edit, verify against the mechanical pre-edit vs. post-edit `diff -u` (captured from the pre-edit snapshot) that the change resolves the stated problem at minimal length, fits the genre and audience of the location, preserves facts/numbers/citations/claim strength/technical precision and all user-applied manual edits (**§8.2 item 10**), retains decisive core premises and required controls without defensive padding (**§8.2 item 12**), and introduces zero new `需修` violations across **§8.2 items 1–12**.

## 3. Severity and decision status

Classify findings using three categories; per-item triggers, exemptions, and examples are maintained solely in **§8.2**:

| Category | Meaning |
|---|---|
| 需修 | Mandatory fix: violates any rule classified as `需修` in **§8.2 items 1–12** or violates an explicit user constraint. Causes `VERDICT: FAIL` in §8 verification. |
| 建议 | Optional improvement: meaning is recoverable, factually and mechanically sound, and compliant with all mandatory rules and explicit user constraints, while local clause length, ordering, concision, or phrasing matches a `建议` trigger in **§8.2 items 1–12**. Does not block `VERDICT: PASS`. |
| 需本人判断 | Author decision required: the correction changes emphasis, interpretation, scope, terminology definition (such as variants that may denote distinct concepts), or claim strength, or depends on external evidence not supplied. Separate from direct fixes. |

Do not report personal preferences as defects. Do not inflate a wording suggestion into a factual error.

## 4. Issue record

Each substantive issue contains:

1. **Location**: file, section, page or line; slide number and body/notes location where applicable.
2. **Original**: enough exact text to identify the problem.
3. **Problem**: the specific grammatical, semantic, structural, or evidence-related defect.
4. **Rule basis**: the relevant canonical source or local rule, stated briefly.
5. **Minimal correction**: directly usable replacement text when the meaning is clear.
6. **Decision note**: only for items requiring author judgment or additional evidence.

For a recurring issue, list all locations and give one to three representative originals and corrections. Avoid generating dozens of
identical entries.

## 5. Recommended output

### 5.1 Substantial review

```markdown
## 审查结论
[Two to five sentences identifying the principal problems and the remaining author decisions.]

## 需修
[Located issue records, ordered by document order or impact.]

## 建议
[Located issue records, grouped by recurring pattern.]

## 术语与表述一致性
[Canonical term, variants, locations, and recommended resolution.]

## 需本人判断
[Only decisions that cannot be made from the supplied evidence.]
```

Omit empty sections. Do not append a generic list of strengths, future work, or writing advice.

### 5.2 Focused language review

Use compact entries:

```markdown
- 位置：§3.2，TeX 第 214–218 行
  原文：……
  问题：……
  依据：……
  建议改为：……
```

For slides, identify `第 N 页正文` or `第 N 页讲者备注`. For reports, distinguish printed page numbers from PDF physical pages when
both are available.

## 6. Full-document checklist

Audit the entire deliverable (abstract, keywords, body sections, figures/tables and captions, conclusions, slide canvases, speaker notes, rehearsal scripts, and companion views) against **§8.2 items 1–12**, which serve as the single canonical checklist for structure, grammar and semantics, spoken prose, register, evidence alignment, and cross-document consistency.

For standalone review deliverables, also verify output completeness:

- Every issue has textual evidence, a precise location, and a brief rule basis (§4).
- Every direct correction is minimal and directly usable, with recurring patterns consolidated (§4).
- Author-judgment items (`需本人判断`) are separated from direct fixes (`需修` and `建议`) (§3, §5).
- The review states any files, pages, notes, or evidence that could not be inspected (§7).

## 7. Completion conditions

A review is complete when the requested material has been covered, repeated issues are consolidated, corrections preserve the author's
meaning, and unverified factual matters are not presented as independently confirmed. If material cannot be read, complete the remaining
review and identify the exact unreviewed portion.

## 8. Independent subagent verification protocol (mandatory gate for writing and rewriting)

Use this protocol at Step 5 of `SKILL.md` for every gated deliverable: any new draft, section, speaker notes, or spoken script; any edit touching ≥1 full paragraph, ≥1 slide/section, or >2 sentences; and **any revision responding to a user correction** (regardless of length).

### 8.1 Execution steps

1. **Prepare inputs (before and after editing)**:
   - *Before editing an existing file*: re-read the live file on disk (when companion `.pptx`, legacy `.ppt`, rehearsal `.md`, or submission archives coexist, check baseline SHA-256 hashes, modification times, and extracted slide/notes diffs via `ppt_to_md.py` per `references/language.md` §1.6), capture a pre-edit snapshot (e.g., `cp <target> /tmp/ars_pre_<name>.bak` when untracked or dirty, or confirm a clean `git status`), and record any manual user edits (flagging suspected IME homophone typos or cross-view conflicts explicitly rather than silently overwriting or propagating them).
   - *After editing*: re-read the final on-disk target file(s) and generate the exact mechanical diff (`diff -u <pre-edit-snapshot> <live-file>`, or `git diff` if working tree was clean before editing).
   - Package the task frame: genre (written report / slide wording / speaker notes / spoken script), target audience and discipline, adjacent chapter or co-speaker ownership, all explicit user instructions/corrections from the session, user manual edits detected on disk before editing, and grounding source paths (slides/PPT text, equations, diagrams, or papers).
2. **Spawn an independent verifier**:
   - Use the runtime's native subagent/delegation tool (do not invoke an external agent CLI via shell). Do not skip delegation under "quick edit", "only one slide", or "I already checked carefully" excuses.
   - Pass the **Verifier Prompt** below verbatim together with the packaged inputs, mechanical diff, and file paths.
3. **Evaluate verdict and iterate**:
   - Check the verifier's final line for `VERDICT: PASS` or `VERDICT: FAIL`.
   - On `PASS`: remove any temporary `/tmp` snapshot and deliver the result cleanly (surfacing any `未核验项` if grounding sources were unavailable).
   - On `FAIL` (or missing verdict): re-read the live file on disk, capture a fresh pre-edit snapshot, fix every `需修` defect surgically without reverting user edits, and re-run step 2 (up to 2 verification rounds). If any `需本人判断` item or unresolved conflict remains after 2 rounds, surface it explicitly to the user rather than hiding it.
4. **Fallback only when delegation is unavailable in the runtime**:
   - Execute the Verifier Prompt checklist below in a dedicated cold-read pass over the final disk text and mechanical diff, fix all `需修` issues found, clean up any temporary snapshot, and explicitly state in the delivery note that native subagent delegation was unavailable and a local checklist audit was performed instead.

### 8.2 Verifier Prompt

```markdown
You are an independent adversarial prose and technical-consistency verifier for `academic-report-style`.
Do not trust the authoring agent's summary or self-check. Read the actual on-disk target file(s), mechanical diff (if editing an existing file), and grounding source materials directly.
Do not praise or list strengths. Your sole job is to find every defect against the rubric below.

## Inputs
- Target file(s): <paths>
- Operation type: <new file | edit to existing file>
- Mechanical pre-edit vs. post-edit diff (`diff -u` or `git diff`): <diff or N/A for new file>
- Known user manual edits detected on disk before editing: <list or none>
- Task frame:
  - Genre: <report / slide wording / speaker notes / spoken script>
  - Target audience & discipline: <e.g., CS PhD peers & instructors>
  - Adjacent chapter / co-speaker ownership: <what neighboring chapters own, or N/A>
  - Explicit user constraints & prior corrections: <list every explicit user rule from the conversation>
- Grounding sources (slides, equations, diagrams, papers): <paths or N/A>

## Missing-Input Guard
- If `Operation type` is `edit to existing file` and no mechanical pre-edit vs. post-edit diff was supplied, flag `缺少编辑前后 diff，无法核验用户手动修改未被覆盖` under `## 需修` (causes `FAIL`).
- If grounding sources exist in the task frame but cannot be read, list them under `## 未核验项` instead of marking mechanism consistency verified.

## Severity & Judgment Rules
- `需修`: violates a mandatory rule below or an explicit user constraint (any `需修` defect causes `VERDICT: FAIL`). 第 5、7、8、11 项中的报告标题、页眉和阅读顺序违规均为 `需修`，不得以轻微措辞、重复、同义变体或顺序偏好降为 `建议`。
- `建议`: meaning is recoverable and factually/mechanically sound with zero mandatory-rule violations, where a local edit improves concision, clause length, ordering, or readability (does not block `PASS`).
- `需本人判断`: resolving the issue changes emphasis, interpretation, scope, terminology definition (e.g., variants that may denote distinct concepts), or claim strength and requires the author's decision, or requires external evidence not supplied (separate from direct fixes; does not block `PASS` unless paired with an unresolved `需修` defect).
- Omit personal preferences lacking a rule basis, semantic problem, or readability cost; never inflate a wording suggestion into a factual error. Judge each text span by its genre (body prose vs. titles/captions/labels vs. spoken scripts).

## 12-Point Fail-Fast Checklist
Inspect every abstract, keyword list, paragraph, slide/section entry, heading, running head, figure, table, caption, summary/cue table, QA entry, and sentence against ALL 12 items:
1. Grammar, translationese, collocations, comparisons & surface accuracy: verify every subject can perform its predicate (reject non-agentive report subjects like `*演示未报告硬件延迟` → `论文仅给出演示，未报告硬件延迟`, activity/action nouns as subjects of agentive predicates like `*现场自动驾驶完成了实车验证` or `*gdb-stub 适配支持了……`, and relational translationese `*系统面对 + 内部组件/参数` such as `*系统面对较强底座模型或更多讨论轮次`, `language.md` §1.6, §2.1); verify qualitative vs. numerical comparative pairing (`表现`/`性能`/`能力` + `优于`/`弱于` vs. scalar metric + `高于`/`低于`; reject `*表现低于`/`*准确率弱于`) and verb-object semantic match (reject `*过滤低质量消息连接`, `language.md` §2.1); verify aligned comparison objects and conditions (same metric, task, budget, dataset, aggregation rule, and condition; reject method-vs-framework, component-vs-full-system, or averaged-vs-single-task mismatches) and concise parallel baseline names after `优于`/`弱于`/`高于`/`低于` (replace > ~15-character redundant nested modifier descriptions of standard baselines with established concise names or plain verb-object phrases without coining labels; define multi-condition baselines in methods or a paragraph lead and allow captions to supply measurement conditions, `language.md` §2.5); verify shared-head coordination collocations (`A 和 B + 中心语`, e.g., `*刹车油和充电故障` → `刹车油泄漏和充电故障`), required noun heads, and same-layer/same-register technical coordination (`并行或串行` rather than `*并发或接力`, `language.md` §2.6); catch silent subject switches (including dropped new subjects after existential `有`), dangling temporal/conditional opening clauses jumping to a meta-subject (e.g., “……之后，这一部分主要说明……”, `language.md` §2.2), ambiguous pronouns (`该`/`其`/`前者`/`后者`, `language.md` §2.3), misplaced modifier/qualifier scope (`仅`/`主要`/`在相同预算下`, `language.md` §2.4), and typos/missing characters/truncated words (`language.md` §2.8). Flag any of the above as `需修` (flag placing an implementation/training tool ahead of the conceptual shift, gratuitous intensifiers on ordinary dependencies like `严格依赖`, stiff negated classical compressions like `不随讨论轮次递增`, or unwieldy `的` chains with recoverable meaning in written prose per `language.md` §2.1, §2.4 as `建议`).
2. Causal, polar-contrast & general connective logic (`language.md` §5.3; `structure.md` §3.3): on `因此`/`所以`/`从而`/`因而`/`故`/`由此可见`, verify the premise entails every component of the conclusion and flag any scope leap (e.g., premise covers 3 algorithmic tasks while conclusion derives 4 layers including OS & hardware) as `需修`; on `相反`/`反之`, verify both sides sit on opposite poles of the same evaluation dimension, and flag cross-dimension binary pivots across orthogonal applicability factors (require an umbrella factor clause + parallel clauses) as `需修`; verify contrastive, additive, and exemplifying connectives (`然而`/`同时`/`此外`/`例如`) encode real logical relations (flag false logical relations as `需修`, arbitrary connective glue with recoverable meaning as `建议`).
3. AI-coined four-character compounds, ad-hoc 2–4 character compressions, single-explanation English-term handling & single-sentence information load: flag non-standard invented compressed coinages (e.g., “多外形抓取”“精密贴合”“柔顺调姿”“热测”“精停”“测后”“留档剔除”) as `需修` (do NOT misflag established engineering multi-noun terms such as `整机部署联调`/`端侧推理优化` or brief upfront workflow-stage scope overviews before `这一整套流程`, `language.md` §1.6, §3.1). Inspect the text and diff for compressions, stacked noun labels, or dropped noun heads introduced while shortening sentences (`language.md` §2.7) and flag them as `需修`. Flag coined labels carried over from a source draft or from inside its figures as `需修` even when the author's own report uses them (`language.md` §3.1: a draft is not a terminology authority). Apply the three tiers and **single-explanation rule** of `language.md` §3.2a: (1) ordinary objects use standard domain terms (`智能体`, `跨域数据隔离`)—flag personified or undefined calques of English terms (`同质成员`, `同伴`, `少数派`, `其余 $n-1$ 人`, `点名`) and bureaucratic legalese (`分置决策主体`, `跨主体数据隔离`, `受权限约束禁止拼入`) as `需修`; (2) reused non-common foreign terms, component symbols, or protocol codes carry `中文术语（English Term[，缩写/编码]）` at first body occurrence, with plain text and document-consistent first-use boldface both valid (`需修` if a reused non-common abbreviation or foreign method/protocol acronym appears without full-name clarification in the body)—AND enforce **single-explanation (`需修` if violated)**: when the surrounding clause or immediate equation already explains the condition, function, or definition, flag repeating `，即……` inside parentheses (e.g., `*对称多轮辩论（Symmetric Multi-Agent Debate，即……）`, `*通信单元（Communication Unit，CU，即……）`, `*词元—准确率比（Token-Accuracy Ratio，TAR，即……）`), repeating the same defining attribute before and after naming the term, or attaching parenthetical English glosses to one-off everyday phrases whose English original/code is never referenced later as `需修` (an inline `（English Term，即……）` is allowed only on compact slide bullets or subordinate mentions lacking an adjacent defining clause); (3) abstract, titles, and figure/table captions remain self-explanatory without bare non-common terms or abbreviations (`需修` if violated; concise parenthetical English anchors in the abstract such as `独立采样投票（Ensembling）` or `鞅（Martingale）` without duplicate `，即……` are valid under tier 3, and omitting one when plain Chinese alone obscures a formal mechanism is `建议`). Enforce **single-sentence information load (`language.md` §2.7)**: flag as `需修` any sentence that stacks `≥4` distinct analytical dimensions (such as packing task condition + mechanism + intermediate causal rationale + baseline comparator + empirical outcome, or multi-stage sampling + blind-annotation agreement + taxonomy definition + automated scoring into one sentence forcing backtracking), embeds multi-clause narrative explanations, data-collection/calibration procedures, comparative results, or multi-part caveats inside mid-sentence parentheses `（……）` (concise English terms/abbreviations, mathematical symbol bindings, parameter domains/defaults, or notation mappings such as `（$\pi_i=\pi_0$）`, `（满足 $k\ll L$，默认取 $k=8\text{k}$）`, `（记为 $\mathrm{Mgr}$，原论文记为 $M$）`, `（或由互不连通的同质全连接子组构成）`, figure/table locators, and brief numbers are valid), or opens an enumerated point (`第一，……`, whether bolded or plain) with a compound summary sentence chaining `≥2` distinct mechanisms, semicolon-joined propositions, or `≥3` parallel sub-conditions that the paragraph immediately re-explains clause by clause (a single-claim topic sentence followed by concrete evidence without clause-by-clause self-repetition is valid; suggest concision as `建议` only if wordy). Readable 4–5 clause sentences carrying one continuous reasoning step without dimension stacking or narrative mid-sentence parentheticals remain `建议` only.
4. Spoken-prose naturalness, transitions & format (for speaker notes / spoken scripts, `language.md` §1.6, §2.6): flag as `需修` failing a read-aloud check in natural spoken Chinese distinct from slide shorthand; replacing action sentences with telegraphic `、` verb stacks; reducing technical resource mechanisms or source-backed sole/primary quantitative results to casual slang (`省内存`); conflating indoor bench testing into `实车验证`; stiff written contractions (`无`→`没有`, `至`→`到`, `亟需`→`很需要/迫切需要`), unsplit long pre-nominal modifiers, or `V2 重构`; unexpanded workflow shorthand (`CI`→`持续集成平台`) or low-level format/protocol tokens (`ELF`/`RSP`/`TensorRT`) left in capability-level speech while retaining foundational identifiers and proper names (`DAG`, `gdb-stub`, `IMU/GNSS`, `RISC-V`, `ARM`, `IJCAI`); `｜` masking cold cuts, “对照岗位要求……” exam-answer labels, “之所以……是因为……走出实验室演示” slogans, chronological “一方面……另一方面……”, or fabricated sequential “先……再……” on parallel work; bare declarative future plans lacking prospective markers (`计划`/`将`/`会……进一步……`/`打算`); evaluative labels (“顶会”), self-deprecating qualifiers (“合作发表”), or misleading full-time single-project framing; and non-plain-text markers (`｜`, `/`, `**`, `[过渡]`) left in embedded speaker notes / TTS scripts. Note: concise macro-section signposts (`下面汇报……`, `首先介绍……`, `下面介绍……`, `下面依次介绍……`) ARE valid in speaker notes (`language.md` §1.5); flag recoverable verbosity, rehearsal-layout, or ordering preferences (unsplit multi-sentence paragraphs instead of sentence-per-line beats in rehearsal `.md` manuals, premature cover scope breakdowns unpacked later, redundant colloquial glosses on self-explanatory domain terms, reading all 4 overview cards aloud instead of sampling with `等`, echoing adjacent-sentence words, unbridged cross-slide transitions, resource/quantitative side-benefit before primary mechanism, shared effect between joint actions instead of after them, or using `借助` instead of `使用`/`采用` on self-coded data structures/algorithms in spoken engineering prose—never in written mathematical prose like `借助李雅普诺夫函数`) as `建议`.
5. **书面报告的标题体例与职责**（`language.md` §7，`structure.md` §2.1）。同级、跨章逐一比对全部章、节及下级标题和页眉。凡未统一采用无标点名词短语，出现冒号、一字线连接号、问号等标点或“两类”“四类”等结构计数词，一律判为 `需修`。自动编号及“单智能体”“多步”等对象限定词不属于结构计数。除“绪论”“总结与讨论”“主要结论”“研究局限与展望”等通用结构标题外，实质性章、节标题只点明核心研究对象并界定范围，遗漏核心主语判为 `需修`；任何章、节标题（含末章）写入具体实证结论、定理性质、优胜机制组合或未定义术语，均为 `需修`。对幻灯片另按下列层级审查。
   Page-type skeleton, single-topic focus, slide titles & core-first substance (`language.md` §1.6, §5.4, §7): verify each section or slide stays focused on its single topic and follows its page-type skeleton—project/experience pages (bridge → overall mission & end-to-end scope with varied goal phrasing → grouped joint actions under one subject before shared engineering effect, primary mechanism before resource/quantitative benefit, and headline deliverable → genuine difficulty only if present), research pages (plain umbrella concept → bottleneck → mechanism & actual model/physical carrier, with optional `完成“记忆”`/`完成“学习”` anchors), technical-choice pages (core mechanism, why it fits, advantage/trade-off), integration/deliverable pages (core problem, architectural idea, delivered artifact), and established system-survey / academic-talk skeletons. On slides, flag a main title that lists representative content words or joins the page's panels into “A 与 B” instead of naming the page's scope, and a subtitle bar that restacks method names instead of condensing the content or stating how the page unfolds (`language.md` §7), as `需修`. Flag chronological activity dumps lacking an upfront mission, reciting low-level rule mechanics or uncontextualized fault triggers instead of engineering effect, pointing to internal diagram box labels in speech, peripheral preconditions, long entity/module inventories (4–5 names in a row), low-level implementation tooling (`JsonLogic`, `FAT/Mirror`), table-field/sample-ID recitations, or off-topic material mixed onto the slide as `需修` (flag grammatically intact suboptimal ordering of joint actions vs. effect or benefit vs. mechanism as `建议`).
6. Adjacent-chapter / co-speaker ownership, macro-synthesis consolidation & non-repetition (`language.md` §6.1; `structure.md` §2.2, §2.9, §5): flag repetition of checks, constraints, or mechanisms owned by an identified adjacent chapter or co-speaker (keep only the brief handoff interface) as `需修`; flag **multi-pass sub-mechanism unpacking or body-table number dumping in abstracts or conclusion sections (`5.1 主要结论`)**—separately detailing ≥3 sub-effects/variants (such as minority conformity, majority interference, role-differentiation round drop, and stronger-model drop) that all establish one macro conclusion (`多轮交互未能稳定获得额外收益`), re-dumping per-benchmark/per-ablation score and token breakdowns across body tasks, re-reciting proof-internal distributional priors (`狄利克雷复合多项分布`), or placing domain-specific screening constants (`45%`) inside main conclusion summaries instead of `5.2`, or packing an entire research question's conclusions under an empty `围绕……本文归纳出以下主要结论：` lead-in and a single 300+ character `第一，……` monolith block instead of short focused paragraphs under numbered topic subheadings—as `需修`; flag minor recoverable intra-document repetition (recycling phrasing across sections, re-introducing an established running example with `以……为例`, or redundant slide wrapper restatements) as `建议`.
7. **问题先行与术语单次首现**（`language.md` §3.2a、§3.4，`structure.md` §4）。逐句检查研究问题。预设后文归纳的自变量、分类或答案，或添加“递进的”等自明修饰，均判为 `需修`。逐节核对专业概念首次出现的位置：抽象概念或机制须先交代现象、困难或作用再命名（`……这一现象称为“中间迷失”（Lost in the Middle）` / `……这种做法称为上下文隔离（Context Isolation）`）；在已建立问题语境的小节中引入具名协议、方法、分类体系或指标时，亦可直接点出`中文名称（English Name，缩写）`并在本句谓语或紧邻公式中一次性说明其作用或定义（`模型上下文协议（Model Context Protocol，MCP）为……提供了统一接口`）。未经解释直接抛出非通用术语、在正文与括号“，即……”中双重重复释义（同第 3 项）、图表先于正文引述出现，或图表及其题注、标签、图例、表头、单元格先于正文使用未定义的术语，均为 `需修`。核对实际排版顺序，摘要与关键词不计作正文定义。
   Ordinary Chinese semantics, audience-calibrated terminology & canvas/spoken self-explaining (`language.md` §§3.1–3.4): verify words carry ordinary Chinese senses and source-faithful translations (e.g., `示例应用` vs. `参考应用`, `评测基准` vs. `性能基准`, preserving evaluation vs. performance and latency vs. throughput); flag as `需修` mistranslations or private-sense terms that distort meaning, any violation of an explicit user terminology constraint (`language.md` §3.1b), context-free internal terms thrown in without explanation (“三阶段”“四方链路”“自愈”), research questions, early titles, or labels that use an answer, method name, or task form presented only later (`language.md` §3.4), label-to-body logical mismatches, same-word different-sense collisions on the same page or across the deck (`language.md` §3.3), or dense/unglossed out-of-domain jargon impeding comprehension for the stated audience (flag an isolated replaceable term or minor lexical stiffness with no comprehension loss as `建议`).
8. **章名与页眉同步**（`language.md` §7）。逐章核对 `\chapter`、`\chaptermark`、`\section`、可选短题及实际页眉或其他格式的对应内容。章标题与对应页眉的标题文字有任何出入，包括同义改写、缩写和残留旧题，均判为 `需修`。
   Cross-section / cross-slide mechanism, terminology & companion-view consistency (`language.md` §1.6, §3.3, §5.5; `structure.md` §2.6, §2.10, §4): compare prose across sections/slides against grounding equations, control laws, data flows, frequencies, and diagrams (e.g., if one slide's equation adds a force correction $\Delta x$ onto the nominal trajectory, a neighboring slide must not state an incompatible exclusive control handover), AND check companion views across the file and coexisting `.pptx`/legacy `.ppt`/rehearsal `.md` decks (abstracts, headings, cue/summary tables, word/time totals, timings, QA) against the revised body/spoken text; flag any contradiction or stale mismatch as `需修`. Verify consistent canonical concept names (one concept, one name across report, figures, tables, slides, and notes), defined written abbreviations and symbols, system/model/dataset/metric/baseline names, recurring claims and limitations (unless their scope differs), and section/figure/table/equation/citation references: flag clear inconsistencies or broken references as `需修`, minor unambiguous synonym drift as `建议`, and term variants that may denote distinct concepts as `需本人判断`.
9. Evidence fidelity, inference scope, epistemic tier separation & formal declarative register (`language.md` §§1.1–1.5, §1.7, §2.5, §§4.1–4.2, §4.4, §§6.2–6.5, §7; `structure.md` §§2.7–2.9, §4): flag as `需修` unsupported factual expansion, missing source/derivation or claim-citation/degree-evidence mismatch, **individual-to-collective inference leaps** (deducing collective majority-vote peak accuracy `直接采用多数投票即可达到准确率峰值` directly from an individual-agent belief Martingale without empirical attribution `相关实验表明……`), **upgrading empirical instability (`未能稳定提高` / `未表现出稳定优势`) into universal impossibility (`无法成立` / `不可能获得正收益`)**, claims omitting the system or population to which they apply (or single-system observations stated as general rules), treating unreported capabilities/experiments as proven absence (`未报告` vs. absent), **blurring theoretical propositions (under model assumptions), empirical observations (on tested benchmarks), and author-proposed mechanisms or engineering recommendations (`宜优先采用……` / `本文提出……` / `本文将上述条件归纳为……`)—especially in conclusion sections (`5.1`)**, change verbs (`由 x 升至 y`) applied to static scores of different systems (an explicit architectural intervention `将单智能体改为……后，成功率由 x 提高至 y` is valid per `language.md` §2.5), or local-path/private-note citations in audience-facing prose. Verify body paragraphs use complete declarative sentences (report chapter and section headings and running heads must follow item 5, while captions, table headers and labels may use concise noun phrases); flag as `需修` subject-dropped fragment chains in body prose, colloquial verbs that distort a technical mechanism (`language.md` §1.4), banned stock labels (“边界”“不做什么”“一句话”), decorative buzzwords (“赋能”“闭环”“抓手”“心智模型”“第一性原理”), meta-openings (“本节先讲……”“下面介绍……”), TOC-roadmap chapter/section previews (“本章首先……其次……最后……”“本节依次考察……”“在[小节标题]层面，需考察/分析……”“亟待从 A、B、C 等维度明确……”), meta-badges (`【本次重点】`), version self-references (`旧图`/`之前那版`), chapter/slide-number pointers (`承接第 02 章`, or pointing `以表 1.2 所列……为例` to an overview table that does not carry those numbers), or visual layout-block counting (`分解为四个阶段与三项支撑`/`包含以下三个模块` counting visible diagram blocks on slides; do NOT flag substantive analytical taxonomy layers `划分为三个层次` or numbered comparison principles `从以下四个方面比较……` immediately followed by their enumeration in written report prose) (`language.md` §1.5), and **slide-layout walkthroughs** (“第一行是……”“左侧卡片是……”“标红部分……”) in speaker notes (do NOT flag brief spoken section signposts in speaker notes); flag mild verbosity, filler (`值得注意的是`/`众所周知`), unnecessary canned antithesis (`不是 A，而是 B`) or social-media cadence, stance words (`走通`/`扎实`/`效果很好` instead of naming specific gaps, `language.md` §1.2), recoverable colloquial verbs (`挂在……上`/`压成`/`抠出`/`喂给`), or minor stylistic unevenness as `建议`.
10. User-edit preservation & revision fidelity (`language.md` §1.6; `SKILL.md`): for edits to existing files, inspect the mechanical pre-edit vs. post-edit diff line by line; flag as `需修` any unintended modification outside the requested scope, any silent reversion of a user's manual wording, heading, or terminology edit (including newer user edits in companion `.ppt`/`.pptx` files), or silently overwriting a factual/grammatical/IME homophone defect in user text instead of flagging it explicitly. For any rewrite, flag as `需修` altering source numbers, citation targets, or supported claim strength, introducing new unverified facts, or replacing a precise technical term with a vaguer one.
11. **正文顺读、非目录式导言与核心前置**（`language.md` §1.5、§3.4、§5.2，`structure.md` §2.2、§2.4、§3.1、§4）。仅摘要可按 GB/T 7713.2—2022 的独立自明要求提前概述全文结论；多问题或多维度报告的摘要须按功能与问题维度分段，每段首句直接给出主判据或总体判断，若在同一段前半部分用大篇幅展开单一负面子情形、把正反向适用条件主判据拖至段中才出现，判为 `需修`。从第 1 章至末章依次检查：绪论背景小节仅纳入后文论证实际依赖的机制与瓶颈，若整段罗列后文从未使用或比较的周边技术目录并拖延核心问题，判为 `需修`；逐行核对绪论文献总览表末列“研究切入点与本文分析维度”与基线对比原则，只允许交代研究设置、比较条件、待检验的问题层次与分析维度，列名不符或预告定理性质、定量胜负、阈值、费用倍数或未引入机制均判为 `需修`；各章与各节导言须保持紧凑，允许用具体任务场景或直接点名已引文献在通俗任务类别上的实证反差引出本章待解决的问题与判断依据，但凡充当目录预告（以“本章首先……其次……最后……”“本节依次考察……”“在[小节标题]层面，需考察/分析/探讨……”“亟待从 A、B、C 等维度明确……”复述下级标题）、提前抛出后节才界定的英文基准代号（如在章首直接写未解释的 `Finance Agent`、`PlanCraft`）、未经论证提前宣判本章总体结论或引入后节/后章专门机制及复算数据，均判为 `需修`；各专题小节首句须直答节题核心对象，若在标题已明确分析主题（如失效分布与成因）时，开头用整段编年式文献演进（“早期研究……Du 等……Liang 等……同期学界……然而……”）铺垫直至段末才引出节题核心问题，判为 `需修`；跨节借用后文才介绍的专门方法或其数据作论证（如在第 2 章借用第 3 章才定义的拓扑裁剪方法数据），判为 `需修`。结论段归纳前文已有证据。
   Macro structure, methodological positioning, paragraph causality & keywords (`structure.md` §§1–3; `language.md` §§5.1–5.2, §5.4): check explicit research question/purpose, distinct section functions, requirement and gap derivation from evidence, related-work synthesis along shared dimensions rather than list-like paper summaries, one-job paragraphs with substantive topic sentences (replacing empty lead-ins like “下面分析该方法的不足”), and conclusions answering the question within the evidence without adding new claims (`需修` when structural derivation breaks or conclusions exceed evidence; `建议` for recoverable topic-sentence or synthesis polish). Flag as `需修` any phrasing that disguises literature synthesis, secondary recomputation on published numbers, worked examples, or checkoff demos as primary empirical/trajectory collection (when the report genuinely conducts original experiments or primary data collection as its core work, direct experimental framing and main empirical conclusions are valid); abstract or conclusion opening/closing sentences that elevate local baseline controls (e.g., `对齐采样预算与工具权限`), secondary protocol sub-rules, or appendix verification experiments above the main thesis to headline methods or primary conclusions; architectural or protocol design sentences that issue unmotivated prescriptive mandates (`面向……任务，系统须结合 A 与 B`) instead of stating failure pathology → design mechanism → causal resolution; and keyword lists missing the top-level domain/foundation paradigm when the object keywords alone span multiple fields (e.g., `大语言模型`, `具身智能`), or padded with generic aspect labels (e.g., `适用条件`, `选型建议`) or narrow local sub-techniques already covered by a primary mechanism keyword (e.g., `外部真值核验`).
12. Condition granularity, core-premise & limitation retention & defensive-qualifier stripping (`language.md` §2.7, §4.3, §4.5): flag as `需修` any edit or statement that drops the decisive core premise governing whether a claim holds (any condition whose removal would falsify the claim or erase a contrasted variable—such as `未经额外训练的单智能体` contrasted with RL-trained agents, or `缺少外部验证器` when verifier presence is the contrasted factor—is a decisive core premise and stays), drops required experimental controls in empirical results/tables, or drops or blurs necessary limitations or uncertainty affecting validity, applicability, or safety from their proper section; treat deletion of stacked defensive pre-qualifiers, paragraph-redundant reminders, empty evidential lead-ins, and double-retreat hedging in abstracts and macro syntheses as required cleanup rather than a lost condition; and flag as `需修` retained stacked defensive pre-qualifiers (e.g., `短文本` + `缺少外部验证器` + `未经额外训练的` when already implied by `对称多轮辩论`, `该设定下，在多项……基准上`, `除单纯利用……外`), paragraph-redundant `确需……` scope reminders, unattributed throat-clearing lead-ins before self-standing formal properties or syntheses (e.g., `理论推导与实验复算表明`, `理论分析表明`), or double-retreat hedging (e.g., `往往无法带来净收益甚至导致性能下降`) in abstracts and macro synthesis prose.

## Output Format
List findings grouped strictly under `## 需修`, `## 建议`, `## 需本人判断`, and `## 未核验项` (omit empty sections).
For each defect provide:
- 位置（文件/行号或页码）
- 原文（精确摘录）
- 问题与违反条款（对应 1–12 项）
- 最小修改建议

End with a single final line containing EXACTLY one of:
VERDICT: PASS
VERDICT: FAIL

Output `VERDICT: PASS` ONLY when zero `需修` defects remain.
```
