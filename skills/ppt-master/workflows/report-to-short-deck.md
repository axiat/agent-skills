---
description: Condense the user's own long written report or paper into a few pages of a shared group or course deck for a short time slot; native master reuse, research-question page plan, title hierarchy, source-figure crops after cleaning figure labels, speaking-time density budget.
---

# Report-to-Short-Deck Workflow

Use when the user already has a long written report or paper of their own (LaTeX, Word, or PDF) and needs their part of a deck that shares a group or course master: typically 3–6 pages and 2–5 minutes, for example one member's section of a group talk. The written report holds the full argument; the slides answer the report's research questions at listening speed. A talk about other authors' papers stays on the main pipeline; polishing an existing deck page by page without restructuring is `beautify`.

Worked case (old and final deck, page-by-page comparison and the causes of the old draft): [`~/ppt-templates/references/report_to_short_talk/对照示例/README.md`](~/ppt-templates/references/report_to_short_talk/对照示例/README.md).

## 1. Task frame

Record once in `analysis/short_deck_plan.md`:

- time slot, page count, and the pages this member owns; the shared master deck to clone from;
- the other members' topics, from their decks or outlines when supplied (a `组员参考` folder, a division table in the task notes); ask for them when the deck is a group deck and they are missing;
- the report's research questions and its chapter that answers each one;
- speaking budget: minutes × about 250–300 spoken Chinese characters per minute, divided across pages (in the worked case the presenter's own notes run 120–210 characters per page for a slot of a little over two minutes);
- source state: whether the report is still being revised. A report under revision is not a terminology authority (academic-report-style `language.md` §3.1).

The Eight Confirmations and Confirm UI are not used on this route.

## 2. Plan pages from the research questions

- Page set: one overview page (the module's scope, the evidence that the problem matters, the research questions), then one or two pages per research question, then a synthesis page only when the report ends in a decision procedure or comparison the audience can apply. The report's chapter list does not set the page list.
- On each page keep at most two findings that answer the page's question. Each finding keeps the one number that carries it, with that number's condition. Leaderboard lists, per-benchmark numbers, and configuration counts stay in the report.
- Assign area by argument weight. A method whose result is mainly a limitation of its own scope gets one qualifying sentence, not a half-page diagram; the freed space goes to the finding that answers a problem raised on the overview page.
- Remove content another member owns (in an agent course: the single-agent reasoning or tool-use loop for the planning and tool-use members, memory and skill mechanisms for later members). State the interface in one clause, and leave out labels such as “本模块”“后序模块”“跨模块展望”. The spoken handoff belongs in the speaker notes: the first page's notes connect to the previous member's topic (“承接前面关于 MCP 工具调用的介绍……”), and the last page's notes name what the next member covers.
- One statement per point on the page: no bottom takeaway banner, no summary box restating the panels, no matrix that re-tabulates the page (expert-presentation §5 zero-restatement).
- Material that does not fit stays in the report. Speaker notes carry what is spoken on that page, usually fewer numbers than the canvas (0–4 per page in the worked case); they are not an overflow area.

## 3. Titles

Follow academic-report-style `language.md` §7 (title hierarchy). In this deck shape:

- **Main title (H1)** names the scope the page focuses on, at the level of the question the page answers inside the module: “研究问题一：多智能体的适用条件”“研究问题二：多智能体通信方式设计”“多智能体工程选型决策树”. A prefix such as “研究问题一：” ties the page to the question posed on the overview page. A coordinate title “A 与 B” is valid only when the scope itself is two parallel questions of equal rank, as on the overview page (“多智能体协作的适用条件与通信机制”); it is not a way to cover the left and right panels.
- **Subtitle bar (H2)** states the page's condensed content (“两类适用条件与两类不适用情况”) or how the page unfolds (“关于按序发言、中心摘要提炼、交流拓扑成本核算、外部工具核验的讨论”; on the overview page, its parts in reading order: “跨智能体协作定位、真实轨迹失效分布与核心研究问题”). Widen the subtitle bar to one line rather than compressing the wording to fit a short bar.
- **Panel headings** name each panel's specific object or finding (“两类真正需要启用多智能体的适用条件”); a paper introduced in the panel carries its short name there (“信息对称时的多轮辩论（Debate or Vote）”).

## 4. Wording

- The overview page asks its questions with dimensions the audience understands on entry (发言时序、交流拓扑、上下文管理方式、结果核验机制). Method names and findings presented on later pages stay out of the question (`language.md` §3.4).
- Expand every compressed label taken from the report, including labels inside its figures (`language.md` §3.1). That the user wrote the report does not make its labels established terms.
- A cross-discipline standard term the page's conclusion depends on keeps its name with an inline definition at first canvas use (`language.md` §3.2a).
- Scores of different systems are compared statically (“F1 得分 7.23 对比 24.38”), not with change verbs; switching one setting inside the same pipeline may take a change verb with the baseline named (“较同轮同时发言将准确率由 46.2% 提升至 58.8%”) (`language.md` §2.5).
- Emphasis: one or two decisive phrases per bullet in the deck's accent color (red bold in BUAA decks), as in `language.md` §7.

## 5. Figures

- Source-Figure Priority (SKILL.md) applies: the report's own figures and tables replace hand-built charts, topology sketches, and dense native tables.
- When the user owns the figure source (TikZ, pgfplots, matplotlib, a `.tex` table), first apply §4 to the labels inside the figure in the source, recompile, and then crop with `scripts/source_figure_crop.py`. List the label changes in the delivery note, since they also change the report.
- Crop off the report's figure number and citation marks: the audience does not hold the report. Add a self-explanatory caption in the deck's own style (bold, deck primary color) above or below the figure. A chart keeps no added frame and no bottom note.
- Lay out by the figure's aspect ratio. A wide figure (about 2:1 or wider) sits as a band across its panel with the text below it. A near-square or tall figure, such as a multi-level decision tree, takes about 60% of the content width at full height with a narrow text card beside it; shrinking it into a horizontal band makes its labels unreadable.

## 6. Density budget

Budget each page in content units; character count is a secondary ceiling. In the worked case the old and final decks carry similar visible character counts (titles excluded: old 390–660 per page, final 370–580 per content page), because the final deck writes complete sentences where the old one wrote fragments. The pages differ in units (titles and captions counted as boxes): old P1–P4 hold 9–17 text boxes and 10–26 numbers, with three native tables across the deck; final P1–P4 hold 5–8 text boxes and 5–9 numbers, no native table, and one or two source figures each.

For a content page spoken in about 25–30 seconds:

- at most two text panels; each panel is one heading plus at most two bullets; no mini-boxes of label fragments inside a panel and no native table that re-tabulates the page;
- a bullet holds a short lead-in label, one claim, and the one number or condition that carries it, within about 100 Chinese characters; one or two key phrases in the accent color (§4);
- visible body text, captions included and figure-internal text excluded, within about 2.5 times the page's spoken text, roughly 350–450 characters for 150–180 spoken. The final deck's pages near 3× (P1 about 370 visible to 120 spoken, P3 about 510 to 190, P4 about 580 to 210) carry the density the user judged slightly high; P2 is at about 2×;
- body type stays at the master's size. When the text fits only at a smaller size, cut a point, not words inside a point.

The user judged the final deck's titles right and its body text slightly dense; the old deck was rejected for its fragments, number lists, tables, and banners.

## 7. Production and verification

- Clone pages from the shared master and edit native text, keeping header, logo, rules, subtitle bar, and fonts; use the slide library and `template_fill_pptx.py` mechanics from [`template-fill-pptx.md`](template-fill-pptx.md), or a python-pptx patch script under `analysis/` that rebuilds from a fixed input copy. Its slot-capacity rule is applied by selecting fewer points, not by compressing wording.
- Render the final PPTX with PowerPoint (or LibreOffice with the master's CJK font installed; without it Chinese renders as boxes) and view every page for overflow, legibility, figure–caption agreement, and the §6 budget.
- Run the wording audit (subagent) from academic-report-style `review.md` §8.2 over slide text, notes, and rendered pages, with the other members' topics as co-speaker ownership.
- When figure labels changed in the source, recompile the report and confirm its body text uses the same wording.

## Scoped precedence

This workflow overrides the main pipeline's Eight Confirmations, full SVG reconstruction, `--move` import, and the prohibition on viewing images. Source-Figure Priority, the language rules, and all other technical constraints remain.
