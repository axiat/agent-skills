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
- **core-first substance**: verify that technical-choice pages/sections lead with what the method is, why it fits, and its advantage/trade-off, and that system/deliverable pages lead with the core problem, architectural idea, and delivered artifact rather than burying the point under peripheral preconditions, component inventories, table-column recitations, or illustrative sample IDs;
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

- subject-predicate-object relations, typos, missing characters, and truncated words (`错别字/漏字/截断词`);
- silent subject switches and **dangling temporal/conditional opening clauses with meta-subject switches** (e.g., “……之后，这一部分主要说明……”);
- pronoun referents;
- modifier scope;
- comparison alignment;
- **premise-conclusion scope on causal connectives** (`因此`/`所以`/`从而`/`因而`/`故`/`由此可见` — verify the premise entails every component in the conclusion);
- **AI-coined compressed four-character compounds and ad-hoc 2–4 character compressed terms** (always `需修`);
- technical verbs and, for speaker notes / spoken scripts, **natural speakable syntax** (read-aloud check; uncompressed verbs; no telegraphic `、` stacking of abbreviated actions and no empty light verbs wrapping compressed phrases);
- ordinary Chinese semantics, translation fidelity, and **audience-calibrated terminology** (flag unnecessary out-of-domain jargon);
- paragraph topic sentences and one-job coherence;
- contrastive and additive connectives;
- redundancy, filler, canned contrasts, decorative jargon, and self-navigation.

### Pass 5: Cross-document terminology and mechanism consistency

Maintain a list of:

- concept names and variants;
- abbreviations and first-use definitions;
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
| 需修 | Grammar, surface accuracy, or semantics are wrong (subject-predicate mismatch, dangling opening clause + meta-subject switch, typos/missing characters/truncated words); invalid causal connective (`因此`/`所以`/`从而`/`因而`/`由此可见`) whose conclusion scope exceeds its premise; cross-section or cross-slide technical mechanism contradiction (prose contradicting an equation or diagram) or intra-document companion-view contradiction (cue table, heading, timing, or QA contradicting revised body/spoken text); evidence-wording mismatch, unsupported factual expansion, local-path citation in audience-facing prose, or lost necessary condition; **AI-coined compressed four-character compounds or unnatural ad-hoc 2–4 character compressions** (e.g., “多外形抓取”“精密贴合”“柔顺调姿”“热测”“精停”“测后” — always a severe violation, never downgraded to `建议`); **telegraphic verb compression in spoken scripts / speaker notes** (`、` action stacking, light-verb + compressed-phrase chains, or failing the read-aloud check); **core point buried under peripheral steps, component lists, or table-field/ID recitations**; **repeating mechanisms, checks, or constraints owned by an identified adjacent chapter or co-speaker**; **dense or unglossed out-of-domain jargon impeding comprehension for the stated audience, or any violation of an explicit user terminology constraint**; **banned stock meta-labels (`边界`/`不做什么`/`一句话`), decorative jargon (`赋能`/`闭环`/`抓手`), or slide-layout narration in speaker notes**; or **silent reversion of user-applied manual edits** |
| 建议 | Meaning is recoverable and factually/mechanically sound, no severe or explicit user rule is broken, but expression is unnecessarily verbose, mildly repetitive, mildly colloquial, stylistically uneven, or uses an isolated replaceable out-of-domain term that does not impede audience comprehension |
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
- Technical-choice and deliverable sections lead with core rationale and output rather than peripheral preconditions, component lists, or field/ID recitations.
- Paragraphs advance one argument rather than collecting loosely related facts.
- Related work is synthesized along shared dimensions.
- Conclusions answer the stated question without adding new claims.

### Grammar and semantics

- Every subject can perform its predicate; zero typos, missing characters, or truncated words remain.
- No hidden subject switch, dangling temporal/conditional opening clause with meta-subject switch, or ambiguous pronoun remains.
- Causal connectives (`因此`/`所以`/`从而`/`因而`/`由此可见`) satisfy premise-conclusion scope coverage.
- Comparisons use aligned objects and conditions.
- Modifiers and qualifiers have clear scope.
- Chinese word choice is ordinary, precise, source-faithful, and calibrated to the target audience (no unnecessary out-of-domain jargon).
- Zero AI-coined compressed four-character compounds or unnatural ad-hoc 2–4 character compressions remain.

### Register

- Body prose uses complete declarative sentences where needed.
- Speaker notes and spoken scripts pass a read-aloud check with natural, uncompressed verbs (no telegraphic `、` stacking or light-verb + compressed-phrase chains).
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

- One concept uses one name unless a distinction is defined.
- Abbreviations and symbols are defined and stable.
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
   - *Before editing an existing file*: re-read the live file on disk, capture a pre-edit snapshot (e.g., `cp <target> /tmp/ars_pre_<name>.bak` when untracked or when uncommitted edits exist, or confirm a clean `git status`), and record any manual wording/heading/term edits the user applied since the prior turn.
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
1. Grammar, subject-predicate & surface accuracy: verify every subject can perform its predicate; catch silent subject switches, dangling opening clauses jumping to a meta-subject (e.g., “……之后，这一部分主要说明……”); catch ambiguous pronouns and typos/missing characters/truncated words (e.g., “异常回退分”). Flag any defect as `需修`.
2. Causal connective scope (`因此`/`所以`/`从而`/`因而`/`故`/`由此可见`): verify the premise entails every component of the conclusion; flag any scope leap (e.g., premise covers 3 algorithmic tasks while conclusion derives 4 layers including OS & hardware) as `需修`.
3. AI-coined four-character compounds & ad-hoc 2–4 character compressions: flag ANY non-standard compressed coinage (e.g., “多外形抓取”“精密贴合”“柔顺调姿”“热测”“精停”“测后”“留档剔除”) as `需修` (never downgrade to `建议`).
4. Spoken-prose naturalness (for speaker notes / spoken scripts): verify every sentence passes a read-aloud check with full, uncompressed verbs; flag telegraphic `、` action stacking or empty light verbs wrapping compressed phrases (“完成/实现/开展 + 压缩短语”) as `需修`.
5. Core-first substance: verify technical-choice sections lead with what it is, why it fits, and its advantage/trade-off, and deliverable sections lead with core problem, architectural idea, and delivered artifact; flag peripheral preconditions, component inventories, table-field recitations, or sample-ID listings that obscure the core point as `需修`.
6. Adjacent-chapter / co-speaker ownership: flag repetition of checks, constraints, or mechanisms owned by an identified adjacent chapter or co-speaker (keep only the brief handoff interface) as `需修`.
7. Audience-calibrated terminology: flag any violation of an explicit user terminology constraint, OR dense/unglossed out-of-domain jargon that impedes comprehension for the stated audience, as `需修` (flag an isolated replaceable term with no comprehension loss as `建议`).
8. Cross-section / cross-slide mechanism consistency & companion-view sync: compare prose across sections/slides against grounding equations, control laws, frequencies, and diagrams, AND check companion views in the same file (headings, cue/summary tables, timings, QA) against the revised body/spoken text; flag any contradiction or stale mismatch as `需修`.
9. Evidence fidelity & banned register: flag unsupported factual expansion, claim-evidence mismatch, local-path/private-note citations in audience-facing prose, banned stock labels (“边界”“不做什么”“一句话”), decorative buzzwords (“赋能”“闭环”“抓手”“心智模型”“第一性原理”), or slide-layout narration in speaker notes as `需修`; flag mild verbosity, stance words, or minor stylistic unevenness as `建议`.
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
