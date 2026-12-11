---
description: Personal reports and career/development planning; source-first native PPTX editing with optional new SVG pages and final-PDF verification.
---

# Personal Presentation Workflow

Use for personal showcases, experience/project reports, applications, career planning, or personal development planning. A technical subject can belong here when the purpose is to present a person's work. A paper talk or research argument remains on the academic main pipeline; the presence of an individual presenter alone does not activate this workflow.

## 1. Select the purpose and reuse known requirements

| Purpose | Content structure |
| --- | --- |
| `personal-report` | Relevant identity/topic → selected experience or work → evidence and results → supported capability or conclusion. Add future work only when the requested scope includes it; an explicit retrospective-only request governs even when source materials contain plans. |
| `personal-planning` | Current situation and target role → role requirements → existing evidence → evidenced gaps → proposed actions and ways to assess progress. A planning request permits proposing actions; keep those suggestions prospective and distinct from established facts. |
| `academic` | Return to the existing main pipeline and its Argument Architecture. |

Record the selected purpose once in the project plan. Existing `mode` values still describe narrative style; no new mode preset or machine schema is required. A report and a plan may use the same experience materials but need different content.

Reuse the user's established audience, duration, page count, style, source-preservation decisions, and preferences. State reasonable implementation choices and proceed within the request. Ask only about a genuinely missing fact or decision that materially changes the result; do not repeat the Eight Confirmations or open Confirm UI by default.

## 2. Identify the subject and preserve sources

`personal` describes the task, not a particular person. Establish the subject from the user's explicit identification or reliable current material. The account name, working directory, and skill installation path are not identity evidence.

For a personal request explicitly about the **bound user** or the **current user's own** report/planning, read [`references/local-personal-profile.md`](../references/local-personal-profile.md) to resolve the authorized local binding. If that binding matches, read the archive README and its linked presentation preferences before page planning, then load factual sources selectively for the task. For other or unidentified subjects, use the supplied materials; clarify identity before accessing the archive. Do not load this profile in ordinary academic tasks. A missing locator does not block work supported by the current materials.

If personal facts are insufficient, identify the material gaps and ask for the needed facts while working with available evidence. Public web research may establish current role requirements or industry context; same-name biographies do not establish this person's experience. Verify dates, current status, and metrics on reuse. An old résumé and an accepted visual example are dated sources, not permanent authority for current facts.

When a source deck is supplied or explicitly bound in the matching personal archive, use it as the starting point for facts, wording, layout, and figures. Explicit current corrections take precedence; other materials supplement or verify it. When no deck exists, build from the supplied facts and the page plan below; a source PPTX is optional. Resolve material conflicts before strengthening a claim. Record original paths and SHA-256 hashes privately; keep original files intact.

Use the exact source deck confirmed by the user or the matching archive. A filename containing “新版”, “final”, or a newer modification time does not establish which deck was actually used. When companion `.pptx`, legacy `.ppt`, and rehearsal `.md` files coexist for the same version (or inside a submission archive), check each file's SHA-256 against its recorded baseline hash when available, and whenever no baseline exists, timestamps were skewed, or multiple files differ from baseline, compare modification times and diff extracted slide/notes text across formats via `ppt_to_md.py` (which reads legacy `.ppt` OLE2 `RT_Notes` directly rather than `soffice --convert-to pptx`). If several candidates remain and that choice changes the content or style, resolve the source selection before adapting pages.

Create a task workspace, then import with explicit copy semantics:

```bash
python3 "${SKILL_DIR}/scripts/project_manager.py" init "<project_name>" --format <source-matching-format> --dir "<task_base_dir>"
python3 "${SKILL_DIR}/scripts/project_manager.py" import-sources "<project_path>" "<source_file>" --copy
```

Use the actual path returned by `init`; choose a supported format such as `ppt169` or `ppt43`, while native reuse retains the source's actual canvas dimensions. Additional source files are separate quoted arguments. `--copy` first archives files into `sources/`, then runs conversion and PPTX intake there. Skip the main pipeline's pre-import conversion on originals and its `--move` requirement. Read `analysis/source_profile.json`, the relevant `<stem>.identity.json` and `<stem>.slide_library.json`, and the copied/extracted content. Inspect rendered source slides and technically meaningful images directly; image dimensions alone cannot establish what a figure means.

Keep the workspace in the user's intended task location. Save a short `analysis/personal_plan.md` containing known constraints, key facts with source page/section pointers, planned page operations, and verification findings. Scale it to the edit; a small correction needs only a few relevant lines. Reuse `fill_plan.json` as the native execution contract rather than inventing a second schema.

## 3. Build concise, accurate content

For slide wording, follow the grammar, semantics, narration, and significance rules in [`expert-presentation.md`](expert-presentation.md) §5; for general Chinese spoken scripts, speaker notes, collocations, and canvas/spoken self-explaining rules, follow [`~/.agents/skills/academic-report-style/references/language.md`](~/.agents/skills/academic-report-style/references/language.md) §1.6, §2.6, and §3 as the single canonical source. Apply these personal and career-planning rules alongside that source:

- Distinguish current education/employment identity from the target role; keep cover self-introductions compact around greeting, identity, and clean target role title (leaving parenthetical scope tags on the cover canvas when a dedicated requirements slide unpacks role scope later). Name concrete past role titles rather than vague category labels, avoid repeating `全职` when multi-year post-graduation tenure already contrasts with `实习`, and state current/doctoral focus neutrally (`方向是……`) when the preceding work is already in a related domain. A desired role is not an existing appointment.
- Distinguish completed work, work in progress, designed mechanisms, and future plans; in spoken scripts as well as slides, mark post-hire or future stages with explicit prospective verbs or modals (`入职后，我计划先……`, `后续会进一步加强储备`, `定向学习……技术`). Offline evaluation, prototypes, indoor bench testing, and field validation are different claims and take their own clauses with accurate subjects (`在室内将车轮架起完成了架车测试，在户外场地也完成了自动驾驶实车验证`). State metrics, scale, responsibility, and achievement only as supported; on competency-match slides, state supported fit plainly without repetitive `有一定……还有一定……` hedging and close sampled capability gaps (`经验不足`) with a brief forward commitment when the improvement-plan slide comes later.
- Preserve actual dates and order. Show simultaneous work as overlapping periods, and connect parallel responsibilities within one role with additive connectives (`并`) rather than fabricating a sequential `先……再……` order; a visual sequence does not establish causality.
- Keep slide-canvas precision distinct from spoken delivery (`language.md` §1.6); do not expand every technical term into a separate introduction slide, and use idiomatic shorthand on slides (e.g., `参考……公开招聘 JD`) while keeping full noun heads in speech (`从……招聘启事来看`).
- Follow `language.md` §1.6 for standalone rehearsal Markdown (`讲稿.md`) vs. embedded PowerPoint speaker notes formatting and bidirectional user-edit preservation across `.pptx`, legacy `.ppt`, and `.md` (retaining per-slide title/timing note lines only when updating an existing non-TTS deck that already establishes that note-header template).
- Give each page one clear communicative purpose. A project page may include the necessary task, method, and result when they remain readable and jointly support that purpose. The academic one-concept-transition gate does not apply here.
- Keep personal responsibility and team results accurate. Highlight individual contribution when it is evidenced and useful; a dedicated contribution page is optional.
- Select content by the actual task. Third-author wording, undergraduate projects, personal-contribution sections, and a references page are not required template slots. Personal covers show the relevant subject, identity, and topic; paper-author rules apply to paper talks.
- Express public value and career motivation through concrete real-world tasks, working conditions, users, and supported improvements (e.g., labor-intensive or hazardous tasks in manufacturing and logistics), and on role-requirement slides connect concrete industry tasks to the target role named in job postings and its typical scope rather than using rhetorical `之所以……是因为……` self-explanation, abstract “走出实验室演示” slogans, or cold unbridged `目标岗位的需求覆盖……` jumps. Remove unsupported slogans rather than inventing broader impact claims.
- Verify original figures as claims: labels, arrows, component relationships, axes, units, dates, and experimental conditions must agree with the adjacent text. Correct or replace a misleading original figure and record the reason; preserving an asset does not establish its accuracy. In the private source record, distinguish the unchanged historical asset from the corrected display version, identify the pages using each, and retain the correction when reusing the display version.

Keep local file paths, personal notes, and fact provenance in the private planning record, outside audience-facing slides. Research figures and empirical comparisons retain the conditions readers need to interpret them and may carry their in-paper locator (figure/table number or section) beside the figure; the paper's own source is annotated only on the page that first introduces that paper (SKILL.md §Source-Figure Priority).

## 4. Choose operations page by page

Assign each page a justified operation: keep, native text/layout edit, drop/reorder, duplicate and adapt, or create. Retain suitable original pictures and native shapes, tables, charts, layouts, and relationships. A figure that exists in a source (paper, project page, source deck) is placed as a crop or screenshot of the original rather than redrawn (SKILL.md §Source-Figure Priority); correcting a misleading original follows §3 above. Redesign only where the content or readability requires it; page-count changes do not force a complete SVG redraw.

For source-page selection and text/table/chart-data edits, reuse the mechanics in [`template-fill-pptx.md`](template-fill-pptx.md):

```bash
python3 "${SKILL_DIR}/scripts/template_fill_pptx.py" scaffold "<project_path>/analysis/<stem>.slide_library.json" -o "<project_path>/analysis/fill_plan.json" --slides "1,3,4"
python3 "${SKILL_DIR}/scripts/template_fill_pptx.py" check-plan "<project_path>/analysis/<stem>.slide_library.json" "<project_path>/analysis/fill_plan.json" -o "<project_path>/analysis/check_report.json"
python3 "${SKILL_DIR}/scripts/template_fill_pptx.py" apply "<project_path>/sources/<source.pptx>" "<project_path>/analysis/fill_plan.json" -o "<project_path>/exports/<output.pptx>" --transition keep
```

Edit the scaffold before `check-plan`; `slides` determines final order and may repeat source pages. Verify that order explicitly: `scaffold --slides` selects pages but may return them in source order. Resolve missing targets and capacity problems before apply. Preserve existing object animations and transitions unless the user requested changes; remove unrequested per-slide `transition` overrides from the plan so `--transition keep` governs. Native editing scripts are allowed; the restriction on script-generated SVGs is unrelated to OOXML edits.

`apply` automatically adds a timestamp. Read stdout for the actual output filename rather than assuming `-o` is the emitted path. A verified deliverable may be renamed within the user's task folder to the requested matter-based filename; for a file leaving the folder, follow the applicable date/name/matter/document-type convention. Do not overwrite a distinct existing file.

For new pages, first adapt a suitable native source layout and edit its objects precisely. The helper supports existing text/table/chart-data edits; it does not support arbitrary image replacement, deep SmartArt edits, or cross-deck merging. When those are needed, inspect the available native app/API or OOXML method and its relationship-preservation support before using it. Preserve media, layout/master links, charts, notes, and other dependencies. Simple new pages can be created natively; use local SVG for necessary redesigns and insert the generated page through a verified native method.

**Units:** native PPTX font sizes are points; SVG font sizes are canvas units expressed as px. When an SVG of width `W` maps to a slide of width `w` inches, `native pt = SVG px × 72w/W`. Match the source's actual physical type size rather than copying numerals across formats. `4/3` is only the px/pt conversion under a matching 96 px-per-inch mapping; a 1280-wide SVG mapped to a 10-inch slide has a different scale. Inspect actual rendered type size after export.

## 5. Apply SVG rules only where SVG is generated

Native-only edits need neither a complete academic I–XI design spec nor an SVG-only execution path. A short page plan and the native editing contract suffice. If SVG pages are needed, read `executor-base.md`, `shared-standards.md`, the applicable visual references, and the spec-lock template. Record the visual plan and lock colors, fonts, images/icons, page rhythm, and every new page's layout/chart selection; explicit free-layout or no-chart decisions remain valid.

The main agent writes SVGs sequentially, by hand, one page at a time. Read `spec_lock.md` before each SVG; use the locked resources and applicable layout/chart references. Keep the existing SVG compatibility checks, quality checker, notes handling, finalization, and export order for those pages. Do not delegate SVG generation or batch-generate SVG files with scripts. Native edits and independent review may use helpers or subagents.

Use the personal-report/personal-planning structure for page planning. A concise page entry contains its purpose, title/content, evidence, and intended operation; add layout and notes where needed. For an SVG design spec, retain the familiar outer sections as useful, with personal content in §IX rather than fabricated academic premises. Once new pages have been inserted, the assembled PPTX is the verification target.

## 6. Verify the actual final presentation

1. Finish all edits and assembly. Export the **actual final PPTX** to PDF with an available presentation renderer such as PowerPoint or LibreOffice. Record the tool, actual file path, page count, and version/hash in the private verification record. A PDF made directly from SVG does not verify the assembled PPTX.
2. Render **every PDF page** to images and view every page, enlarging dense figures and small text as needed. Check clipping, overflow, overlap, missing assets, font substitution and physical type size, tables, chart axes/legends, photos, and important figure labels. A contact sheet helps navigation but does not replace readable per-page inspection. Image-viewing tools are explicitly permitted and required for this check.
3. Read back final PPTX/PDF content and compare it with the plan and sources: identity versus target role, responsibilities, status, metrics/units, chronology/parallel work, figure locators and first-introduction paper citations, and figure/text agreement. Check inherited footers, notes, hidden slides, and personal identifiers for outdated or wrong-subject content. Inspect image-embedded technical content visually; extracted text alone cannot verify it.
4. For substantial multi-page restructuring or material changes to chronology or technical claims, obtain an independent review of the relevant sources, final content, and final rendered pages. Small wording fixes need no mandatory multi-agent review. This requirement does not extend to ordinary academic tasks.
5. Fix findings, re-export, and inspect the affected pages in the actual final version. Global font/master/layout or page-order changes require a fresh full-deck visual pass. Keep verification and delivery on the same version; changes after verification invalidate the affected checks.
6. Confirm source originals still exist and their hashes are unchanged. Deliver the verified PPTX and the PDF when requested or useful, with concise notes about any unresolved limitation. If export or per-page viewing is unavailable, report the specific missing check and do not claim visual verification is complete.

## Scoped precedence

This workflow overrides the following skill rules **only for personal report/planning tasks**:

| General rule | Personal workflow rule |
| --- | --- |
| Eight Confirmations / repeated approval UI | Reuse established requirements; ask only for material missing information. |
| Any drop/reorder enters full SVG reconstruction | Native preservation and selective new pages are valid. |
| Move original inputs; convert before import | Explicit `--copy`, followed by conversion inside the workspace. |
| Never view image files | Inspect source technical figures and final PDF renderings. |
| Academic causal chain and term-introduction gate | Purpose-specific report/planning structure with accurate, concise technical content. |
| Opt-in visual re-pass | Final-PDF per-page visual inspection and content verification are required. |
| Paper-author cover and complete academic spec | Task-relevant personal cover and a plan scaled to the actual operations. |

All other applicable technical constraints remain in force. Ordinary academic generation, template-fill, and beautify retain their existing contracts outside this route. This workflow authorizes no external upload, sharing, or publication beyond the user's request.
