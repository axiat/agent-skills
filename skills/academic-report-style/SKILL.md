---
name: academic-report-style
description: >
  Write, rewrite, outline, or review Chinese academic reports, research reports, course reports, formal technical reports,
  expert-facing reports, and paper-like prose using a formal declarative register. Use for 学术报告、研究报告、课程报告、
  正式技术报告、专家报告、学术语言、正式书面用语、报告润色、文风审查、术语一致性、段落逻辑、证据与表述匹配、讲稿、口述稿、排练手册、汇报稿、逐字稿。
  Also applicable to the wording and drafting of slides, speaker notes, and spoken rehearsal scripts when the request is about language and prose rather than deck production.
user-invocable: true
---

# Academic Report Style

Produce precise, restrained, evidence-matched Chinese academic and formal-report prose. This skill owns language, paragraph logic,
report structure, and wording review. It does not own presentation design, paper discovery, or factual verification unless the user
includes those tasks.

## Canonical sources

Read the sources needed for the current task before writing or reviewing. Relative paths in `SKILL.md` (`references/...`) resolve from this skill's root directory, while inside `references/*.md` bare sibling filenames (`language.md`, `structure.md`, `review.md`, `examples.md`) resolve within `references/` and `../SKILL.md` refers to this root file; do not wait for a `SKILL_DIR` variable to be expanded.

1. `~/AI_SHARED_MEMORY.md`
   - Read `Minimal, Bounded, Dense Outputs` and `Formal declarative register`.
   - This is the canonical source for personal register, density, banned stock phrasing, and formal declarative prose.
2. `~/.agents/skills/ppt-master/workflows/expert-presentation.md` §§2–3 (expert-facing slide decks only, non-language scope)
   - Consult §§2–3 only when the task concerns BUAA expert-facing slide layout, native deck reuse, or reference page types (never for general wording or spoken-script rules). General Chinese slide-wording, canvas/spoken self-explaining, and spoken-script rules—including the three-paragraph external system-survey spoken skeleton—are owned canonically by `references/language.md` in this skill.

Three-tier precedence governs writing and review: (1) task-specific explicit user instructions, mandatory assignment rules, supplied
venue or form templates, terminology lists, and supervisor comments > (2) Canonical source 1 above (personal default register and
banned-label rules) > (3) remaining skill defaults below. Facts and citations follow primary sources, not these style files. This skill
extends the canonical sources above with operational enforcement for reports and spoken scripts (audience-calibrated terminology, zero
ad-hoc compressed coinages, uncompressed spoken prose, cross-section mechanism consistency, user-edit preservation, and independent
subagent verification).

## Task routing

- **New report or section** — Required local reading: `references/structure.md`, `references/language.md`, `references/review.md` (§8). Default deliverable: source-grounded prose in the requested structure.
- **Outline or restructuring** — Required local reading: `references/structure.md`, `references/language.md` §§3.4, 7, `references/review.md` (§8). Default deliverable: section and paragraph plan with claim-evidence mapping.
- **Rewrite or polish** — Required local reading: `references/structure.md` (applicable sections including §§2.1–2.4, §2.9, §§3.2–3.3, §4), `references/language.md`, `references/review.md` (§8); consult `references/examples.md` when useful. Default deliverable: minimally revised text (preserving user edits) plus only material unresolved issues.
- **Language or style review** — Required local reading: `references/review.md`, `references/language.md`. Default deliverable: located issues with rule basis and minimal corrections.
- **Terminology consistency review** — Required local reading: `references/review.md`, `references/language.md`. Default deliverable: canonical-term recommendations and every inconsistent location.
- **Slide wording, speaker notes, or spoken script** — Required local reading: `references/language.md`, `references/structure.md`, `references/review.md`. Default deliverable: speakable formal prose or wording review; do not enter a PPT production workflow.
- **PPT design, re-layout, or export** — Required local reading: none here. Default deliverable: route to `ppt-master`.

## Working contract

- Match the language of the source and request. Keep technical terms, citations, equations, and code in their original form unless
  a translation or terminology change is requested. When English technical concepts enter Chinese prose, follow the three tiers and single-explanation rule in
  `references/language.md` §3.2a (standard field term without personification; first-use `中文术语（English Term[，缩写]）` explained once in surrounding prose without redundant `，即……` double-glossing;
  self-explanatory abstract, titles, and captions), aligned with GB/T 7713.2—2022.
- Preserve facts, numbers, citation targets, claim strength, honest methodological positioning (`references/structure.md` §1.1, §2.2), the decisive premise and baseline comparator that determine whether each claim or directional difference holds, and—in empirical results sections, tables, and captions—full experimental controls. In abstracts and macro syntheses, omit only qualifiers logically entailed by the preceding definition or model assumption, paragraph-redundant scope reminders, and vague double-retreat clichés (`references/language.md` §4.3, §4.5), without replacing warranted uncertainty with deterministic claims, upgrading empirical instability into universal impossibility, or leaping from individual-node properties to collective-voting extrema (`references/language.md` §4.1).
- Keep both result provenance and conclusion nature explicit (`references/language.md` §4.4, `references/structure.md` §2.7, §2.9): distinguish the author's primary measurements or statistical estimates (`实测`/`估计`/`合并分析`), source-reported observations, formal mathematical or analytical derivations (carried by explicit model assumptions), author secondary numerical recomputations on published figures (`复算`/`折算`, providing full input figures and assumptions at the primary body derivation or via body table/equation reference—excluding an illustrative single-step ratio conversion in a discussion or limitation section that explicitly marks `折算`/`复算`, states its baseline comparator, cites the single primary source directly carrying the raw inputs, and requires no extra weighting or pricing assumptions, where supplying raw inputs is `建议`; when results are restated in abstracts or main conclusions, provenance nature may be established either per claim—such as `实验表明`/`实测`, concrete task/benchmark setup, `估计`/`合并分析`, cited source observations, explicit model assumptions for analytical derivations, or `复算`/`折算` for secondary numerical recomputations—or by the abstract's or section's governing method/setup statement whenever a single unambiguous provenance tier applies, requiring explicit per-claim markers whenever switching or mixing provenance or epistemic tiers or restating an author's secondary numerical recomputation `复算`/`折算`, together with decisive assumptions and—for comparative results that rewrite a comparator-bearing source claim, report quantitative differences/ratios, or assert cross-paradigm superiority—explicit baseline comparators without raw data dumps or body-numbered figure/table/equation/theorem/reference labels in abstracts, while adding an explicit intra-framework comparator to a qualitative mechanism-capability sentence `可……` already bounded by an intra-mechanism topic sentence is `建议`), and author interpretations; separate theoretical propositions (under explicit model assumptions), empirical observations (within tested settings), and author-proposed mechanisms or engineering recommendations (`本文提出……` / `宜优先采用……`). An unreported capability or experiment is recorded as unreported, not as a
  proven absence.
- Use primary papers, official documentation, standards, or pinned source code for factual claims. Local notes can guide retrieval
  but are not audience-facing evidence.
- State missing facts explicitly or use the user's established placeholder convention. Never invent citations, results, experimental
  conditions, or polished-sounding technical details.
- Keep the smallest structure that performs the task. Do not add boilerplate sections, generic future work, broad risks, or a summary
  that merely repeats the preceding text.
- Review tasks leave files unchanged unless the user separately asks for edits. Rewriting tasks preserve the user's file format and
  citation commands.
- **Live-file and user-edit preservation (mandatory for edits)**: Before modifying any existing file: (1) re-read the live file on disk—never edit from memory or an earlier draft (when companion `.pptx`, legacy `.ppt`, rehearsal `.md`, or submission archives coexist, identify user edits via baseline SHA-256 hashes, modification times, and native relationship-bound slide-and-notes diffs—treating `ppt_to_md.py` output only as an auxiliary reading aid because it drops empty paragraphs, flattens explicit `<a:br/>` breaks, and maps read errors to empty strings, while recording unreadable **unmodified auxiliary** legacy binary `.ppt` notes under `未核验项` in portable/web environments, per `references/language.md` §1.6); (2) capture an immutable initial pre-task file snapshot inside a dedicated per-task temporary directory preserving each target's relative path (`mkdir -p`) or `<sha256-of-abs-path>_<basename>` without overwriting (`SNAP_DIR=$(mktemp -d /tmp/ars_pre_XXXXXX)`, asserting destination absence before copying and verifying the snapshot's SHA-256 matches the pre-edit file rather than relying on BSD `cp -n` exit status, so same-named files across directories and concurrent tasks never collide—or record the exact pre-task commit OID `INIT_OID=$(git rev-parse HEAD)` **only** for target files verified before editing to exist in `"$INIT_OID"` via `git cat-file -e "${INIT_OID}:<repo-rel-path>"` with raw on-disk bytes identical to `git cat-file blob "${INIT_OID}:<repo-rel-path>"`, checked per file; for any untracked, `.gitignore`d, dirty, or staged-modified target file, always save a collision-free `$SNAP_DIR` file copy before editing, and never rely on bare `git diff`; for binary `.pptx`/`.ppt` target edits, resolve `.pptx` slide order and slide parts from `ppt/presentation.xml` (`p:sldIdLst`) + `ppt/_rels/presentation.xml.rels` and bind each slide's speaker notes via the resolved slide part's `<slide_dir>/_rels/<slide_name>.rels` `notesSlide` relationship—never matching `slideN.xml` to `notesSlideN.xml` by filename number—or parse legacy `.ppt` OLE2 active `PersistPtrIncrementalBlock` directory records (`SlidePersistAtom` → `SlideContainer.SlideAtom.notesIdRef` [where `0` denotes no notes, and any non-zero reference must resolve via `NotesPersistAtom.notesId` / `persistIdRef` to `NotesContainer.NotesAtom.slideIdRef`, recording `extraction failed` if unresolved or forward/reverse mismatched]) directly, extracting pre-edit vs. post-edit per-slide canvas and raw speaker-notes text with typed records or reversibly escaped structural tokens that separate literal slide text from paragraph boundaries (`</a:p>` in `.pptx`, `0x0D` in `.ppt`, including empty paragraphs) and explicit intra-paragraph line breaks (`<a:br/>` in `.pptx`, `0x0B` in `.ppt`), together with total slide count, slide order/identifiers, per-slide canvas status `extracted` / `intentionally empty` / `extraction failed`, and per-slide notes status `no notesSlide relationship` / `notes body intentionally empty` / `extracted` / `extraction failed`—any `extraction failed` or unverified relationship mapping on the edited target file itself blocks verification rather than qualifying for `未核验项`); and (3) compare the live file against your prior draft to lock manual user edits. Use surgical span edits rather than full-file overwrites; flag factual, grammatical, or IME homophone defects in user text explicitly instead of silently overwriting them.
- **Chapter and speaker ownership**: When drafting or revising one body chapter or part of a multi-chapter report or team deck, identify what adjacent body chapters or speakers already own. State only the brief handoff interface (what is received or delivered) and omit re-explaining mechanisms, checks, or background owned elsewhere; when a downstream body chapter's argument, theorem, threshold evaluation, or architectural selection directly depends on conditions established earlier, a concise recap of those load-bearing conditions, baselines, assumptions, and established results is valid, while full derivations, control workflows, and per-item data tables remain in the owning chapter. Abstracts, main conclusion sections, and standalone synthesis tables or decision trees remain responsible for summarizing the report's core governing conditions without re-dumping full derivations, workflows, or per-benchmark tables.
- **Companion-view synchronization**: When revising a section of a multi-view document (such as a report with an abstract or summary table, or a rehearsal manual with cue cards, section headings, timings, and QA), synchronize every companion view affected by the mechanism, detail, or terminology change while preserving user-locked wording.

### 书面报告的标题与行文顺序

以下三项贯穿起草、改写与审查。任一处违反均判为 **需修**（`references/review.md` §8.2 第 3、5、7、8、11 项，正反例见 `references/examples.md` §17、§§40–47）。

1. **标题体例与页眉**。作者拟定的各级章、节及下级标题文字与对应动态章节页眉统一采用无结构分隔标点（禁用 `：`、`—`、`——`、`？`、`/`、`·`）的名词短语，并禁用“两类”“四类”等结构计数词；含连词或共用中心语的并列名词短语内部可使用顿号（如“数据集、基线与评价指标”），禁止无连词词串拼盘。章标题文字与对应动态页眉逐字一致（修改时联查 `\chapter`、`\chaptermark`、`\leftmark`）。固定模板页眉页脚信息、自动或手工编号前缀（“第一章”“1.1”“（1）”）、段首加粗主题句、正式作品或标准书名号，以及专有技术名称、通用技术缩写与标准复合技术名词内部的固有符号（如 `RISC-V`、`C++`、`GPT-4o`、`I/O`、`TCP/IP`、`编码器—解码器`）除外（`references/language.md` §7）。
2. **标题职责**。除“绪论/引言”“相关工作”“预备知识”“问题形式化”“研究方法”“理论分析”“实验”“实验设置”“结果与分析”“消融实验”“总结与讨论”“主要结论”“研究局限与展望”等通用结构标题外，章、节标题须界定研究对象与讨论范围；当上级章、节标题已点明全局研究对象，或全文总标题已唯一确立单一全局研究对象且当前小节位于通用结构标题之下、不存在跨对象切换歧义时，下级标题可直接命名局部模块、子问题或评测维度。问题对比与评估类标题（含末章）不得提前写入实证结论、未证比较胜负或优胜方案；方法、架构与系统设计类标题（`references/structure.md` §1.3）及形式推导/理论分析类标题可直接命名本节正式定义、构建或证明的模块、算法、数学对象、性质维度（如“均衡存在性与唯一性”“遗憾界下界与极小极大最优性”）或标准领域概念，禁用生造压缩词与罕见未展开缩写（`references/language.md` §7）。
3. **问题先行与直入核心**。摘要按 GB/T 7713.2—2022 §4.2.3 独立概述全文结论（技能默认展开体例为“研究问题、研究对象或研究目的［仅当比较基线缺口直接构成研究动机时交代既有基线缺口］→ 方法/模型 → 主结果/主定理 → 结论”：常规单段摘要紧凑连贯展开，无需强行拆段，禁止在研究问题或目的句前铺垫无关背景或在主结论前先罗列局部窄例；多问题或多维度的长篇报告/学位论文采用多段摘要时，首段交代研究问题、研究对象或研究目的［仅当既有基线缺口直接构成研究动机时交代该缺口］，后续各结果或综合段按核心维度或证据层级分段，在段首直给该段主论断或在单句交代该结果直接依赖的必要实验约束/形式前提后紧接给出；两类摘要均合并无信息增量的同向子效应）。问题驱动的综述与比较报告、各类报告的文献比较表分析列、基线对比原则及正文章节导言均按体裁交代待分析问题或形式/观测/设计前提，禁作目录预告，亦不得提前宣告未论证的跨节胜负、定理结论或后验经验阈值（原创实证、方法、理论推导或系统设计论文/报告可在引言/绪论末段简明概述核心贡献与主结果/主定理性质，仍禁目录式章节预告；无独立摘要的技术简报可在开篇给出核验结论）。小节与分析段开头按论证依赖直接点明核心区别或由紧邻证据支撑的局部判断（首句直陈，或在简明交代该判断直接依赖的必要实验约束、形式化定义或理论模型前提——含理论推导中的 1–2 句紧凑前提——后紧接点明），禁止以非必要的整段外围背景、文献编年或无关实现细节拖延主题（`需修`；核心判断已紧邻前置时的轻微语序润色为 `建议`）；陌生概念单次界定后再依赖（分类表、符号表与总览表可首次列出自明类别、方法与数据集名；论文内部选项/协议代号及中文已界定操作含义的表格/实验基线简称代号如“多数投票的无通信基线（表中记为 MV）”“（原论文记为 Vanilla）”、领域通用缩写、标准评价指标简称及已配任务/类别/机制说明或公认的基准、数据集、模型、方法、框架与系统专有标识免展开英文全称），论证限用已引入的方法与证据（`references/language.md` §3.2a、§3.4、§5.2，`references/structure.md` §2.2、§2.4、§4）。

## Procedure

### 1. Establish the task frame

Identify the deliverable, **target audience and discipline**, purpose, required sections, **adjacent chapter or speaker ownership** (when part of a multi-part report or team talk), source materials, citation convention, and requested operation.
Infer these from the supplied files before asking. Ask only about a missing fact that changes the result.

Distinguish the genres:

- research or course report: develops an argument from research questions and evidence;
- literature-comparison report: synthesizes papers along shared dimensions rather than concatenating summaries;
- technical or project report: connects requirements, design choices, implementation, and evaluation;
- expert-facing report: establishes requirements, mechanism-level gaps, technical contribution, and defensible validation;
- slides and speaker notes: apply their respective title, body, caption, and spoken-prose conventions.

### 2. Build the claim-evidence map

For new writing, restructuring, and evidence-related review, record mentally or in the requested working document:

- the claim being made;
- the source or derivation supporting it;
- the conditions, baseline, dataset, comparison, or assumption required by that claim;
- the strongest conclusion the evidence supports;
- what remains unknown or requires the author's judgment.

Do not turn style editing into fact expansion. If evidence is missing, mark the issue instead of filling it with plausible text.

### 3. Fix structure before sentences

For substantial work, check that each section has one function and each paragraph advances the report's argument. Use the appropriate
chain from `references/structure.md`. Remove repetition at its first redundant occurrence—including content already owned by adjacent chapters or co-speakers—then revise transitions.

Apply one main job per paragraph (`references/structure.md` §3): lead analytical sections and paragraphs directly with the core distinction, failure relation, or locally scoped claim promised by the heading and immediately supported by adjacent evidence, rather than chronological literature warm-ups or premature cross-section conclusions (`references/structure.md` §2.4, §3.1); failure pathology → design mechanism → causal resolution for architectural or protocol designs (avoiding unmotivated prescriptive mandates); and an umbrella factor list followed by parallel clauses in a dedicated paragraph when evaluating orthogonal applicability dimensions. In abstracts and main conclusion sections, consolidate sub-mechanisms by information increment—merging parallel variants that establish the same macro takeaway without adding a distinct applicability condition, evidence tier, counter-case, or limitation—rather than re-unpacking body-level derivations or score tables (`references/structure.md` §2.2, §2.9), keep framing sentences at the macro contribution level, and select keywords by top-level domain plus core mechanisms (`references/structure.md` §2.3).

Keep core substance ahead of peripheral details, matched to the page's or section's rhetorical role rather than a title word alone (`references/language.md` §1.6):
- When explaining a **project, engineering, or personal-experience page** (including an engineering integration or field-testing experience slide), follow `references/language.md` §1.6: bridge from the prior page → establish overall mission & personal end-to-end scope (varying goal phrasing) → group joint core actions under one explicit subject before their shared engineering effect, state primary functional mechanism before resource/quantitative benefit (preserving sole/primary quantitative results in formal prose), and follow with the headline deliverable → note a real difficulty only when present.
- When explaining a **research or in-progress method page** in speech, open with a plain umbrella concept before specialized mechanism names, present the bottleneck, mechanism design (naming actual model/physical carriers rather than diagram box labels), and any verifiable validation progress reported in the source, and optionally close complementary mechanisms with brief conceptual anchors (`完成“记忆”` / `完成“学习”`).
- When explaining a **technical choice** (algorithm, framework, controller), lead with what it is, why it fits the problem, and its advantage or trade-off rather than reciting peripheral preconditions or low-level operational steps.
- When explaining a **system-architecture integration or downstream-deliverable specification section/page**, lead with the core problem, architectural idea, and delivered artifact/interface rather than enumerating low-level components, table columns, or illustrative sample IDs.
- **External system-survey pages** and **academic-talk pages** retain their respective skeletons (system positioning → representative implementation → core focus; research problem / method → supporting evidence [formal proof/derivation, experimental measurements, or statistical estimates] → implication).
- Verify **cross-section and cross-slide technical mechanism consistency**: inspect neighboring slides' or sections' actual equations, control laws, and diagrams before wording stage handoffs—do not infer handoff mechanics from titles alone—and ensure prose descriptions and all companion views (headings, cue/summary tables, timings, QA) agree with them.

### 4. Revise language by genre

Apply `references/language.md` in this order:

1. grammatical and semantic correctness (subject-predicate and verb-object match without translationese `系统面对 + 内部组件/参数`, qualitative vs. numerical comparatives, mechanism-attribution vs. cost-benefit baseline comparisons, and concise parallel comparative objects per `references/language.md` §2.1 & §2.5, conceptual-layer alignment and shared-head coordination per §2.6, no dangling opening clauses with meta-subject switches, zero typos/missing characters/truncated words, valid premise-conclusion scope on causal connectives such as `因此`/`所以`/`从而`/`因而`/`由此可见` and single-axis polarity on `相反`/`反之` per §5.3);
2. honest methodological positioning, decisive premise and comparator retention with entailed-only qualifier cleanup (`references/language.md` §4.3, §4.5), strict inference scope (no individual-to-collective leaps or upgrading empirical instability into universal impossibility, §4.1), explicit separation of result provenance (author primary measurement or statistical estimate vs. source-reported observation vs. formal analytical derivation vs. author secondary numerical recomputation vs. interpretation) and conclusion tiers (theoretical propositions, empirical observations, and author engineering proposals, §4.4), and cross-section technical mechanism consistency (including companion-view sync);
3. terminology consistency, **audience-calibrated and non-bureaucratic domain vocabulary** (replacing unnecessary out-of-domain jargon or administrative legalese such as `分置决策主体`/`跨主体` with standard domain terms, glossing genuinely unfamiliar internal/cross-discipline terms while keeping load-bearing technical terms and never adding patronizing baby-talk glosses to self-explanatory domain terms), **zero AI-coined compressed four-character compounds or ad-hoc 2–4 character compressions** (including undefined or personified calques of English terms such as `同质成员`), and English concepts handled by the three tiers and **single-explanation rule** of `references/language.md` §3.2a (explaining each term at most once without duplicate `（……，即……）` restatements, and keeping concise parenthetical English anchors in abstracts when plain Chinese hides a formal mechanism);
4. paragraph coherence, core-first topic sentences, chapter/section openings free of TOC-roadmap previews, information-increment synthesis consolidation, and single-sentence information load (`references/language.md` §2.7, §§5.1–5.2, §6.1): each sentence carries one primary proposition without chaining multiple independent judgments or nested causal/methodological clauses that force backtracking, narrative mid-sentence parentheticals, or self-repeating compound enumeration lead-ins (`需修`);
5. register, natural speakability, rhythm, and concision. When splitting an overloaded sentence (`references/language.md` §2.7), split cleanly into complete sentences while retaining any baseline comparator or premise that governs comparison direction or applicability—never shorten by coining compressed labels (item 3) or blurring meaning (item 1).

Report prose normally uses complete declarative sentences. Report chapter and section headings and running heads must follow the noun-phrase rule above. Captions, table headers, and labels may use precise noun phrases.
Speaker notes and spoken scripts use **natural, speakable Chinese prose** optimized for immediate listener comprehension—follow `references/language.md` §1.6 and §2.6 as the single canonical rule set.

### 5. Mandatory verification gate (independent subagent audit)

Self-auditing text immediately after writing misses the author's own blind spots. **Trigger (unified complement predicate)**: run this gate before delivering **any drafted, rewritten, or substantively revised prose, outline, slide wording, speaker notes, or spoken script**—including any revision responding to a user correction regardless of length—**except** purely mechanical micro-fixes of `≤2` sentences within a single paragraph (isolated typo, punctuation, or single-word surface fixes that do not alter claims, conditions, comparators, numbers, citations, terminology, or logic, and were not triggered by a content or style correction). Even exempted mechanical micro-fixes must be checked against the initial mechanical diff (for on-disk edits) or against the initial original text (for inline text).

1. **Inspect deliverable text and generate readable initial-baseline diff (for existing-file edits)**: when modifying an existing file on disk (`edit to existing file`), re-read the final file and generate a byte-accurate readable raw text diff against the **initial pre-task baseline** (`diff -u <initial-pre-edit-snapshot> <live-file>`, or—only when that specific target file was verified before editing to exist in `<initial-commit-oid>` with identical initial raw bytes—raw `diff -u` between `git -C <repo> cat-file blob <initial-commit-oid>:<repo-rel-path>` and `<live-file>` so `.gitattributes` `text`/EOL working-tree normalization, `core.autocrlf`, custom diff drivers, and `textconv` filters never mask byte or line-ending changes, keeping `git --no-pager diff --no-ext-diff --no-textconv <initial-commit-oid> -- <live-file>` strictly as an optional auxiliary view rather than a substitute for the raw snapshot/blob `diff -u`; for binary `.pptx`/`.ppt` target files, resolve `.pptx` slide order/parts via `ppt/presentation.xml` (`p:sldIdLst`) + `ppt/_rels/presentation.xml.rels` and bind each slide's notes via the resolved slide part's `<slide_dir>/_rels/<slide_name>.rels` `notesSlide` target—or parse legacy `.ppt` OLE2 active `PersistPtrIncrementalBlock` directory records (`SlidePersistAtom` → `SlideContainer.SlideAtom.notesIdRef` [where `0` denotes no notes, and any non-zero reference must resolve via `NotesPersistAtom.notesId` / `persistIdRef` to `NotesContainer.NotesAtom.slideIdRef`, recording `extraction failed` if unresolved or forward/reverse mismatched]) directly, never relying solely on lossy `ppt_to_md.py` Markdown or filename-number pairing—and supply the `diff -u` of pre-edit vs. post-edit per-slide canvas and raw speaker-notes text using typed records or reversibly escaped structural tokens that separate literal slide text from paragraph ends (`</a:p>` in `.pptx`, `0x0D` in `.ppt`, including empty paragraphs) and explicit line breaks (`<a:br/>` in `.pptx`, `0x0B` in `.ppt`), together with total slide count, slide order/identifiers, per-slide canvas status `extracted` / `intentionally empty` / `extraction failed`, and per-slide notes status `no notesSlide relationship` / `notes body intentionally empty` / `extracted` / `extraction failed`—a `Binary files differ` notice, unverified `.rels`/OLE2 mapping, or any `extraction failed` status on the edited target file itself fails verification) to confirm every changed line across the entire target file was intended and zero user edits were reverted. Isolate the exact deliverable prose span (excluding non-deliverable replacement-location tables, editing instructions, or quoted defective counterexamples); whenever the task rewrites or polishes existing prose (across ALL operation types—including writing a polished passage from manuscript A into existing file B, saving as a `new file`, or delivering inline), keep a readable inline copy of the author's initial pre-rewrite original text—or bind any path/span reference to an immutable pre-task `$SNAP_DIR` snapshot (or verified `<initial-commit-oid>` blob) plus its initial SHA-256—paired with the rewrite until final `PASS` so concurrent edits to source A cannot shift the baseline; a target file's readable text diff substitutes for the pre-rewrite text **only** when that diff itself contains the complete original passage being rewritten, and cited background papers never substitute for the pre-rewrite text.
2. **Spawn an independent verifier subagent** via the runtime's native subagent/delegation tool following `references/review.md` §8 verbatim. Supply:
   - the deliverable text or target file(s), operation type (`new file` / `edit to existing file` / `replacement fragment` / `inline draft`), deliverable span exclusions, the mechanical initial-baseline vs. current-file diff (mandatory whenever `Operation type` is `edit to existing file`), and whether existing prose is being rewritten plus the readable inline pre-rewrite original text (or immutable snapshot/commit-blob-bound source path/span + initial SHA-256; mandatory whenever `Rewrites existing prose?` is `yes`, unless the supplied target-file diff already contains the complete rewritten source span);
   - the task frame (genre, target audience/discipline, adjacent chapter/speaker ownership, explicit user corrections/constraints, and any user manual edits detected on disk before editing);
   - grounding source materials (slides, equations, diagrams, or primary papers) required to verify technical mechanism consistency and evidence alignment.
3. **Enforce the fail-fast gate**:
   - The verifier must audit all 12 items in `references/review.md` §8.2 and end with `VERDICT: PASS` (zero `需修` defects) or `VERDICT: FAIL`.
   - On `FAIL` (or missing verdict): follow `references/review.md` §8.1 step 3—re-read the live file when editing on disk or inspect the current draft span for inline/replacement deliverables (retaining the **initial pre-task snapshot and initial pre-rewrite original text** as the fidelity baseline across all retry rounds; any per-round snapshot is only for incremental inspection), fix every `需修` item surgically without reverting user edits, and re-run complete independent verification against the initial baseline (up to **2 fix-and-reverify iterations after the initial verification pass**). On `PASS`, clean up any temporary `/tmp` snapshot(s) and explicitly surface any remaining `需本人判断` items and `未核验项`. Never deliver silently with unresolved `需修` findings.
4. **No-skip discipline and unavailable-delegation fallback**: Do not bypass the verifier under excuses such as "I already checked carefully", "it is only one slide", "the user wants a quick reply", or "this is already the second revision". Never invoke an external agent CLI via shell. Only when the runtime genuinely provides no native subagent/delegation tool, execute the exact same verification loop in `references/review.md` §§8.1–8.2 locally (only the executor changes): retain the initial pre-task file snapshot and initial pre-rewrite original text intact across rounds, run the full 12-point checklist in a dedicated cold-read pass over the final deliverable text (and initial-baseline diff when editing an existing file), fix every `需修` defect surgically without reverting user edits, **re-read the revised target file / draft span and re-run the complete 12-point checklist + initial-baseline diff audit on the post-fix deliverable until a verification pass returns zero `需修` defects** (up to **2 fix-and-reverify iterations after the initial verification pass**, removing temporary `/tmp` snapshots only after a zero-`需修` pass and surfacing any remaining `需本人判断` items and `未核验项`, or unresolved conflicts, rather than delivering silently), and explicitly disclose in the delivery note that native subagent delegation was unavailable.

For standalone review tasks, follow `references/review.md` §§1–7 and adjudicate defects against the canonical 12-item checklist in `references/review.md` §8.2. A style preference without a rule, semantic problem, or readability cost is
not reported as a defect.

## Revision behavior

Prefer the smallest rewrite that resolves the problem. Retain the author's argument and established terminology (terms standard in
the field or formally defined in the source; coined labels in a draft, including the author's own report, are expanded under
`references/language.md` §3.1). Rebuild a sentence
or paragraph only when local substitution cannot repair its logic.

When two corrections are defensible, choose the one that preserves more of the source. Present an alternative only when it changes
emphasis, interpretation, or scope in a way the author must decide.

Do not make prose sound more academic by adding nominalizations, stacked modifiers, fashionable terms, or stronger claims. Precision
and readability take priority over symmetry and display.

## Reference index

- `references/language.md`: detailed sentence, semantics, audience terminology, spoken-prose, register, connective, and concision rules.
- `references/structure.md`: report types, section functions, chapter ownership, paragraph models, evidence placement, and structural checks.
- `references/review.md`: review passes, severity, issue format, mechanism/consistency audit, and mandatory independent verifier protocol (§8).
- `references/examples.md`: before-and-after examples showing minimal, evidence-preserving revisions.

## Completion

A writing or rewriting task is complete when:
1. the requested prose is usable in its target format and unsupported content is marked rather than invented;
2. existing user-applied edits on disk have been preserved (verified by mechanical pre-edit vs. post-edit diff whenever editing an existing file) and companion views are synchronized;
3. all gated deliverables have passed the mandatory verification gate with a final post-revision pass returning `VERDICT: PASS` and zero `需修` defects against the initial baseline (with explicit disclosure when fallback local verification was used because the runtime lacks a native delegation tool).

A standalone review is complete when every reported issue has a location, textual evidence, rule basis, and minimal correction, with
author-judgment items separated from direct fixes.
