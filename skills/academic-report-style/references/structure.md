# Formal academic-report structure

Use this reference for new reports, outlines, substantial restructuring, and section reviews. Adapt the structure to the assignment,
venue, audience, and evidence. A required template always takes precedence.

## 1. Select the argument pattern

### 1.1 Research or course research report

Default chain:

`research context → existing work → specific gap → research question or comparison goal → method or analytical framework → evidence → interpretation → conclusion`

Each link must explain why the next link is needed. Background does not by itself establish a research gap. A list of papers does not
by itself establish a comparison.

For a course report based on existing papers, the method may be a literature-selection rule and analytical framework rather than a new
algorithm. State the corpus, selection criteria, comparison dimensions, and any recomputation procedure.

### 1.2 Literature-comparison report

Default chain:

`scope and selection criteria → shared taxonomy → representative evidence → cross-paper comparison → synthesis → unresolved questions`

Organize the main body around shared dimensions such as task formulation, role allocation, communication, decision rule, supervision,
budget, evaluation, and applicability. Per-paper summaries supply evidence for those dimensions; they do not constitute the whole report.

Every comparison needs comparable conditions. Where papers differ in task or budget, explain the limitation of direct numerical
comparison and compare mechanisms instead.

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

Name the research object and, when useful, the analytical angle or main relationship. Avoid slogans, oversized claims, and titles that
promise more than the evidence delivers. Avoid uncommon abbreviations, acronyms, codes, and formulas in titles (GB/T 7713.2—2022).
A Chinese title generally stays within 25 characters (GB/T 7713.2—2022); a subtitle may carry the remaining qualification.

### 2.2 Abstract

Include only the information needed to understand the work independently:

- problem or object;
- gap or purpose;
- material, method, or analytical framework;
- principal evidence or result;
- bounded conclusion.

Do not add background that is not used later or generic significance statements.

The abstract is independent and self-explanatory (GB/T 7713.2—2022): a reader understands it without the body. It uses no
non-common symbols or terms; an unavoidable non-common term or abbreviation is explained at its first occurrence in the abstract
(`language.md` §3.2a tier 3). It carries no equation, figure, table, or reference numbers (no “式（1）”, “图 2”, “[3]”); an
assignment or venue convention that explicitly allows citations in the abstract overrides the reference-number default.

### 2.3 Keywords

Use established terms that identify the topic and method. Do not repeat near-synonyms merely to increase count. GB/T 7713.2—2022
recommends 3–8 keywords taken from the title, abstract, or body; overly general words (“方法”“分析”“研究”) carry no retrieval
value.

### 2.4 Introduction or research background

Move from the research context to the precise problem. Introduce only the prior work needed to locate the gap, then state the report's
question, material, method, and contribution.

Avoid a long general history that does not affect the research question. The final introduction paragraph should identify what the
report actually examines or contributes, not merely announce the following section order.

State each research question with dimensions the reader understands on entry; the solution or finding that later sections establish
stays out of the question (`language.md` §3.4).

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

Use notation consistently. Every symbol needs a definition near first use or in a notation table.

### 2.7 Results or evidence analysis

Report observations before interpretation. Identify tables, figures, source values, units, baselines, budgets, and aggregation rules.

For derived values, give enough inputs and operations for the reader to reproduce them. Separate source-reported measurements from the
author's recomputation and illustrative deductions.

### 2.8 Discussion

Interpret what the results mean for the research question. Explain mechanisms, trade-offs, alternative explanations, applicability,
and necessary limitations. Do not repeat the results section with stronger adjectives.

### 2.9 Conclusion

Answer the research question using the strongest supported claims. State the principal synthesis and its practical or research
implication. Introduce no new evidence or new broad claim.

Future work is included only when it follows from a specific unresolved issue or is required by the assignment.

### 2.10 References

Use the required citation style consistently; when a Chinese report or thesis specifies none, use GB/T 7714—2015 (the reference
standard GB/T 7713.2—2022 points to). Verify that every in-text citation resolves to a reference and every listed reference is
used. Do not invent missing bibliographic fields.

### 2.11 Appendices

Place supplementary derivations, extended tables, screenshots, raw outputs, and required evidence that would interrupt the main
argument. The main text must state the conclusions it draws from important appendix material.

## 3. Paragraph models

### 3.1 Claim-evidence-analysis

1. Claim: the paragraph's defensible point.
2. Evidence: source observation, derivation, or example.
3. Analysis: why that evidence supports the claim.
4. Consequence: how it affects the section's argument.

### 3.2 Mechanism-condition-outcome

1. Define the mechanism or operation.
2. State the conditions under which it applies.
3. Report the observed or inferred outcome without exceeding those conditions.

### 3.3 Comparative paragraph

1. Name the shared comparison dimension.
2. State each method's mechanism or result under that dimension.
3. Identify similarities and meaningful differences.
4. Explain the implication for the report's research question.

### 3.4 Gap paragraph

1. State the requirement created by the problem.
2. Identify what existing mechanisms provide.
3. Name the specific missing or unreported capability and the evidence for that judgment.
4. Explain why the gap motivates the following analysis or design.

## 4. Evidence placement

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

1. The report's research question or purpose is explicit.
2. Every major section contributes to answering it, without duplicating content owned by adjacent chapters or co-speakers.
3. Each section or slide stays focused on its single topic and follows its page-type skeleton, foregrounding the overall objective, core rationale, or delivered artifact rather than burying the main idea under activity logs, peripheral steps, long entity lists, low-level tooling, or field lists.
4. Existing work is compared on dimensions that matter to the question.
5. The stated gap follows from requirements and evidence.
6. Methods or analytical procedures can be reproduced, technical mechanisms and stage handoffs agree across sections, equations, and diagrams, and companion views (headings, summary/cue tables, timings, QA) stay synchronized with revised body or spoken text.
7. Results are separated from interpretation and proposals.
8. Conclusions do not exceed the evidence.
9. Abstract and conclusion perform different functions without generic repetition.
10. Figures, tables, citations, and appendices have explicit roles, and the structure follows the required assignment or venue template.
