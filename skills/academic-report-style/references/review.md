# Academic-report language and structure review

Use §§1–7 for standalone report-only review (leaving the source unchanged unless the user separately requests revisions). Use §8 as the mandatory post-edit independent verification gate for writing and rewriting tasks.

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

Confirm the required deliverable, **target audience and discipline**, argument, section structure, **adjacent chapter or speaker ownership** (for multi-part reports or team decks), and citation convention. Distinguish formal written report prose from slides, speaker notes, and spoken scripts. Do not apply sentence rules for body prose to titles or labels, and do not apply slide-bullet compression to spoken scripts.

### Pass 2: Macro structure

Check:

- research question or purpose;
- section functions, order, and **chapter/speaker ownership** (flag repetition of checks or mechanisms owned by adjacent chapters or co-speakers);
- **page-type skeleton, single-topic focus, and core-first substance**: verify that each slide stays focused on its single page topic and follows its page-type skeleton (`references/language.md` §1.6, §5.4)—foregrounding mission & scope, grouped joint actions before shared effect (and primary mechanism before resource/quantitative benefit), and headline deliverables on project/experience pages; umbrella concept and model/physical carrier on research pages; core rationale on technical-choice pages; core problem and delivered artifact on deliverable pages; and established skeletons on system-survey and academic-talk pages—rather than activity logs, peripheral preconditions, uncontextualized fault triggers, long entity/component inventories, low-level tooling details, table-column recitations, or sample IDs;
- prior-work synthesis versus list-like summaries;
- requirement and gap derivation;
- method or analytical framework;
- separation of evidence, interpretation, and recommendation;
- conclusion strength and repetition.

Report structural issues before sentence-level preferences.

### Pass 3: Evidence-wording alignment

For each consequential claim, check:

- source or derivation is identifiable;
- claim names the system or population to which it applies;
- baseline, task, metric, budget, and comparison objects align;
- observation, recomputation, inference, and proposal are distinct;
- “unreported” is not rewritten as “absent” without evidence;
- degree words match the evidence;
- one example is not presented as a general rule;
- necessary limitations and applicability conditions remain.

A style review identifies mismatches from the provided material. It does not claim to have independently verified external facts unless
that verification was explicitly requested and performed.

### Pass 4: Paragraph and sentence language

Inspect:

- subject-predicate-object relations, shared-head coordination collocations (`A 和 B + 中心语`, `references/language.md` §2.6), required noun heads, typos, missing characters, and truncated words (`错别字/漏字/截断词`);
- silent subject switches and **dangling temporal/conditional opening clauses with meta-subject switches** (e.g., “……之后，这一部分主要说明……”);
- pronoun referents;
- modifier scope;
- comparison alignment;
- **premise-conclusion scope on causal connectives** (`因此`/`所以`/`从而`/`因而`/`故`/`由此可见` — verify the premise entails every component in the conclusion);
- **AI-coined compressed four-character compounds and ad-hoc 2–4 character compressed terms** (always `需修`), including compressions introduced while shortening sentences and undefined or personified calques of English terms (`同质成员`, `少数派`; `references/language.md` §3.1, §3.2a);
- **English concepts by the three tiers of `references/language.md` §3.2a**: ordinary objects use the field's standard word (`智能体`, not `成员`); reused core terms carry the first-use body anchor `**中文术语**（English Term，缩写，即……）`; abstract, titles, and figure/table captions are self-explanatory without bare non-common terms or abbreviations;
- **sentence length as a soft preference** (`references/language.md` §2.7): report a written sentence of roughly five or more clauses as `建议` only when it splits cleanly; never propose a shortening that compresses wording or blurs meaning;
- technical verbs and, for speaker notes / spoken scripts, **natural speakable Chinese distinct from slide shorthand** (`references/language.md` §1.6);
- ordinary Chinese semantics, translation fidelity, **audience-calibrated terminology**, and **canvas/spoken self-explaining** (flag unnecessary out-of-domain jargon, context-free internal terms such as “三阶段”“四方链路”“自愈”, label-to-body logical mismatches, same-word different-sense collisions, and low-level tooling trivia such as `JsonLogic` / `FAT/Mirror`);
- paragraph topic sentences and one-job coherence;
- contrastive and additive connectives;
- redundancy, filler, canned contrasts, decorative jargon, and self-navigation.

### Pass 5: Cross-document terminology and mechanism consistency

Maintain a list of:

- concept names and variants;
- abbreviations and first-use definitions (first-use anchor in the body and, independently, first-use explanation in the abstract; `references/language.md` §3.2a);
- system, model, dataset, metric, and baseline names;
- section, figure, table, equation, and citation references;
- **cross-section and cross-slide technical mechanism and handoff consistency**: verify that prose describing how modules interact or hand off control agrees with equations, control laws, data flows, frequencies, and diagrams across neighboring sections or slides (for example, if Slide B's equation adds a force correction $\Delta x$ onto the nominal trajectory, Slide A must not state an incompatible exclusive control handover);
- **companion-view synchronization**: verify that abstracts, summary/cue tables, section headings, word/time totals, and QA entries match the revised body/spoken text without stale mechanisms, dropped details, or outdated jargon;
- recurring claims and limitations;
- terminology shared by report, slides, and speaker notes.

Report every affected location when a canonical term is already clear. Ask for an author decision when variants may denote different
concepts. Flag technical mechanism contradictions and companion-view contradictions as `需修`.

### Pass 6: Revision and edit-preservation audit

For every proposed replacement or completed file edit, verify that it:

- resolves the stated problem;
- introduces no new fact;
- preserves numbers, citation targets, and claim strength;
- **preserves all user-applied manual edits** on disk (verify against the mechanical pre-edit vs. post-edit `diff -u` captured from the pre-edit snapshot taken before editing; never silently revert user wording, headings, or terminology choices);
- does not replace a precise technical term with a vaguer one;
- does not remove a necessary condition or limitation;
- fits the genre and audience of the location;
- is no longer than necessary.

## 3. Severity and decision status

Use these categories:

| Category | Meaning |
|---|---|
| 需修 | Undefined or personified calque of an English term (`同质成员`, `少数派`, `其余 $n-1$ 人`), a reused core foreign term lacking its first-use anchor, a bare non-common abbreviation in the abstract, title, or a caption (`references/language.md` §3.2a), or a compression introduced while shortening a sentence (§2.7); grammar, surface accuracy, or semantics are wrong (subject-predicate mismatch including activity/action nouns like `*现场自动驾驶完成了实车验证` or `*gdb-stub 适配支持了……`, broken shared-head coordination collocation `*刹车油和充电故障` or missing required noun heads per `references/language.md` §2.6, dropped new subject after existential `有`, dangling opening clause + meta-subject switch, typos/missing characters/truncated words); invalid causal connective (`因此`/`所以`/`从而`/`因而`/`由此可见`) whose conclusion exceeds its premise; cross-section/slide mechanism contradiction or companion-view contradiction; evidence-wording mismatch, unsupported factual expansion, local-path citation in audience-facing prose, or lost necessary condition; **AI-coined compressed four-character compounds or unnatural ad-hoc 2–4 character compressions** (e.g., “多外形抓取”“精密贴合”“柔顺调姿”“热测”“精停”“测后”“留档剔除” — do NOT misflag established engineering multi-noun phrases like `整机部署联调`/`端侧推理优化` or brief upfront workflow-stage scope overviews before `这一整套流程`); **severe spoken-prose, scope, or format defects in speaker notes / spoken scripts** (`references/language.md` §1.6: replacing action sentences with telegraphic `、` verb stacks, failing the read-aloud check, reducing technical resource mechanisms or source-backed sole quantitative results to casual slang like `省内存`, conflating indoor bench testing into `实车验证`, stiff written contractions `无`/`至`/`亟需` or `V2 重构`, `｜` masking cold cuts, exam-answer labels like “对照岗位要求……”, “之所以……是因为……走出实验室演示” slogans, chronological “一方面……另一方面……”, fabricated sequential “先……再……” on parallel work, unexpanded workflow shorthand or low-level format/protocol tokens impeding auditory comprehension while retaining `DAG`/`gdb-stub`/`IMU`/`GNSS`/`RISC-V`/`ARM`/`IJCAI`, evaluative labels like “顶会” or self-deprecating “合作发表”, bare declarative statements presenting future plans as accomplished facts without prospective markers `计划`/`将`/`会……进一步……`/`打算`, misleading full-time single-project framing, slide-layout walkthroughs like “第一行是……”“标红部分……” in speaker notes—concise spoken section signposts like “首先介绍……”“下面介绍……”“下面汇报……”“下面依次介绍……” are valid in speaker notes per `language.md` §1.5—or non-plain-text markers `｜`/`/`/`**`/`[过渡]` left in embedded notes / TTS scripts); **page-type skeleton, focus, self-explaining, or adjacent-chapter overlap defects** (`language.md` §1.6, §3, §6.1); **dense unglossed out-of-domain jargon or violation of an explicit user terminology constraint**; **banned stock meta-labels (`边界`/`不做什么`/`一句话`), decorative jargon (`赋能`/`闭环`/`抓手`), or meta-openings in written reports / slide canvases** (`language.md` §1.5); or **silent reversion of user-applied manual edits** |
| 建议 | Meaning is recoverable and factually/mechanically sound, no severe or explicit user rule is broken, but expression is unnecessarily verbose (a written sentence of roughly five or more clauses that splits cleanly without compression per `references/language.md` §2.7, premature cover scope breakdowns unpacked later, redundant colloquial glosses on self-explanatory domain terms, or reading all 4 overview cards aloud instead of sampling with `等`), mildly repetitive (echoing words from the adjacent sentence), sequentially or stylistically suboptimal when grammatically intact (unbridged cross-slide transitions, placing resource/quantitative side-benefit before primary mechanism, placing shared effect between joint actions instead of after them, or using `借助` instead of `使用`/`采用` on self-coded data structures/algorithms in spoken engineering prose—do NOT flag established mathematical collocations like `借助李雅普诺夫函数` in written academic prose), mildly colloquial, or uses an isolated replaceable out-of-domain term without comprehension loss |
| 需本人判断 | The correction changes emphasis, interpretation, scope, terminology definition, or claim strength and requires the author's decision |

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

### Structure

- The purpose, audience discipline, and chapter/speaker ownership are clear.
- Each section has a distinct function without duplicating mechanisms or checks owned by adjacent chapters or co-speakers.
- Each slide stays focused on its single topic and follows its page-type skeleton (bridge → overall mission & end-to-end scope with varied goal phrasing → core actions + engineering effect + headline deliverable → real difficulty only if present on project/experience pages; plain umbrella concept → bottleneck → mechanism & model/physical carrier on research pages; core rationale on technical-choice pages; core problem and artifact on deliverable pages; established skeletons on system-survey and academic-talk pages) rather than activity logs, peripheral preconditions, uncontextualized fault triggers, long entity/component lists, low-level tooling, or field/ID recitations.
- Paragraphs advance one argument rather than collecting loosely related facts.
- Related work is synthesized along shared dimensions.
- Conclusions answer the stated question without adding new claims.

### Grammar and semantics

- Every subject can perform its predicate; shared-head coordination collocations and required noun heads hold (`references/language.md` §2.6); zero typos, missing characters, or truncated words remain.
- No hidden subject switch, dangling temporal/conditional opening clause with meta-subject switch, or ambiguous pronoun remains.
- Causal connectives (`因此`/`所以`/`从而`/`因而`/`由此可见`) satisfy premise-conclusion scope coverage.
- Comparisons use aligned objects and conditions.
- Modifiers and qualifiers have clear scope.
- Chinese word choice is ordinary, precise, source-faithful, self-explaining (no context-free internal terms, aligned label-to-body logic, no same-word different-sense collisions), and calibrated to the target audience (no unnecessary out-of-domain jargon or low-level tooling trivia).
- Zero AI-coined compressed four-character compounds or unnatural ad-hoc 2–4 character compressions remain, including undefined or personified calques of English terms and compressions introduced while shortening sentences.
- English concepts follow the three tiers of `references/language.md` §3.2a; abstract, titles, and figure/table captions are self-explanatory.
- Sentence-length edits only split cleanly or delete default/repeated qualifiers (`references/language.md` §2.7).

### Register

- Body prose uses complete declarative sentences where needed.
- Speaker notes and spoken scripts pass a read-aloud check in natural spoken Chinese distinct from slide shorthand (`references/language.md` §1.6, §2.6).
- Technical verbs replace colloquial operations.
- Specific gaps replace stance words.
- No decorative jargon, social-media cadence, canned antithesis, or empty rhetorical pivots remain.
- No unnecessary navigation or document self-reference remains.

### Evidence

- Claims and citations correspond.
- Claim strength matches the source.
- Observations, recomputations, interpretations, and proposals are distinguishable.
- Unreported evidence is handled accurately.
- Necessary limitations remain.

### Consistency

- One concept uses one name unless a distinction is defined, and one name does not shift across different senses or layers on the same page or across the deck.
- Abbreviations and symbols are defined and stable in written text, and spoken scripts apply the two-step calibration (`references/language.md` §1.6)—leaving secondary stack/format/protocol tokens on the canvas, expanding workflow shorthand into Chinese full names (`CI` → `持续集成平台`), and retaining foundational CS/systems/robotics identifiers (`DAG`, `gdb-stub`, `IMU/GNSS`, `RISC-V`, `ARM`) alongside established proper names (`IJCAI`).
- Report, figures, tables, slides, and notes use compatible terminology.
- Cross-section and cross-slide technical mechanisms and stage handoffs agree with equations, control laws, and diagrams, and companion views (headings, summary/cue tables, timings, QA) are synchronized.
- Repeated limitations use consistent wording unless their scope differs.
- When editing an existing file, user-applied manual edits on disk are preserved (verified by mechanical `diff -u` against the pre-edit snapshot).

### Output

- Every issue has textual evidence and a precise location.
- Every direct correction is minimal and usable.
- Author-judgment items are separated from direct fixes.
- The review states any files, pages, notes, or evidence that could not be inspected.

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

## 10-Point Fail-Fast Checklist
Inspect every paragraph, slide/section entry, heading, summary/cue table, QA entry, and sentence against ALL 10 items:
1. Grammar, subject-predicate, collocation & surface accuracy: verify every subject can perform its predicate (reject activity/action nouns as subjects of agentive predicates, e.g., `*现场自动驾驶完成了实车验证` or `*gdb-stub 适配支持了……`); verify shared-head coordination collocations (`A 和 B + 中心语`, e.g., `*刹车油和充电故障` → `刹车油泄漏和充电故障`) and required noun heads (`references/language.md` §2.6); catch silent subject switches (including dropped new subjects after existential `有`), dangling opening clauses jumping to a meta-subject (e.g., “……之后，这一部分主要说明……”); catch ambiguous pronouns and typos/missing characters/truncated words. Flag any defect as `需修`.
2. Causal connective scope (`因此`/`所以`/`从而`/`因而`/`故`/`由此可见`): verify the premise entails every component of the conclusion; flag any scope leap (e.g., premise covers 3 algorithmic tasks while conclusion derives 4 layers including OS & hardware) as `需修`.
3. AI-coined four-character compounds, ad-hoc 2–4 character compressions & English-term handling: flag non-standard invented compressed coinages (e.g., “多外形抓取”“精密贴合”“柔顺调姿”“热测”“精停”“测后”“留档剔除”) as `需修` (do NOT misflag established engineering multi-noun terms such as `整机部署联调`/`端侧推理优化` or brief upfront workflow-stage scope overviews before `这一整套流程`). Inspect the diff for compressions introduced while shortening sentences (`language.md` §2.7) and flag them as `需修`. Flag coined labels carried over from a source draft or from inside its figures as `需修` even when the author's own report uses them (`language.md` §3.1: a draft is not a terminology authority). Apply the three tiers of `language.md` §3.2a: flag personified or undefined calques of English terms (`同质成员`, `同伴`, `少数派`, `其余 $n-1$ 人`, `点名`), a reused core foreign term without its first-use body anchor `**中文术语**（English Term，缩写，即……）`, and bare non-common terms or abbreviations in the abstract, titles, or figure/table captions as `需修`. A long written sentence that splits cleanly is `建议` only; never `需修`.
4. Spoken-prose naturalness, transitions & format (for speaker notes / spoken scripts, `references/language.md` §1.6): flag as `需修` replacing action sentences with telegraphic `、` verb stacks; reducing technical resource mechanisms or source-backed sole quantitative results to casual slang (`省内存`); conflating bench testing into `实车验证`; stiff written contractions (`无`→`没有`, `至`→`到`, `亟需`→`很需要/迫切需要`), unsplit long pre-nominal modifiers, or `V2 重构`; unexpanded workflow shorthand (`CI`→`持续集成平台`) or low-level format/protocol tokens (`ELF`/`RSP`/`TensorRT`) left in capability-level speech while retaining `DAG`, `gdb-stub`, `IMU/GNSS`, `RISC-V`, `ARM`, `IJCAI`; `｜` masking cold cuts, “对照岗位要求……” exam-answer labels, “之所以……是因为……走出实验室演示” slogans, chronological “一方面……另一方面……”, or fabricated “先……再……” on parallel work; bare declarative future plans lacking prospective markers (`计划`/`将`/`会……进一步……`/`打算`); evaluative labels (“顶会”), self-deprecating qualifiers (“合作发表”), or misleading full-time single-project framing; and non-plain-text markers (`｜`, `/`, `**`, `[过渡]`) left in embedded speaker notes / TTS scripts. Note: concise macro-section signposts (`下面汇报……`, `首先介绍……`, `下面介绍……`, `下面依次介绍……`) ARE valid in speaker notes (`language.md` §1.5); flag recoverable verbosity or ordering preferences (premature cover scope breakdowns, redundant colloquial glosses on self-explanatory domain terms, reading all 4 overview cards instead of sampling with `等`, echoing adjacent-sentence words, unbridged transitions, side-benefit before primary mechanism, shared effect between joint actions, or using `借助` instead of `使用`/`采用` on self-coded data structures/algorithms in spoken engineering prose—never in written mathematical prose like `借助李雅普诺夫函数`) as `建议`.
5. Page-type skeleton, single-topic focus & core-first substance (`references/language.md` §1.6, §5.4): verify each slide stays focused on its single page topic and follows its page-type skeleton. On slides, flag a main title that lists representative content words or joins the page's panels into “A 与 B” instead of naming the page's scope, and a subtitle bar that restacks method names instead of condensing the content or stating how the page unfolds (`language.md` §7), as `需修`. Flag chronological activity dumps lacking an upfront mission, reciting low-level rule mechanics or uncontextualized fault triggers instead of engineering effect, pointing to internal diagram box labels in speech, peripheral preconditions, long entity/module inventories (4–5 names in a row), low-level implementation tooling (`JsonLogic`, `FAT/Mirror`), table-field/sample-ID recitations, or off-topic material mixed onto the slide as `需修` (flag grammatically intact suboptimal ordering of joint actions vs. effect or benefit vs. mechanism as `建议`).
6. Adjacent-chapter / co-speaker ownership: flag repetition of checks, constraints, or mechanisms owned by an identified adjacent chapter or co-speaker (keep only the brief handoff interface) as `需修`.
7. Audience-calibrated terminology & canvas/spoken self-explaining: flag as `需修` any violation of an explicit user terminology constraint, context-free internal terms thrown in without explanation (“三阶段”“四方链路”“自愈”), research questions, early titles, or labels that use an answer, method name, or task form presented only later (`language.md` §3.4), label-to-body logical mismatches, same-word different-sense collisions on the same page or across the deck, or dense/unglossed out-of-domain jargon impeding comprehension for the stated audience (flag an isolated replaceable term with no comprehension loss as `建议`).
8. Cross-section / cross-slide mechanism consistency & companion-view sync: compare prose across sections/slides against grounding equations, control laws, frequencies, and diagrams, AND check companion views in the same file (headings, cue/summary tables, timings, QA) against the revised body/spoken text; flag any contradiction or stale mismatch as `需修`.
9. Evidence fidelity & banned register: flag unsupported factual expansion, claim-evidence mismatch, change verbs (`由 x 升至 y`) applied to scores of different systems (`language.md` §2.5), local-path/private-note citations in audience-facing prose, banned stock labels (“边界”“不做什么”“一句话”), decorative buzzwords (“赋能”“闭环”“抓手”“心智模型”“第一性原理”), meta-openings (“本节先讲……”“下面介绍……”) in **written reports or slide canvases** (`language.md` §1.5), or **slide-layout walkthroughs** (“第一行是……”“左侧卡片是……”“标红部分……”) in speaker notes as `需修` (do NOT flag brief spoken section signposts in speaker notes); flag mild verbosity, stance words, or minor stylistic unevenness as `建议`.
10. User-edit preservation (for edits to existing files): inspect the mechanical pre-edit vs. post-edit diff line by line; flag any unintended modification outside the requested scope or silent reversion of a user's manual wording, heading, or terminology edit as `需修`.

## Output Format
List findings grouped strictly under `## 需修`, `## 建议`, `## 需本人判断`, and `## 未核验项` (omit empty sections).
For each defect provide:
- 位置（文件/行号或页码）
- 原文（精确摘录）
- 问题与违反条款（对应 1–10 项）
- 最小修改建议

End with a single final line containing EXACTLY one of:
VERDICT: PASS
VERDICT: FAIL

Output `VERDICT: PASS` ONLY when zero `需修` defects remain.
```
