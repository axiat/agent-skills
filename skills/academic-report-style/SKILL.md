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

Read the sources needed for the current task before writing or reviewing. Relative paths in this skill resolve from this `SKILL.md`
file's directory; do not wait for a `SKILL_DIR` variable to be expanded.

1. `~/AI_SHARED_MEMORY.md`
   - Read `Minimal, Bounded, Dense Outputs` and `Formal declarative register`.
   - This is the canonical source for personal register, density, banned stock phrasing, and formal declarative prose.
2. `~/.agents/skills/ppt-master/workflows/expert-presentation.md` §§2–3 (expert-facing slide decks only, non-language scope)
   - Consult §§2–3 only when the task concerns BUAA expert-facing slide layout, native deck reuse, or reference page types (never for general wording or spoken-script rules). General Chinese slide-wording, canvas/spoken self-explaining, and spoken-script rules—including the three-paragraph external system-survey spoken skeleton—are owned canonically by `references/language.md` in this skill.

User-supplied assignment rules, venue guidelines, templates, terminology lists, and supervisor comments take precedence over this
skill's defaults. Facts and citations follow primary sources, not these style files. This skill extends the canonical sources above
with operational enforcement for reports and spoken scripts (audience-calibrated terminology, zero ad-hoc compressed coinages,
uncompressed spoken prose, cross-section mechanism consistency, user-edit preservation, and independent subagent verification).

## Task routing

| Request | Required local reading | Default deliverable |
|---|---|---|
| New report or section | `references/structure.md`, `references/language.md`, `references/review.md` (§8) | Source-grounded prose in the requested structure |
| Outline or restructuring | `references/structure.md`, `references/language.md` §§3.4, 7 | Section and paragraph plan with claim-evidence mapping |
| Rewrite or polish | `references/structure.md` §2.4 for report openings and overviews, `references/language.md`, `references/review.md` (§8); consult `references/examples.md` when useful | Minimally revised text (preserving user edits) plus only material unresolved issues |
| Language or style review | `references/review.md`, `references/language.md` | Located issues with rule basis and minimal corrections |
| Terminology consistency review | `references/review.md`, `references/language.md` | Canonical-term recommendations and every inconsistent location |
| Slide wording, speaker notes, or spoken script | `references/language.md`, `references/structure.md`, `references/review.md` | Speakable formal prose or wording review; do not enter a PPT production workflow |
| PPT design, re-layout, or export | None here | Route to `ppt-master` |

## Working contract

- Match the language of the source and request. Keep technical terms, citations, equations, and code in their original form unless
  a translation or terminology change is requested. When English technical concepts enter Chinese prose, follow the three tiers and single-explanation rule in
  `references/language.md` §3.2a (standard field term without personification; first-use `中文术语（English Term[，缩写]）` explained once in surrounding prose without redundant `，即……` double-glossing;
  self-explanatory abstract, titles, and captions), aligned with GB/T 7713.2—2022.
- Preserve facts, numbers, citation targets, claim strength, honest methodological positioning (`references/structure.md` §1.1, §2.2), the core premise that determines whether each claim holds, and—in empirical results sections, tables, and captions—full experimental controls; in abstracts and macro syntheses, strip stacked defensive pre-qualifiers, paragraph-redundant scope reminders, and double-retreat hedging (`references/language.md` §4.3, §4.5) without upgrading empirical instability into universal impossibility or leaping from individual-node properties to collective-voting extrema (`references/language.md` §4.1).
- Separate theoretical propositions (under explicit model assumptions), empirical observations (within tested settings), and author-proposed mechanisms or engineering recommendations (`本文提出……` / `宜优先采用……`), including in conclusion sections (`references/language.md` §4.4, `references/structure.md` §2.9). An unreported capability or experiment is recorded as unreported, not as a
  proven absence.
- Use primary papers, official documentation, standards, or pinned source code for factual claims. Local notes can guide retrieval
  but are not audience-facing evidence.
- State missing facts explicitly or use the user's established placeholder convention. Never invent citations, results, experimental
  conditions, or polished-sounding technical details.
- Keep the smallest structure that performs the task. Do not add boilerplate sections, generic future work, broad risks, or a summary
  that merely repeats the preceding text.
- Review tasks leave files unchanged unless the user separately asks for edits. Rewriting tasks preserve the user's file format and
  citation commands.
- **Live-file and user-edit preservation (mandatory for edits)**: Before modifying any existing file: (1) re-read the live file on disk—never edit from memory or an earlier draft (when companion `.pptx`, legacy `.ppt`, rehearsal `.md`, or submission archives coexist, identify user edits via baseline SHA-256 hashes, modification times, and `ppt_to_md.py` text/notes diffs per `references/language.md` §1.6); (2) capture a pre-edit snapshot (e.g., copy to `/tmp/` when untracked or dirty, or confirm a clean git working tree) so a mechanical `diff -u` exists after editing; and (3) compare the live file against your prior draft to lock manual user edits. Use surgical span edits rather than full-file overwrites; flag factual, grammatical, or IME homophone defects in user text explicitly instead of silently overwriting them.
- **Chapter and speaker ownership**: When drafting or revising one chapter or part of a multi-chapter report or team deck, identify what adjacent chapters or speakers already own. State only the brief handoff interface (what is received or delivered) and omit re-explaining mechanisms, checks, or background owned elsewhere.
- **Companion-view synchronization**: When revising a section of a multi-view document (such as a report with an abstract or summary table, or a rehearsal manual with cue cards, section headings, timings, and QA), synchronize every companion view affected by the mechanism, detail, or terminology change while preserving user-locked wording.

### 书面报告的标题与行文顺序

以下三项贯穿起草、改写与审查。任一处违反均判为 **需修**（`references/review.md` §8.2 第 3、5、7、8、11 项，正反例见 `references/examples.md` §17、§§40–47）。

1. **标题体例与页眉**。全篇各级章、节标题及页眉统一采用无标点名词短语。同级和跨章逐一检查，禁用冒号、一字线连接号、问号等标点和“两类”“四类”等结构计数词。章标题与对应页眉逐字一致，修改时联查 `\chapter`、`\chaptermark`、`\section` 和实际页眉。
2. **标题职责**。除“绪论”“总结与讨论”“主要结论”“研究局限与展望”等常规结构标题外，实质性章、节标题须保留核心研究对象并界定讨论范围。任何章、节标题（含末章）均不得写入具体实证结论、定理性质、优胜机制组合或未定义术语（`references/language.md` §7）。
3. **问题先行与直入核心**。仅摘要可按 GB/T 7713.2—2022 的独立自明要求提前概述全文结论（按研究问题或核心维度分段，段首直给主判据，合并同向子机理）。正文从第 1 章至末章按阅读顺序展开：研究问题在绪论开篇即简明点出并在问题节正式界定，删去自明修饰，禁止预设后文归纳的答案维度；绪论文献总览表与基线对比原则只交代实验设置、比较条件、待检验问题与分析维度，禁止提前给出胜负、数值结论或新机制；各章与各节导言保持紧凑（1–2 短段），可用具体任务矛盾或前文/总览表已引述的实证反差引出本章待解决的问题与判断依据，严禁作“本章首先……其次……最后……”“在……层面，需考察……”式的目录预告，亦不得提前宣判本章尚未论证的总体结论或引入后章机制；各节首句直答节题核心对象，禁止以编年式文献铺垫将核心观点拖至段末。正文首次引入术语时单次完成释义（先述现象/作用再命名，或承接问题语境点出协议/方法/指标名并在本句谓语或紧邻公式一次性界定），严禁在正文已解释后又在括注中重复“，即……”，完成首现定义后再引用和放置图表；举例和论证限用已引入的方法与证据（`references/language.md` §3.2a、§3.4，`references/structure.md` §2.2、§2.4、§4）。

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

Apply one main job per paragraph (`references/structure.md` §3): lead analytical sections and paragraphs directly with the core distinction, failure relation, or claim promised by the heading rather than chronological literature warm-ups (`references/structure.md` §2.4, §3.1); failure pathology → design mechanism → causal resolution for architectural or protocol designs (avoiding unmotivated prescriptive mandates); and an umbrella factor list followed by parallel clauses in a dedicated paragraph when evaluating orthogonal applicability dimensions. In abstracts and conclusion sections (`5.1 主要结论`), consolidate sub-mechanisms supporting the same macro takeaway into one synthesis statement rather than re-unpacking every sub-effect or body-level derivation (`references/structure.md` §2.2, §2.9), keep framing sentences at the macro contribution level, and select keywords by top-level domain plus core mechanisms (`references/structure.md` §2.3).

Keep core substance ahead of peripheral details, matched to page or section type (`references/language.md` §1.6):
- When explaining a **project, engineering, or personal-experience page**, follow `references/language.md` §1.6: bridge from the prior page → establish overall mission & personal end-to-end scope (varying goal phrasing) → group joint core actions under one explicit subject before their shared engineering effect, state primary functional mechanism before resource/quantitative benefit (preserving sole/primary quantitative results in formal prose), and follow with the headline deliverable → note a real difficulty only when present.
- When explaining a **research or in-progress method page** in speech, open with a plain umbrella concept before specialized mechanism names, name actual model/physical carriers rather than diagram box labels, and optionally close complementary mechanisms with brief conceptual anchors (`完成“记忆”` / `完成“学习”`).
- When explaining a **technical choice** (algorithm, framework, controller), lead with what it is, why it fits the problem, and its advantage or trade-off rather than reciting peripheral preconditions or low-level operational steps.
- When explaining a **system integration or deliverable section/page**, lead with the core problem, architectural idea, and delivered artifact rather than enumerating low-level components, table columns, or illustrative sample IDs.
- **External system-survey pages** and **academic-talk pages** retain their respective skeletons (system positioning → representative implementation → core focus; research problem / method → evidence → implication).
- Verify **cross-section and cross-slide technical mechanism consistency**: inspect neighboring slides' or sections' actual equations, control laws, and diagrams before wording stage handoffs—do not infer handoff mechanics from titles alone—and ensure prose descriptions and all companion views (headings, cue/summary tables, timings, QA) agree with them.

### 4. Revise language by genre

Apply `references/language.md` in this order:

1. grammatical and semantic correctness (subject-predicate and verb-object match without translationese `系统面对 + 内部组件/参数`, qualitative vs. numerical comparatives and concise parallel comparative objects per `references/language.md` §2.1 & §2.5, conceptual-layer alignment and shared-head coordination per §2.6, no dangling opening clauses with meta-subject switches, zero typos/missing characters/truncated words, valid premise-conclusion scope on causal connectives such as `因此`/`所以`/`从而`/`因而`/`由此可见` and single-axis polarity on `相反`/`反之` per §5.3);
2. honest methodological positioning, core-premise retention without stacked defensive pre-qualifiers or double-retreat hedging (`references/language.md` §4.3, §4.5), strict inference scope (no individual-to-collective leaps or upgrading empirical instability into universal impossibility, §4.1), explicit separation of theoretical theorems, empirical observations, and author engineering proposals in conclusions (§4.4), and cross-section technical mechanism consistency (including companion-view sync);
3. terminology consistency, **audience-calibrated and non-bureaucratic domain vocabulary** (replacing unnecessary out-of-domain jargon or administrative legalese such as `分置决策主体`/`跨主体` with standard domain terms, glossing genuinely unfamiliar internal/cross-discipline terms while keeping load-bearing technical terms and never adding patronizing baby-talk glosses to self-explanatory domain terms), **zero AI-coined compressed four-character compounds or ad-hoc 2–4 character compressions** (including undefined or personified calques of English terms such as `同质成员`), and English concepts handled by the three tiers and **single-explanation rule** of `references/language.md` §3.2a (explaining each term at most once in prose without redundant `（……，即……）` parenthetical restatements, and keeping concise parenthetical English anchors in abstracts when plain Chinese hides a formal mechanism);
4. paragraph coherence, core-first topic sentences, chapter/section openings free of TOC-roadmap previews, macro-synthesis consolidation, and single-sentence information load (`references/language.md` §2.7, §§5.1–5.2, §6.1): each sentence carries one core proposition without stacking ≥4 analytical dimensions (condition + mechanism + rationale + comparator + outcome), multi-clause narrative mid-sentence parentheticals, or compound multi-mechanism enumeration topic sentences (`需修`);
5. register, natural speakability, rhythm, and concision. When splitting an overloaded sentence (`references/language.md` §2.7), split cleanly into complete sentences or drop context-redundant/subordinate details—never shorten by coining compressed labels (item 3) or blurring meaning (item 1).

Report prose normally uses complete declarative sentences. Report chapter and section headings and running heads must follow the noun-phrase rule above. Captions, table headers, and labels may use precise noun phrases.
Speaker notes and spoken scripts use **natural, speakable Chinese prose** optimized for immediate listener comprehension—follow `references/language.md` §1.6 and §2.6 as the single canonical rule set.

### 5. Mandatory verification gate (independent subagent audit)

Self-auditing text immediately after writing misses the author's own blind spots. **Trigger (observable predicate)**: run this gate before delivering ANY of:
- a new draft, section, speaker notes, or spoken script;
- an edit touching ≥1 full paragraph, ≥1 slide/section, or >2 sentences;
- **any revision made in response to a user correction** (regardless of edit size).

Only isolated typo, punctuation, or single-word fixes of ≤2 sentences within one paragraph—not triggered by a content or style correction—may omit subagent delegation, and they still require pre-edit re-read and post-edit diff inspection.

1. **Re-read and diff the final on-disk file(s)**: re-read the final file on disk and generate the actual mechanical diff (`diff -u <pre-edit-snapshot> <live-file>`, or `git diff` if the working tree was clean before editing) to confirm every changed line was intended and zero user edits were reverted.
2. **Spawn an independent verifier subagent** via the runtime's native subagent/delegation tool following `references/review.md` §8 verbatim. Supply:
   - the final on-disk deliverable and the mechanical pre-edit vs. post-edit diff (for edits);
   - the task frame (genre, target audience/discipline, adjacent chapter/speaker ownership, explicit user corrections/constraints, and any user manual edits detected on disk before editing);
   - grounding source materials (slides, equations, diagrams, or primary papers) required to verify technical mechanism consistency and evidence alignment.
3. **Enforce the fail-fast gate**:
   - The verifier must audit all 12 items in `references/review.md` §8.2 and end with `VERDICT: PASS` (zero `需修` defects) or `VERDICT: FAIL`.
   - On `FAIL` (or missing verdict): re-read the live file on disk, capture a fresh pre-edit snapshot, fix every `需修` item surgically without reverting user edits, and re-run independent verification (up to 2 rounds). Clean up any temporary `/tmp` snapshot after `PASS`. Never deliver silently with unresolved `需修` findings; surface any remaining `需本人判断` items explicitly.
4. **No-skip discipline and unavailable-delegation fallback**: Do not bypass the verifier under excuses such as "I already checked carefully", "it is only one slide", "the user wants a quick reply", or "this is already the second revision". Never invoke an external agent CLI via shell. Only when the runtime genuinely provides no native subagent/delegation tool, run the exact 12-point checklist in `references/review.md` §8.2 as a dedicated cold-read pass over the final disk file and diff, fix all `需修` defects, and explicitly disclose in the delivery note that independent subagent delegation was unavailable.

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

| File | Contents |
|---|---|
| `references/language.md` | Detailed sentence, semantics, audience terminology, spoken-prose, register, connective, and concision rules |
| `references/structure.md` | Report types, section functions, chapter ownership, paragraph models, evidence placement, and structural checks |
| `references/review.md` | Review passes, severity, issue format, mechanism/consistency audit, and mandatory independent verifier protocol (§8) |
| `references/examples.md` | Before-and-after examples showing minimal, evidence-preserving revisions |

## Completion

A writing or rewriting task is complete when:
1. the requested prose is usable in its target format and unsupported content is marked rather than invented;
2. existing user-applied edits on disk have been preserved (verified by mechanical pre-edit vs. post-edit diff) and companion views are synchronized;
3. all gated deliverables have passed the mandatory independent verifier gate (`VERDICT: PASS` with zero `需修` defects, or explicit disclosure of fallback self-verification when the runtime has no native delegation tool).

A standalone review is complete when every reported issue has a location, textual evidence, rule basis, and minimal correction, with
author-judgment items separated from direct fixes.
