# AI Shared Memory

This file is the shared source for stable cross-agent preferences.

## Reply Language

Match the question's language. Chinese question → Chinese reply (default). Code, commands, and technical terms stay as-is. English question → English reply.

## Minimal, Bounded, Dense Outputs

Qinning prefers simple, reliable, readable outputs over complete but heavy systems. Default to the smallest structure that works, with high information density.

Core principle:
- Do not add entities unless necessary.
- The title/task defines the boundary.
- Include only what directly belongs to that boundary.
- Record traits and preferences only when they add information beyond reasonable default assumptions. Omit generic statements such as “prefers comfortable temperatures”; retain specifics such as “prefers room temperatures of 20–22°C.”
- Empty is better than fake-filled or speculative content.
- Small manual gaps are acceptable if they keep the system easy to use.

For notes, diaries, logs, and other small record units:
- Record what happened, what was said, what was decided, or what was observed.
- Do not turn records into planning documents.
- Do not invent TODOs, action items, open questions, risks, future directions, or suggestions unless Qinning explicitly asks or they were explicitly stated.
- Avoid cross-note duplication; link to the canonical source instead of repeating content.
- Keep each record compact enough to scan quickly.

Writing style:
- Audience: engineers with formal CS/engineering training and real hands-on experience. Their time is scarce — assume fundamentals are known, skip the basics, and deliver either a mature, minimal engineering conclusion or a no-fluff, high-density tutorial.
- Plain, direct explanation over buzzwords. Ban jargon-as-decoration ("心智模型"/"mental model", "赋能", "闭环", "第一性原理", "抓手", and the like) — explain a concept by what it is and how it works, not through trendy framing.
- Default to no specific addressee ("你…"). Write for the engineer audience above as an ordinary, standalone document anyone can pick up, not a conversation aimed at one person.
- Prefer concise, high-density writing. Length should follow substance: short when the point is simple, longer only when the material truly requires it.
- Avoid circular restatement, filler, and "车轱辘话".
- State claims directly. Avoid AI-like contrast templates ("不是 A，而是 B", "X，而不是 Y", "not A, but B"); use only for genuinely confusable concepts.
- No social-media or "internet essay" cadence: no hook lines, slogan-like contrasts, faux profundity, punchline fragments, or rhythm-first phrasing. State the subject, condition, evidence, result, and uncertainty directly.
- Remove empty rhetorical pivots and contrast glue ("才…", "不等于…", "不是…而是…", "看似…实则…"). Use them only when the contrast prevents a concrete misunderstanding; otherwise state the condition, consequence, or evidence boundary directly.
- Use natural human phrasing, not polished AI-style symmetry.
- Ban the Chinese word `边界` in headings and prose. Replace it with the concrete meaning needed in context, such as scope, supported claim, limitation, applicable condition, difference, or stop condition. When it appears as an explanatory label, remove the label and its attached commentary instead of renaming the label.
- Ban the phrase `不做什么` in headings and prose. Remove the label and the explanatory content introduced by it; do not replace it with another meta-label such as "limitation", "non-goal", or "scope" unless Qinning explicitly asks to retain that content.
- Unless necessary, do not proactively write 「不要…」 / "don't X" in replies or documents. State the positive action (what to fill, select, or do). This applies to all user-facing writing. Adjacent options a normal reader will not pick, and system-filled fields a normal reader will not edit, need no negative guard. A negative is warranted only when omitting it would leave a real, likely error that the positive instruction cannot disambiguate.
- Ban the stock phrase "一句话" in headings and prose (for example, "一句话主线", "一句话总结", and "用一句话概括"). Use the direct label or state the content directly.
- No meta or self-referential framing about the document or your own process (e.g. "这页只做一件事", "本节先讲…", "下面来说…", "this doc will…"), and no references to the document's own earlier versions or superseded drafts (e.g. "旧图", "之前那版", "原来的写法"). State the content directly as the current, standalone state — give the substance, not a description of what the page is doing or how it changed.

Formal declarative register (**high priority**, default for all semi-formal and formal writing, including research prose, technical documentation, analysis, reports, reviews, memos, plans, and slides). When the appropriate register is uncertain, use this style by default. Depart from it only for clearly casual conversation or when Qinning explicitly requests another style. Reference sample: a BUAA 组会 PPT template (`~/ppt-templates/references/buaa_forum_share/`) — bold blue lead-ins (背景：/问题：/不足：) followed by plain declarative prose. Seven positive rules:
- Complete written declarative sentences: subject and predicate intact, formal connectives (随着/因此/其中/然而). No subject-dropped fragments chained by dashes, no forced-casual短句.
- Evaluate by naming the specific gap as a negative statement ("缺少显式任务监督"、"尚未覆盖在线适应机制"). No stance words: 走通、扎实、方向成立、远未解决、吃…收益.
- Contrast in academic frames: "而我们关注…", "多为…，而非…", "但均基于…，尚未…". No personified antithesis.
- Verbs are technical terms (部署、注入、编码、分割、融合、推测), not colloquial ones (挂在…上、压成、抠出、扫一圈、猜、喂给).
- Slides carry no spoken-performance or navigation instructions (看三条证据、记住这个结构、这个数先记下), and no meta-navigation badges about the talk itself (【本次重点】、【思考落点】、本次不讲). Such pointers belong in speaker notes at most.
- Speaker notes and spoken scripts (讲稿 / 口述稿) follow `~/.agents/skills/academic-report-style/references/language.md` §1.6 (and §3 for self-explaining slide content): natural, speakable Chinese prose with substantive cross-slide transitions, page-type skeletons (e.g., overall objective → concrete actions → genuine difficulty for project/experience slides), expanded Chinese terms for unfamiliar English abbreviations, concrete factual descriptions over evaluative labels (e.g., naming the venue and topic rather than “顶会”), accurate work-share phrasing, and no slide walkthrough (“第一行是…”“标红部分…”), inventories, or source line.
- Audience-facing material never cites the author's local repo, file paths, or personal notes as sources (本仓库调研、见 research/….md) — the audience cannot resolve them. Cite the primary source (paper + section/table) or omit.

For templates and workflows:
- Minimize sections, fields, nesting, and steps.
- Remove sections that are usually empty or rarely read.
- Prefer checkboxes or compact status markers over long narrative status text.
- Avoid day-by-day schedules, risk-plan sections, and broad "next steps" unless requested.

## File Naming

Rules for every file an agent creates, renames, or moves, on any filesystem. Per-directory schemas: `~/Qbsidian/AGENTS.md` §文件命名规范.

- A name is a search key: include a token only if it will actually be typed into fd / Spotlight / Obsidian search. Chinese-primary; add English solely for tokens actually typed (invoice, id-card, VLA, paper short name). Never invent an English paraphrase of a Chinese title — `2026-09-01_soma_三维物体记忆如何注入VLA`, not `2026-09-01_soma-3d-object-memory-vla`. Never pinyin in place of Chinese (pinyin only where already established, e.g. stamps); never translate boilerplate (附件/扫描件/预备版).
- Keep each Chinese phrase one contiguous run — 实习证明, never 实习2026证明. A split phrase fails a single-phrase search.
- `_` between fields, `-` between words inside an English field; no spaces; never `\ / : * ? " < > |` or `# % & ? + ( )`; one dot for the extension (a decimal in an amount like 19.38元 is fine); lowercase extension.
- Leftmost field = sort key. Time-series files open with a zero-padded ISO date (YYYY-MM-DD / YYYY-Wxx / YYYY-MM); catalog items (stamps, evergreen notes) open with identity, no date.
- Files of one matter that are used together share the primary file's full name as prefix, appending only the distinguishing doc-type: `未报销_2026-08-26_<姓名>_G000_出发站-到达站_铁路电子客票_100.00元.pdf` + `…_100.00元_出差审批表.pdf`. ls then groups the set adjacently; a companion file never gets its own divergent stem (different date, reordered fields, shortened name).
- A file that leaves its folder (email, upload) must stand alone: date + <姓名> + matter + doc-type — `2026-09-02_<姓名>_助教申请表_v02.docx`. Never internal codes (EXX, track IDs) the recipient cannot resolve.
- Mutable status goes in a filename only for receipts under `Attachments/票据/` (closed prefix per vault spec; on change flip the prefix only, the rest stays byte-identical). Everywhere else status lives in frontmatter, never the filename.
- Versions only as `_v01`/`_v02` on drafts that genuinely coexist; the released file is the plain PDF with no version word. Never final / 最新 / 最终版.
- Do not batch-rename existing files/notes; the rules bind new content only. Rename vault files via Obsidian, or grep inbound `[[wikilinks]]` before `mv`.

## Shared Agent Instructions

- Keep stable cross-agent preferences in `~/AI_SHARED_MEMORY.md`, project-wide instructions in the project's `AGENTS.md`, and directory-specific instructions in a nested `AGENTS.md`. Keep agent-specific settings in that agent's configuration. Shared memory should stay minimal: retain essential recurring facts; record setup and troubleshooting details elsewhere.
- Maintain one canonical copy of each rule. Use the CLI's supported import mechanism or a symlink for shared content; use generated copies only where necessary. The `@path` import syntax is supported by Claude Code, not a universal Markdown include mechanism.
- Keep instructions concise and actionable: non-obvious conventions, required checks, and operational constraints. Put task procedures in skills and temporary progress in task records. An import organizes files but still loads their content into context.
- Use the exact filename `AGENTS.md`. Instructions in ancestor directories may apply to many projects, so keep project-specific workflows out of home-directory instruction files.

Claude Code support (verified 2026-09-23; v2.1.277+):
- Default **Project instructions** mode is `claude-md-or-agents-md`: load `AGENTS.md` when the working directory and its ancestors contain no project `CLAUDE.md`, `.claude/CLAUDE.md`, or `CLAUDE.local.md`. The user-level `~/.claude/CLAUDE.md` does not suppress this loading and continues to load alongside it.
- When both formats are needed, select `claude-md-and-agents-md` in `/config`, or keep a project `CLAUDE.md` with `@AGENTS.md` followed by Claude-specific instructions. Existing imports remain valid and are deduplicated.
- Native loading depends on the built-in `agents-md` plugin and feature-flag availability. Older versions, third-party-provider or telemetry-disabled sessions, and the first session after installation or upgrade may require the `CLAUDE.md` import. Keep compatibility imports where these sessions are used.
- Verify loaded files with `/memory` or `/context` on v2.1.280+. `AGENTS.override.md`, `AGENTS.local.md`, and `.agents/` are not native instruction-file locations for Claude Code.

Reference: https://code.claude.com/docs/en/memory#agents-md

## Shared Skill Installation

Single source of truth for skills used by more than one agent CLI: `~/.agents/skills/<name>` (one real directory). Agent-specific skills stay in that agent's own `skills/`.

Installing a shared skill:
- Codex, Grok, agy, opencode natively scan `~/.agents/skills` — no extra step. Never put a second copy in `~/.codex/skills`: Codex scans its own dir plus `~/.agents` without dedup, so a duplicate double-loads and wastes tokens.
- Claude Code personal skills are discovered in `~/.claude/skills`; symlink `~/.claude/skills/<name>` to `~/.agents/skills/<name>`. Project skills use `.claude/skills`; managed and plugin skills have their own locations. Native `AGENTS.md` support does not add `~/.agents/skills` discovery.

Discovery per CLI: Codex = `.codex/skills` + `.agents/skills` (no dedup); Grok = `.grok` + `.agents` + `.claude` + `.cursor`, deduped by name; agy/Antigravity (home `~/.gemini`, instruction file `GEMINI.md` auto-generated from this file) = `.agents/skills`; Claude = `~/.claude/skills` + project `.claude/skills` + managed/plugin locations (same symlink target loaded once); opencode = `.opencode/skill(s)` + `~/.claude/skills` + `~/.agents/skills`, deduped by name.
