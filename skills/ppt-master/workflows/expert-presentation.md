---
description: Expert-facing project reports (立项论证、项目评审、中期/结题汇报、向专家汇报); native reuse of the team's reference decks, high-level evidence-grounded content, final-PDF verification.
---

# Expert Presentation Workflow

Use when a team or project is presented to expert reviewers or leadership: project proposal / 立项, review or defense, mid-term or final report, or a strategy briefing to experts. The deliverable argues why a direction matters and how the team will pursue it. A paper talk stays on the academic main pipeline; a person's own experience stays on `personal-presentation`.

## 1. Fix the task frame before writing

Record once in `analysis/expert_plan.md`: presenter, audience, purpose, duration and page count, the pages this deliverable owns, required page/section numbering, style source, and content rules the user has already stated. A deck co-authored with others continues their page numbers, chapter numbers, title size, and position; obtain or inspect the other part before final numbering, and list unverified alignment items in delivery notes.

Reuse established decisions; ask only for a missing fact that changes the result. The Eight Confirmations and Confirm UI are not used on this route.

The supervisor's review usually comes back as remarks typed at the top of each slide's speaker notes, above the generated notes. Extract them page by page into the plan file before revising; they override earlier rules, and page numbers in them refer to the reviewed deck unless a reference deck is named. Documents they cite (for example a funding guide) are often received through chat apps and may be password-protected; locate them and ask for an unprotected copy instead of guessing their content.

## 2. Reference decks and native reuse

Read [`~/ppt-templates/references/buaa_expert_report/README.md`](~/ppt-templates/references/buaa_expert_report/README.md) for the BUAA reference decks and their page types. When the user supplies other source decks, those take precedence.

- Copy whole suitable source pages first, then replace content: retain header, logo, rules, banner, bullet style, frames, tables, arrows, and the figure/text arrangement. Avoid generic card grids and large empty color blocks.
- Import with `project_manager.py import-sources … --copy` and use the slide library / `template_fill_pptx.py` mechanics from [`template-fill-pptx.md`](template-fill-pptx.md); see the operations and unit rules in [`personal-presentation.md`](personal-presentation.md) §4. Native OOXML scripts are allowed; SVG pages, when unavoidable, follow the SVG rules retained there.
- Type: body 微软雅黑 20 pt bold (BUAA reference); same-level titles share size, weight, and position across all pages, including pages made by others. Measure actual run properties with python-pptx; renderer appearance alone is insufficient.
- Keep each page's work in a patch script under `analysis/` that rebuilds from a fixed input copy, so later revisions rerun the whole chain instead of editing the export by hand.
- Native editing pitfalls:
  - Locate shapes by recorded ID per page or by exact text match. Bullet boxes and titles have different IDs on pages cloned from different source slides.
  - Theme-colored runs raise on `font.color.rgb` (`_SchemeColor`). Replace text in place by keeping the first run of each paragraph and clearing the rest; rebuild runs only when red emphasis must be added.
  - When text no longer fits, shorten it before shrinking type or moving frames. Avoid one- to four-character orphan lines and line breaks inside a phrase.
  - Table body text that runs over several lines is left-aligned; short labels may stay centered.

## 3. Content structure

Default chain (adapt to the purpose): origin and development → industry → requirements on the OS → limits of existing robot software (ROS) → the team's definition of the OS → domestic and foreign status → layered positioning → key problems → technical details → thanks page.

| Section | Rule |
|---|---|
| Demand and requirements | Quantified demand with its statistical/forecast basis; demand alone does not prove a technical gap. Requirements on the OS (real-time, AI–real-time coordination, compute resources, hardware heterogeneity and abstraction, reliability) are shown as figures with domestic and foreign examples, not as a bare table. |
| Existing robot software | State what ROS-type software was built to solve, then check it against the stated requirements (for example insufficient support for AI compute). |
| Team's definition | State the team's own position as a concept page: what the OS is, how it addresses the requirements, which users it serves (body/hardware developers, AI developers), and how the platform connects them into an ecosystem. Distinguish it from existing white papers. |
| Status (one page per system, title “国内外现状”) | The subtitle bar defines what the system is. Headline bullets introduce what the system is, what it contains, and what it focuses on; minor progress details stay in the notes, and items that do not fit move to the notes in reverse order of importance. No limitation sentences and no “侧重…” lines; layer focus is shown only on the layered positioning page. Any stated significance is distilled from the whole page and confirmed with the user. Experts who designed these systems may be in the audience. The team's own system may appear as one of the systems when the supervisor asks for it. |
| Layered positioning | Use the team's layered architecture as the base map: first the map, then each system marked at the layers it covers, then the team's view (each system focuses on some layers; an OS must connect all of them). A systems × columns table is not a substitute, and coverage is not a maturity ranking. |
| Common shortcomings (optional) | When used, organize by an authoritative framework (white paper, survey, standard) and support each item with evidence from at least two external systems. State mechanism-level gaps; an unreported validation is recorded as unreported, not as a missing capability. |
| Key problems and technical path | Open with one page of overall key problems, each mapped to its position on the layered architecture; when a funding guide (指南) exists, extract the problems from its first part. Detail pages state the increment over existing mechanisms, the baseline and the metrics, and leave undecided targets undecided. |
| Closing | Thanks page only (“敬请各位专家指正”), reusing the reference deck's closing page. |

Selected numbers, tutorials, and benchmark conditions stay in speaker notes unless the number itself carries the argument on that page (for example, an isolation trade-off on a shortcomings page). Experts hear directions and summarized features; demonstration details read as showcasing.

## 4. Evidence and figures

- Verify every technical claim against primary sources (official docs, papers, source code at a pinned version). Archive the fetched text under `assets/`. Prior summaries, earlier agent notes, and “review passed” records are leads, not evidence.
- Each figure must show the system it illustrates: official architecture diagrams, paper figures, official tables. A related product's image (for example Isaac ROS for Isaac OS) is excluded. Place these as crops or screenshots of the original (SKILL.md §Source-Figure Priority); redrawing an available official figure is a violation. When no official figure exists, a native diagram that only arranges the official text is acceptable; say so in the notes.
- Account for each system's own claims that bear on the argument (for example a stated cross-embodiment capability) before stating a gap in that area.
- Before writing that a system lacks or delegates a capability, search the whole project: the organization's repository list, each component README, and the paper's deployment section. Check whether a similarly named mechanism exists at another level. For example, RoboOS schedules cloud-side model inference through FlagScale, while robot-side compute stays with the platform; Robonix's Executor schedules task nodes, not CPU/GPU resources. Name the level precisely in the claim.
- Slide source annotations follow SKILL.md §Source-Figure Priority: a paper figure or table may carry its in-paper locator (figure/table number or section) beside it, and the paper's own source (title, authors, venue, year, arXiv id) is annotated only on the page that first introduces that paper. Every other source line, citation footnote, provenance tag, local path, or personal note is forbidden on a slide canvas; those sources belong in written manuscripts/reports or in the task's evidence notes (for example `assets/` source files and the briefing).

## 5. Language

Follow the formal declarative register in `~/AI_SHARED_MEMORY.md`. Slides carry no self-reference or narration of the talk: no “论证”, “本页”, “官方” or other labels the reader can infer, and no navigation prompts. Name the specific gap; avoid compressed coinages that need explanation (for example “所查非主体”). Expand them into a sentence that names the object, function, condition, and gap. Speaker notes are natural, plain spoken prose without production instructions (see Notes as a talk below).

Grammar, semantics, narration, and significance (highest priority; taken from the user's own rewrite of a system page, shown before and after in [`~/ppt-templates/references/buaa_expert_report/对照示例/README.md`](~/ppt-templates/references/buaa_expert_report/对照示例/README.md)):
- **Grammar**: sentences keep subject, predicate, and object in most cases; an omission is acceptable only when no reader is left guessing. A string of nouns joined by “与／、” does not form a statement. “NVIDIA Isaac OS：计算图与控制／AI 参考应用” fails; “NVIDIA Isaac OS：面向机器人应用的运行时框架” defines the object.
- **Semantics**: use words in their ordinary Chinese sense and avoid terms that need context to decode (“参考应用” → “示例应用”, “性能基准” → “评测基准”). Translate from the source's meaning: “Developer resources” is “开发者资源”, not “开发资源”. Label a layer by its role (“运行框架”, “系统软件”, “计算硬件”) and drop vendor prefixes the title already carries. Semantic precision and intelligibility always outrank visual symmetry; never bend a word to make rows parallel.
- **Accuracy over tone**: choose degree words from the source and evidence; do not weaken or strengthen a claim for effect.
- **Nouns versus statements**: titles, subtitle bars, figure captions, and table headers are noun phrases that define what the thing is (“应用示例：人形机器人的操作与全身控制（GR00T N1.7 + WBC）”). Bullets are complete statements about mechanism and purpose. Do not default to statements everywhere. The division between page title (the scope the page focuses on) and subtitle bar (the page's condensed content or how it unfolds) follows academic-report-style `language.md` §7.
- **No fake-arc “从 A 到 B” titles**: use “从 A 到 B” only when the same object progresses along one continuum (such as coarse to fine or simulation to hardware). Never pair distinct input/output entities into a decorative “从 A 到 B” title (for example “从获准程序到可信记录”); name the subject directly as a noun phrase.
- **No structural-count or chapter-number self-reference**: beyond removing “本页” and layout pointers, never refer to chapter/slide numbers (“承接第 02、04 章”, “第 04 章约束”) and never count the slide's own visual blocks (“分解为四个阶段与三项支撑”, “包含以下三个模块”). Name the upstream object directly and let the diagram show the structure.
- **No re-introducing the deck's shared running example**: once the deck establishes a shared task or running example at the outset, later slides enter the specific object directly rather than reopening with “以……为例”.
- **Zero-restatement slots and visual-first space reuse**: do not force a top lead-in or bottom takeaway banner onto every slide merely to fill a template. Delete any lead-in or closing line that restates composition, inputs/outputs, or flow already visible in the figure or table; retain a closing line only when it adds non-visual substance (physical causality, limitation, handoff condition, or system-level consequence). When deleting redundant prose opens canvas space, use that space to enlarge core diagrams or add higher-density visual context (such as embedding the local stage inside the global pipeline) rather than padding text.
- **Source annotations on slides**: only the in-paper locator beside a paper figure and the paper citation on that paper's first-introduction page (§4); no other source lines, citations, or provenance footnotes. Keep remaining citations in written manuscripts/reports or task evidence notes.
- **Chinese parallel-item punctuation and ordinary terms**: separate Chinese parallel items with the Chinese enumeration comma (`、`), never middle dots (`·`) (for example “物理换装、散热测试、留档”, not “物理换装 · 热测 · 留档”; middle dots remain limited to English items or established metadata headers/footers). Reject ad-hoc compressed coinages that are not standard Chinese terms (such as “热测” or “翅片几何”); use natural, established Chinese phrasing.
- **Narration serves the main line**: each line tells the audience what the system is, how it works, or what it is for. A caption that retells what the figure already shows (“推理与控制两条路径分别运行，在命令处理环节合并”) is self-reference and is removed.
- **Significance**: the significance of a page is distilled after reading the whole page and must relate to a substantial share of it (one third or more). Present it explicitly, for example as “机制——>目的” lines with the significance highlighted. It is strictly forbidden to promote a single minor point to the page's significance, and strictly forbidden to fill one in on one's own initiative; when unsure, propose candidates and ask the user before putting any on a slide.
- **Fewer, never wrong**: everything on a slide must be correct and follow these rules; when space runs out, write less and keep only the most essential content (what the system is, what it contains, what it focuses on), moving later items into the speaker notes. A minor progress detail placed among headline bullets is a weight mismatch (for example “组件以 Rust 与 Python 实现，已在 x86-64、Jetson 与龙芯平台测试” as a top-level line) and is removed or moved to notes. Sentences may be merged flexibly: “通过 X 实现 Y，旨在解决／提高 Z”. When revising existing pages, keep their layout and figures and correct only misplaced or wrong content; do not impose another page's format.
- **Essence over features and abstraction-level matching**: a headline bullet answers what the system is as a whole and what it mainly does. Listing its components is not a summary, and a single feature sentence lifted from a README is not one either (“控制框架由接口驱动、业务运行、控制算法和仿真组件构成，仿真与实机共用同一套接口与代码” fails: the first half is an inventory, the second an implementation detail). Match detail granularity to the slide's level: architecture and overview slides state module roles, capabilities, and mechanism categories (for example “触发安全阈值或发生执行异常时立即停机”), leaving granular error cases or low-level actions (such as “样件编号不符” or “移至夹具上方”) to the dedicated detail slides.
- **Notes as a talk**: external system-survey pages retain the three-paragraph model—what it is (who runs it, what it is built on, what it opens and for whom) → “在技术实现上” one representative implementation → “它的侧重点是……” its core value—naming a figure's position only while citing it as an example (“中间展示的 Dyn-Control 软件包采用……”), keeping sources in the task's evidence notes, and omitting component inventories and repository lists, while still following the general Chinese spoken-script and self-explaining rules. For those general rules and all other page-type skeletons, follow [`~/.agents/skills/academic-report-style/references/language.md`](~/.agents/skills/academic-report-style/references/language.md) §1.6 and §3.

Wording rules from expert review:
- One page states each point once. Bullets, banner, side panel, figure caption, and table title carry different information; a side panel never restates a bullet.
- One concept keeps one name across all pages (for example 共享记忆, 观测时效, 物理状态, 整机运行保障), and one limitation keeps one phrasing wherever it recurs, on slides and in the comparison table alike.
- Every sentence has a subject that can perform its predicate. For example, “演示未报告…” fails because a demonstration does not report; write “论文仅给出演示，未报告…”. Split sentences whose second clause silently switches subject.
- A claim must match the evidence shown on the same page. A banner may not introduce a concept the page does not support, such as “优先级” when the evidence concerns task phase. Coupling evidence from the same robot in simulation and on hardware supports “模型与部署条件耦合”, not “模型与本体耦合”.
- A statement that holds for one system names that system in the sentence. An unnamed example reads as a general claim.
- Replace opaque process wording with the plain mechanism and its consequence. For example, write “运行时不自动检查匹配” rather than “兼容性需部署者对照元数据核查”.
- Titles and column headers name what the content is: “覆盖层次 / 公开机制 / 交付与验证”. They do not repeat a word across adjacent headers, and they do not describe the talk itself.

## 6. Verify the actual final deck

1. Export the final PPTX to PDF with PowerPoint (`osascript` + the project's render script) or LibreOffice; render every page to images and view each one for overflow, overlap, clipped text, legibility at projection size, and figure/text agreement.
   - PowerPoint for Mac is sandboxed. Keep the input PPTX and the output PDF inside the user's project folder, not in `/tmp`.
   - After PowerPoint restarts, a “授予文件访问权限” (grant file access) dialog can block AppleScript; the call then fails with AppleEvent timeout -1712 or error -9074. List the open windows with `System Events`, dismiss the dialog (Esc), and render again from the project folder.
2. Audit runs programmatically: font face (latin and ea), bold, size per role, title geometry, and banned words on slides and in notes.
3. For substantial content changes, run one independent review (subagent) against the stated requirements, the sources, and the rendered pages; verify its factual findings before applying them. Before delivery, also run a wording audit (subagent) over the extracted slide text, notes, and rendered pages against `~/AI_SHARED_MEMORY.md` and [`~/.agents/skills/academic-report-style/references/review.md`](~/.agents/skills/academic-report-style/references/review.md) (§8.2 checklist, covering `references/language.md` §1.6 and §3). It reports, page by page, redundancy, broken subject–predicate pairs, cross-page term inconsistency, self-explaining or spoken-script defects, claim–evidence mismatch, and production instructions left in notes.
4. Snapshot each delivered version as `<date>_<matter>_vNN.pptx/.pdf` in the task's `归档/` folder and keep the outline Markdown in sync with the deck as a new outline version.
5. In delivery notes, state what was verified and what remains unverified (for example co-authors' pages, projection).

## Scoped precedence

For expert-report tasks this workflow overrides the main pipeline's Eight Confirmations, full SVG reconstruction, `--move` import, the prohibition on viewing images, and the academic paper-cover rule. All other technical constraints remain. This route authorizes no upload or sharing beyond the user's request.
