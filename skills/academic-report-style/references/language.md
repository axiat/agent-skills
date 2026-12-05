# Academic and formal-report language

Use this reference for drafting, rewriting, and reviewing. The canonical register is defined in
`~/AI_SHARED_MEMORY.md`; this file turns it into an operational checklist for reports.

## 1. Formal declarative register

State the subject, condition, evidence, result, and uncertainty directly. Formal prose is precise and restrained; it does not perform
expertise through slogans, dramatic contrasts, or compressed terminology.

### 1.1 Complete written sentences

Report paragraphs normally use complete declarative sentences with an identifiable subject and predicate. Retain an object or
complement when its absence leaves the relation ambiguous.

Use formal connectives such as “随着”“因此”“其中”“然而” only when they express the actual relation. Do not chain subject-dropped
fragments with dashes or compress several claims into a sequence of noun phrases.

Check:

- What entity performs the action or carries the property?
- What exactly happens to that entity?
- Under what condition or comparison does the statement hold?
- Does the final clause still refer to the original subject?

A title, figure caption, table header, or interface label may be a noun phrase. Do not force every title into a sentence.

### 1.2 Specific evaluation

Evaluate by naming the observed gap or result:

- “缺少显式任务监督”;
- “尚未覆盖在线适应机制”;
- “论文仅报告仿真结果，未提供硬件实验”;
- “在当前预算下，两种方法的准确率差异小于一个百分点”。

Avoid stance words and performance language such as “走通”“扎实”“方向成立”“远未解决”“吃……收益”“效果很好”“非常强大”。
Replace them with the property that justifies the evaluation.

### 1.3 Academic contrast

Use contrast to define a real distinction: “而我们关注……”“多为……，而非……”“但均基于……，尚未……”。 Keep the compared objects,
conditions, and evidence aligned.

Do not use personified antithesis or reflexive “不是 A，而是 B” as a default rhythm. State the positive claim directly when no concrete
misunderstanding needs to be prevented.

### 1.4 Technical verbs

Use verbs that name the actual operation: 部署、注入、编码、分割、融合、推测、测量、标定、解耦、调度、聚合、校验、复算。

Replace colloquial operations such as “挂在……上”“压成”“抠出”“扫一圈”“猜”“喂给” with the actual mechanism. Do not substitute a
more specialized verb that describes a different operation.

### 1.5 No presentation navigation or meta-framing in formal prose

Remove instructions whose only function is to manage attention, describe the document's own performance, or refer to earlier drafts:
“看三条证据”“记住这个结构”“这个数先记下”“本页只做一件事”“下面来说……”“旧图”“之前那版”“原来的写法”。On slides, also remove
meta-navigation badges and inferred labels such as “【本次重点】”“【思考落点】”“本次不讲”“论证”“官方”。

Self-reference also includes two subtler forms that must be removed:

- **Chapter/slide number pointers in technical prose or slides**: replace “承接第 02、04 章”“第 04 章约束” with the actual upstream system or object (e.g., “获准程序”“安全阈值”).
- **Structural-count self-reference**: do not count the layout blocks the reader can already see (e.g., “分解为四个阶段与三项支撑”“包含以下三个模块”). State the mechanism or let the diagram show the structure directly.

Replace meta-openings such as “本节先讲……” directly with the substantive claim or topic sentence; keep a structural signpost only
when it expresses a real logical transition across sections.

### 1.6 Speaker notes and spoken scripts (讲稿 / 口述稿)

Speaker notes and spoken rehearsal scripts are **natural, speakable formal Chinese prose** about the subject:

- **Speakable syntax — never compress verbs**: write complete spoken clauses with full verbs, explicit subjects/objects, and natural transitions. Do not compress actions into telegraphic 2–4 character fragments, chain abbreviated verb phrases with `、` (for example, avoid “核验执行许可、加载安全阈值、越限即停” or “完成搬运、对准、下压、贴合、归档”), or hide compressed actions behind empty light verbs such as “完成/实现/开展 + 压缩动宾短语” (for example, write “先移动到目标工位，再抓取样件” rather than “完成跨工位移动与样件抓取”). Every spoken sentence must pass a read-aloud check as natural spoken Chinese.
- **Core-first explanation for technical choices and deliverables**:
  - For a **technical choice** (algorithm, framework, controller), lead with (1) what it is (core mechanism), (2) why it fits the scenario, and (3) its key advantage or trade-off. Do not bury the core point under peripheral preconditions or step-by-step operational trivia (such as “确认视野无遮挡” or “先移至夹具上方”).
  - For a **system integration or deliverable page**, lead with the core engineering problem, the main architectural idea, and what artifact is produced and delivered downstream. Do not recite component lists, table fields/columns, or illustrative sample IDs (such as `B-01`, `B-02`) as a mechanical inventory.
- **No layout narration or source lines**: do not inventory visual elements, components, or repositories, do not append a source line, and do not narrate “第一行是……”“标红部分……”. Name a figure only while citing its content.

### 1.7 Audience-resolvable citations (manuscripts vs. slides)

- **Written reports and manuscripts**: cite papers, standards, official documents, datasets, or source code in the requested citation format. Local repositories, private notes, and file paths can guide retrieval but cannot serve as audience-facing evidence.
- **Slides**: never place source lines, citation footnotes, or provenance labels on slide canvases. Keep citations in the written manuscript or task evidence notes.

## 2. Grammar and sentence relations

### 2.1 The subject must perform the predicate

Incorrect: “演示未报告硬件延迟。”

Correct: “论文仅给出演示，未报告硬件延迟。”

A demonstration, table, figure, or experiment does not automatically inherit the actions of its authors. Use “论文报告”“表 2 列出”
“实验显示” according to what the object actually does.

### 2.2 No silent subject switching or dangling opening clauses

When the second clause changes subject, name the new subject or split the sentence. Check especially sentences containing “通过”
“从而”“并”“同时”“因此” as well as temporal or conditional opening clauses (“……之后”“当……时”“在……条件下”).

Pattern 1 (hidden subject switch to an observed result): “系统聚合消息并完成投票，显著降低了计算量。” The second clause may be an observed result rather than an action
performed by the same operation. Write the mechanism and measured result separately when their relation needs evidence.

Pattern 2 (dangling opening clause + meta-subject switch): “安全模块审核放行实验任务单之后，这一部分主要说明机器人如何在实验台上完成测试。” The opening temporal clause belongs to a technical actor (“安全模块”), while the main clause jumps to a document meta-subject (“这一部分主要说明……”) that cannot stand in temporal succession to the action. Keep the technical actor as the main-clause subject: “执行程序通过安全审核后，机器人系统负责在真实实验台上完成散热样件的安装与测试。”

### 2.3 Clear pronouns and references

“Its”“该”“其”“这一”“上述”“前者”“后者” must have one unambiguous referent. Repeat the noun when several systems, methods,
experiments, or claims intervene.

Avoid “前者／后者” in long or multi-item comparisons. Name the methods directly.

### 2.4 Modifier scope

Check which noun a modifier describes and which clause a condition governs. Long chains of “的” often hide relations. Split the chain
into a definition, mechanism, or condition.

Do not move a qualifier such as “在相同预算下”“仅”“主要”“分别” to a position that broadens or narrows the original claim.

### 2.5 Comparison objects must align

Comparisons must use the same metric, task, budget, dataset, aggregation rule, and experimental condition when the sentence claims a
difference. If only one condition differs, name it. If the comparison is not controlled, describe the observed values without a causal
conclusion.

Avoid comparing a method with a framework, a component with a full system, or an averaged score with a single-task score.

### 2.6 Parallelism follows meaning

Parallel grammatical forms are useful only when the content is genuinely parallel. Do not shorten or distort terms to make rows,
bullets, or headings look symmetrical. Semantic precision and intelligibility outrank visual or rhetorical symmetry.

### 2.7 Long sentences

Split a sentence when it contains multiple independent claims, a hidden subject change, several nested conditions, or more than one
causal step. Do not split a compact mechanism merely to make sentences short.

### 2.8 Surface accuracy (typos, missing characters, and truncated words)

Verify every edited span for typos, missing characters, truncated terms (for example “异常回退分” missing “支”), and broken punctuation. Surface defects in deliverables are always `需修`.

## 3. Semantics and terminology

### 3.1 Ordinary Chinese word sense

Use words in their established Chinese sense. Replace terms that require private context to decode. Expand compressed coinages into
the object, function, condition, and gap they describe.

Examples:

- “参考应用” → “示例应用”, when the source means an example application;
- “性能基准” → “评测基准”, when the source means an evaluation benchmark;
- “Developer resources” → “开发者资源”, not “开发资源”。
- **严禁自造四字格或生硬压缩词（严重违反 / `需修`）**：禁止为追求紧凑、对称或「像术语」而把动宾、偏正短语硬压成领域内并不存在的生造复合词或缩略词。此类造词会破坏中文自然语感、掩盖真实机制，属于**严重缺陷**，必须直接展开为自然的完整表达：
  - 例：「多外形抓取」→「抓取不同外形的样件」；
  - 例：「精密贴合」→「把样件平稳安装到位并使底面贴紧热源」或「精细安装」；
  - 例：「柔顺调姿」→「顺着受力方向自动调整姿态」；
  - 例：「跨外形粗搬运」→「搬运不同外形的样件」；
  - 例：「热测」「精停」「测后」「翅片几何」「留档剔除」→ 分别展开为「散热测试」「精确停靠」「测试后」「散热样件外形」「保留原始记录并排除在比较之外」。
  - 判定标准：如果一个二至四字压缩词或四字短语既不是标准中文词，也不是该学科文献中稳定通用的固定术语，而是写作时临时拼凑出来的压缩标签，一律判定为严重违反（`需修`）并展开重写。

Label a component by its actual role: 运行框架、系统软件、计算硬件、通信协议、决策模块. Do not repeat a vendor or project prefix already
carried by the heading unless needed for disambiguation.

### 3.1a Chinese parallel-item punctuation

中文并列项之间统一使用中文顿号（`、`），不使用西文中点（`·`）或随意的斜杠分隔（例如在标题或名词性标签中写“跨工位移动、样件安装、散热测试”，不写“跨工位移动 · 装夹 · 热测”）。中点仅用于英文短语分隔或全稿既定的元数据栏（如“章节 · 汇报人”）。在正文和口述稿中，连续动作或完整事件仍应写成完整分句，避免用顿号堆叠压缩动词短语。

### 3.1b Audience-calibrated terminology (avoid unnecessary out-of-domain jargon)

Match lexical specificity to the target audience's discipline (identified in the task frame). Retain domain terms that are load-bearing for the technical argument, and replace unnecessary shop-floor or out-of-domain jargon with ordinary Chinese when no technical accuracy is lost.

- Example (presenting a robotics chapter to a computer-science audience): prefer “安装”“测试位置”“测试区域”“原定轨迹” over mechanical-engineering jargon such as “换装”“装夹”“预装夹位”“夹具”“风道”“名义轨迹”, unless the specific mechanical distinction is central to the point being argued.
- When an out-of-domain term is genuinely required by the mechanism (for example “接触热阻” or “导纳控制”), keep the term and state its concrete physical role in plain language on first use.
- Any explicit terminology preference or domain-jargon constraint stated by the user takes precedence and is treated as a mandatory rule (`需修` if violated).

### 3.2 Faithful translation

Translate from the source's meaning and context, not from isolated word frequency. Preserve distinctions such as evaluation versus
performance, capability versus reported demonstration, framework versus operating system, and latency versus throughput.

Keep an established English term or abbreviation when it is clearer to the intended audience. At first use, provide a Chinese
explanation or expansion when the audience may not know it; afterwards keep one form.

### 3.3 One concept, one name

Establish one canonical name for each concept and use it across the abstract, body, figures, tables, conclusion, slides, and notes.
Do not alternate between near-synonyms for stylistic variety.

Check especially:

- 共享记忆 / 共享状态 / 全局记忆;
- 通信开销 / 消息成本 / 协作成本;
- 中心协调 / 集中协调 / 中央控制;
- 观测时效 / 状态新鲜度 / 信息实时性.

These are not automatically synonyms. Choose the term that matches the defined concept, then keep it. If two concepts differ, define
the difference instead of merging their names.

### 3.4 Terms are defined before reliance

As general academic-writing guidance (not a rigid rule from the upstream style sources), define an unfamiliar term's role and context
before relying on it in later analysis.

Avoid introducing non-standard acronyms that are rarely reused. Retain source terminology unless a local terminology list says
otherwise.

## 4. Claims, evidence, and degree

### 4.1 Match claim strength to evidence

Choose degree words from the evidence. Do not strengthen “suggests” into “proves”, weaken a measured result into a vague impression,
or turn a single-system observation into a general claim.

A statement that holds for one system names that system. An unnamed example reads as a general claim.

### 4.2 Unreported is not absent

When a paper or project does not report a capability, experiment, or mechanism, write “未报告”“未给出”“尚未覆盖于本次评估” as
appropriate. Claim that the capability itself is absent only after checking the relevant primary sources and finding evidence of absence.

### 4.3 Conditions travel with the claim

Retain task, dataset, model, baseline, budget, sample size, aggregation, and evaluation conditions when they are necessary to interpret
the result. They may be stated once at paragraph or table level instead of repeated in every sentence.

### 4.4 Observation, derivation, and inference

Distinguish:

- reported observation: the source directly states or measures it;
- recomputation or derivation: the report calculates it from identified source values or assumptions;
- interpretation: the author explains what the observation implies;
- proposal or recommendation: the author argues what should be done.

Use wording that makes each category clear. A derived number must retain its inputs and assumptions nearby.

### 4.5 Necessary limitations

Keep limitations that affect validity, interpretation, applicability, research design, safety, or correct use. State them once in the
appropriate location. Replace defensive repetition with a positive scope statement when the scope itself is known.

### 4.6 Plain mechanism

Replace opaque process wording with the mechanism and consequence. Prefer “运行时不自动检查匹配” to a vague expression such as
“兼容性需部署者对照元数据核查”, when that is the actual operation.

## 5. Paragraphs and connections

### 5.1 One paragraph, one main job

A paragraph may define, explain a mechanism, compare evidence, interpret a result, or qualify a claim. Avoid combining several jobs
unless they form one short, continuous reasoning step.

A common full sequence is:

1. state the paragraph's claim;
2. provide the evidence or mechanism;
3. explain how the evidence supports the claim;
4. state the consequence for the report's argument.

Short paragraphs may contain only the steps that add information.

### 5.2 Topic sentences carry content

A topic sentence names the object and point of the paragraph. Replace “下面分析该方法的不足” with the actual limitation. Replace
“值得注意的是” with the observation itself.

### 5.3 Connectives express actual logic

- “因此”“所以”“从而”“因而”“故”“由此可见” mark a **strictly entailed consequence**: check that the premise covers every element of the conclusion. If the conclusion introduces an extra component, layer, or wider scope not entailed by the premise (for example, “单一算法很难同时覆盖三类任务，因此系统按能力划分为四个层次”，where the fourth layer is the OS and hardware rather than an algorithmic capability), the causal connective is invalid (`需修`). Either restrict the conclusion to what the premise entails, or explicitly bridge the added factor (“因此我们在算法侧按能力拆分，并结合底层系统与硬件，将整套架构划分为四个层次”).
- “然而” marks a genuine tension or contrast;
- “同时” marks compatible coexisting facts, not an arbitrary addition;
- “此外” adds information that belongs to the same argument;
- “例如” introduces a real instance of the preceding claim.

Delete connectives added only to make unrelated sentences appear coherent. Reorder or rebuild the paragraph when the logic is missing.

### 5.4 Mechanism, core rationale, and abstraction level

Explain what the system or method is and how it works before stating its significance. Significance must cover a substantial part of
the object or page, not elevate one minor implementation detail. For slides, never fill in a page's significance on your own
initiative; propose candidates and obtain user confirmation.

A component inventory is not a summary. A single feature copied from documentation is not necessarily the system's main contribution.

Match abstraction level to section scope and keep the core point in the foreground:
- **Overview sections and architecture slides** state module roles, capabilities, and mechanism categories (for example “触发安全阈值或发生执行异常时立即停机”), rather than enumerating granular failure modes or low-level action steps (such as “样件编号不符” or “移至测试位置上方”).
- **Detail sections, module pages, and spoken scripts** still lead with the core substance—for a technical choice, what it is, why it fits, and its advantage; for an integration/deliverable page, the core engineering problem, architectural idea, and delivered artifact—rather than burying the main idea under peripheral preconditions, table-field recitations, or illustrative sample IDs.

### 5.5 Cross-section technical mechanism consistency and companion-view sync

Descriptions of how modules interact, hand off control, or transform signals must remain technically consistent across all sections, slides, equations, diagrams, and companion views in the same document.

- **Inspect actual equations and diagrams before wording handoffs**: do not infer stage handoffs from slide titles alone. For example, if one page's control equation defines admittance control as adding a force-driven pose correction $\Delta x$ onto the nominal trajectory, the preceding page must not describe an incompatible exclusive “移交控制权” that implies discarding the trajectory input; describe the actual phase transition accurately (e.g., “切入接触柔顺控制阶段，结合力反馈完成最后几厘米的下压”).
- **Verify operating regimes across levels**: check frequencies, isolation layers, inputs, and outputs across overview and detail sections so that no module is assigned contradictory roles or operating regimes.
- **Synchronize companion views on revision**: when revising a mechanism, term, timing, or scope in body/spoken text, update all companion views in the same document (abstracts, cue cards, summary tables, section headings, word/time estimates, and QA tables) so no stale contradiction remains—while preserving any user-locked wording.

## 6. Density and concision

### 6.1 Remove repetition

State each point once at the appropriate level. Abstracts, introductions, and conclusions may serve different functions, but they must
not recycle the same sentence with minor substitutions.

- **No repeating content owned by adjacent chapters or co-speakers**: in a multi-chapter report or team presentation, identify what neighboring chapters or speakers own before drafting. State only the brief handoff interface (what artifact is received or delivered) and omit restating checks, constraints, or mechanisms owned elsewhere (for example, do not re-explain authorization verification, safety-threshold loading, or limit-exceeded shutdown procedures in an execution chapter when a dedicated safety chapter already owns them).
- **No re-introducing a shared running example**: once a report or deck establishes its shared task or running example at the outset (e.g., “以材料散热结构筛选为例”), later sections and slides enter the concrete object directly without reopening with “以……为例”.
- **No mandatory wrapper restatements on slides**: bullets, top lead-ins, bottom banners, side panels, captions, and table titles must carry distinct information rather than restating one another. Delete any top lead-in or bottom summary that merely paraphrases the composition, inputs/outputs, or flow already visible in the figure or table; retain a closing statement only when it adds non-visual substance (physical causality, method limitation, handoff condition, or system-level consequence).

### 6.2 Remove filler and rhetorical glue

Delete empty pivots and contrast glue such as “才……”“不等于……”“看似……实则……” when no concrete misunderstanding is being resolved.
Remove “值得注意的是”“众所周知”“不难发现”“从某种意义上说” unless the phrase adds a necessary logical qualification.

### 6.3 No decorative jargon

Avoid jargon used as framing rather than explanation, including “心智模型”“mental model”“赋能”“闭环”“第一性原理”“抓手”。 Explain what
the thing is and how it works.

### 6.4 No social-media cadence

Avoid hook lines, slogan-like contrasts, faux profundity, punchline fragments, exaggerated triples, and rhythm-first phrasing. Formal
reports gain authority from precise claims and evidence.

### 6.5 Avoid stock meta-labels

Follow the canonical source's current restrictions, including its treatment of “边界”“不做什么”“一句话” and unnecessary “不要……”
phrasing. Use the concrete meaning—scope, supported claim, limitation, applicable condition, difference, or stop condition—only when
that content itself is necessary.

### 6.6 Natural phrasing

Prefer natural human syntax to polished AI-style symmetry. Do not produce neat triples, antithetical pairs, or evenly sized paragraphs
when the content does not require them.

## 7. Titles, captions, tables, and lists

- Titles and section headings name the subject or claim category without narrating the document. Restrict “从 A 到 B” titles to a single entity progressing along one continuum (e.g., coarse to fine, simulation to hardware); never pair an input and an output or two distinct objects into a decorative “从 A 到 B” title (e.g., “从获准程序到可信记录”). Name the core object directly as a noun phrase.
- Figure captions identify what the figure shows and any condition needed to read it. Prefer a concise noun phrase; do not merely
  retell visible layout, and on slides do not retell the process already shown in the figure.
- Table headers name dimensions precisely and avoid repeating the same filler word across adjacent columns.
- Bullets in analytical prose are complete statements when they describe mechanism, evidence, or consequence.
- Labels and noun-phrase titles remain concise; full sentences are reserved for content that asserts a relation or result.
- Use a list when items share a real dimension; prefer a paragraph when sequential reasoning or causality matters.

## 8. Final language checklist

1. Subjects, predicates, objects, pronouns, and modifier scopes are clear; no dangling opening clause, meta-subject switch, typo, missing character, or truncated word remains.
2. No hidden subject switch or misaligned comparison remains.
3. Terms have ordinary, source-faithful meanings, one canonical form, and audience-appropriate specificity (no unnecessary out-of-domain jargon).
4. Zero AI-coined compressed four-character compounds or unnatural ad-hoc 2–4 character compressions remain (`需修`).
5. Technical verbs describe actual operations; spoken scripts and speaker notes pass a read-aloud check with natural, uncompressed verbs (no telegraphic `、` stacking or light-verb + compressed-phrase chains).
6. Causal connectives (`因此`/`所以`/`从而`/`因而`/`由此可见`) satisfy premise-conclusion scope coverage; all connectives encode real relations.
7. Core mechanism, design rationale (what/why/advantage), and delivered artifact lead each section/page rather than peripheral checks, component lists, or field/ID inventories.
8. Cross-section and cross-slide technical mechanisms agree with neighboring equations, control laws, and diagrams, and all companion views (headings, cue/summary tables, timings, QA) are synchronized.
9. Claims preserve evidence strength and conditions; unreported evidence is not treated as proof of absence.
10. Paragraphs have one job and substantive topic sentences; titles, captions, bullets, and notes follow their own genres.
11. Intra-document repetition, adjacent-chapter/co-speaker overlap, filler, decorative jargon, canned contrast, and self-navigation are removed.
12. Necessary limitations and uncertainty remain precise, and the revision introduces no new factual claim.
