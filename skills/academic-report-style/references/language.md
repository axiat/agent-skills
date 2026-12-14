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

Report chapter and section headings and running heads must use the noun phrases specified in §7. Figure captions, table headers and interface labels may use noun phrases.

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

### 1.5 No presentation navigation or meta-framing in written prose and slide canvases

In written reports and on slide canvases, remove instructions whose only function is to manage attention, describe the document's own performance, or refer to earlier drafts:
“看三条证据”“记住这个结构”“这个数先记下”“本页只做一件事”“本节先讲……”“下面来说……”“旧图”“之前那版”“原来的写法”。On slides, also remove
meta-navigation badges and inferred labels such as “【本次重点】”“【思考落点】”“本次不讲”“论证”“官方”。

Self-reference also includes three subtler forms that must be removed:

- **Chapter/slide number pointers substituting for technical objects in prose or slides**: replace bare structural pointers such as “承接第 02、04 章”“第 04 章约束” with the actual upstream system or object (e.g., “获准程序”“安全阈值”). Formal cross-references to specific sections, figures, tables, or equations (`见 3.2 节`、`表 4.1`、`式 (3.1)`), chapter-mapping columns in introductory overview tables (`对应章节`), and primary-paper locators (`原文 Fig. 3`、`文献 [12] §4.2`) remain valid.
- **Structural-count self-reference on visual layouts**: on slide canvases or figure walk-throughs, do not count layout blocks the reader can already see (e.g., “分解为四个阶段与三项支撑”“包含以下三个模块”); state the mechanism or let the diagram show the structure directly. In written report prose, stating a substantive count of research questions (§3.4), analytical taxonomy layers (“本文将这些机制划分为三个层次”), or numbered comparison principles (“从以下四个方面比较现有研究的实验设置与结果”) immediately before developing them is valid and distinct from layout-block counting.
- **Directory/roadmap previews in chapter and section openings (`需修`)**: do not spend a chapter or section opening reciting what subheadings already display (`本章首先针对……依次考察……；其次针对……分析……；最后进一步考察……`, `本节依次区分 A 与 B 两类情形`, `在[小节标题]层面，需考察/分析/探讨……`). Open directly according to the chapter's genre (`structure.md` §2.4): state a concrete task tension or literature contrast for task-comparison and problem-driven synthesis chapters, formal setup/assumptions and target properties for theoretical/derivation chapters, sampling/inclusion conditions and estimands for observational/time-series/meta-analytic chapters, or operational constraints and design objectives for engineering design chapters, together with the analytical basis needed for that chapter.

In written prose and on slide canvases, replace meta-openings such as “本节先讲……” and TOC-preview paragraphs with the genre-appropriate opening problem or formal/observational/design premise and governing analytical basis (§3.4, `structure.md` §2.4). In **speaker notes and spoken scripts**, brief macro-section signposts at section openings (such as “下面汇报我的求职规划。”“首先介绍我的背景。”“下面介绍目标职业的核心需求。”“下面依次介绍具体经历，先看……”) are natural spoken transitions permitted by `AI_SHARED_MEMORY.md`; slide-layout walkthroughs (“第一行是……”“左侧卡片是……”“标红部分……”“看三条证据”) and exam-answer labels (“对照岗位要求……”) remain forbidden in speaker notes as well.

### 1.6 Speaker notes and spoken scripts (讲稿 / 口述稿)

Speaker notes and spoken rehearsal scripts are **natural, speakable Chinese prose** about the subject, written for immediate auditory comprehension rather than visual scanning:

- **Separate slide-canvas precision from spoken narrative arc (画布细节承载与口播高层主线分工)**:
  - Slide canvases carry fine-grained precision: subsidiary sub-metrics (such as unit-test coverage % alongside a headline release scale), complete multi-card enumerations, parenthetical subtitle scope tags, complete test or applicability conditions, and low-level protocol or implementation details.
  - Spoken prose operates at listening speed and keeps the high-level arc:
    - **Keep cover and opening introductions compact**: state greeting, identity, and clean topic or role title without repeating parenthetical subtitle breakdowns that a later slide unpacks.
    - **State technical resource benefits formally and preserve sole/primary quantitative results**: express resource optimizations in formal spoken Chinese (`压缩固件体积`、`节省片上内存占用`, never casual slang like `省内存`). Omit secondary sub-metrics only when a stronger headline metric already anchors the slide; when a verified figure on the slide or source is the sole or primary quantitative result for that page or module, retain the concrete figure in speech (`同时节省了 50% 的 RISC-V 内存占用`), without inventing numbers absent from sources.
    - **Sample multi-card enumerations with `等` and drop adjacent-sentence lexical echoes**: when an overview slide displays 3–4 parallel cards, name 2–3 concrete technical items closed with `等` rather than reading every card label or abstract organizational bucket aloud; across consecutive spoken sentences, omit redundant example items that echo words just spoken in the preceding sentence (e.g., after `目标是让质量检查可靠、不被绕过`, write `定位修复了并发重复写入等隐蔽漏洞` without repeating `和检查绕过`).
- **Distinguish spoken phrasing from slide shorthand (画布书面简写与口播自然语体分离)**: slide canvases may use compact terminology and common written shorthand, whereas spoken prose must read aloud as natural spoken Chinese while keeping core technical verbs accurate (部署、注入、编码、分割、融合、调度、校验等):
  - Replace stiff written contractions or compressed bench-test shorthand with natural spoken phrasing matching the source's actual state (e.g., `无` → `没有`, `至` → `到`, `亟需` → `很需要` / `迫切需要`, `后轮架空` → `架起后轮`, adding bench-test completion only when the source confirms that test was completed), keep natural perfective aspect markers (`了`) on completed milestones, and separate distinct validation stages into clauses with valid human/system subjects (`先在室内架起后轮完成台架测试，随后在测试场地完成了自动驾驶实车验证`, rather than subsuming bench testing under `实车验证` or making an activity noun like `现场自动驾驶` the subject of `完成了实车验证`).
  - Split long pre-nominal modifier chains (`……的……的……`) into natural sequential clauses so listeners can parse them in one pass, and retain natural spoken pronouns, progressive markers, and deictic transitions (`现在正在研究……`、`我在……`、`这里，难点是……`、`我已经完成……`、`一套是……；一套是……` for two parallel items; `开发中，我还定位出……` when adding an extra discovery) rather than clipping subjects or counting items stiffly (`三方面还有差距`).
  - Remove uncontextualized synonymous overlays when the source has no coexisting versions to distinguish (e.g., replace opaque `V2 重构` with `重构`, whereas when `V1` and `V2` genuinely coexist and only `V2` was refactored, state the version scope explicitly such as `针对第二代系统的重构` / `对 V2 版本的重构`) and name concrete systems, platforms, or roles on first mention rather than vague category paraphrases.
  - **Keep full, uncompressed verbs in action sentences**: write complete spoken clauses with explicit subjects/objects and natural transitions. Do not replace technical action sentences with telegraphic 2–4 character fragments chained by `、` (e.g., avoid “核验执行许可、加载安全阈值、越限即停” or “完成搬运、对准、下压、贴合、归档”) or coined compressions; a brief upfront workflow-stage scope overview naming standard phases before `这一整套流程` (followed by full-verb sentences detailing what was built) and established multi-noun engineering phrases (`整机部署联调`、`端侧推理优化`) remain valid. Every spoken sentence must pass a read-aloud check.
- **Prioritize immediate listener comprehension (以听众即时听懂为最高标准)**:
  - **Calibrate English terms, abbreviations, and technical glosses**: written reports and slide canvases may retain established English abbreviations broadly (§3.2), whereas spoken delivery gives listeners no visual backtrack:
    1. **Filter secondary stack/sub-metric tokens by canvas-vs-spoken role**: when a library/framework name, binary format, wire protocol, bus standard, or sub-category breakdown (`TensorRT / ONNX`, `ELF`, `RSP`, `objcopy`, `Tracepoint`, `JsonLogic`, `CAN`, or sub-counts folded into a headline total) is only a **secondary implementation detail rather than the primary object of the slide or talk**, leave it on the slide canvas and state the functional capability or aggregate metric in speech (`端侧推理优化`, `底盘控制驱动`, `跨核日志展示系统`, `段对齐缺陷`, `七百多个应用`); retain technical names in speech whenever they identify the core research or engineering object being analyzed.
    2. **For concepts actually spoken, choose Chinese vs. English by auditory recognition for the audience**: **expand** workflow or delivery shorthand whose concise Chinese form is smoother and clearer by ear, matching the source's exact referent (`CI` → `持续集成`, adding `平台` or `流水线` only when the source confirms a platform or pipeline; `OTA` → `远程无线升级`, retaining remote wireless delivery rather than broadening to all `系统升级`); **retain** foundational CS, systems, or robotics identifiers that technically trained listeners parse faster in English than via Chinese circumlocution (`DAG`, `gdb` / `gdb-stub`, `IMU`, `GNSS`, `RISC-V`, `ARM`, `AI`, `GPU`, or `ROS 2` when ROS itself is the spoken subject) as well as established venue, model, or hardware proper names (`IJCAI`), optionally paired with a short Chinese category noun (`DAG 数据结构`, `gdb 风格的调试能力`, `雷达、IMU 和 GNSS 的多路数据`) rather than replacing the term with a verbose multi-clause paraphrase.
    3. **Gloss only genuinely unfamiliar terms, never self-explanatory domain vocabulary**: provide a plain Chinese gloss when a project-internal or cross-discipline term would otherwise be opaque to the stated audience, and never prepend patronizing baby-talk explanations to standard technical terms that CS, engineering, or review-panel listeners already understand (e.g., say `端侧推理优化`, never `让模型本地跑得快的端侧推理优化`).
  - **Avoid mechanical entity-list recitation and secondary tooling trivia**: do not rattle off four or five organizations, teams, or secondary internal modules in sequence in speech (summarize by role or name only the one or two most representative entries; complete module diagrams/tables on a slide canvas that serve architectural explanation remain valid); omit secondary implementation tools or internal environment labels unrelated to the main thesis that carry no meaning for the audience (e.g., `JsonLogic`, `FAT/Mirror`).
  - **State actual work share and counterpart ownership accurately**: when describing one project inside a full-time role, reflect its true share of the job (e.g., “我工作的一部分是持续集成平台的重构”); when reporting cross-organization or external handoffs, name the specific counterpart organization when bare “团队” would be ambiguous (e.g., “上报芯片厂商工具链团队”).
  - **Keep spoken grammar, verb selection, and noun-head collocations exact**:
    - Spoken sentences obey the same subject-predicate precision as written prose (e.g., “目标岗位的需求覆盖……” rather than “目标岗位覆盖……”; after an existential `有` clause such as “制造和物流等行业有许多劳动密集型工作和较为危险的工作”，supply an explicit anaphoric subject “这些场景对机器人作业提出了需求” rather than dropping the new subject; name a concrete tool or actor rather than an abstract action noun as subject of `支持了……`, e.g., “一套是 gdb-stub 调试代理，为新核心支持了 gdb 风格的调试能力”).
    - **Prefer `使用` / `采用` for self-coded data structures and algorithms in speech, reserving `借助` for external leverage**: in spoken engineering prose, prefer `使用` or `采用` for data structures and algorithms directly implemented by the speaker (`使用 DAG 数据结构设计算法`), while using `借助` for external agents, companion hardware cores, or auxiliary platforms (`借助机器人来完成`、`借助带操作系统的 ARM 核`); established mathematical/theoretical collocations in written academic prose (`借助李雅普诺夫函数`) remain valid.
    - **Retain idiomatic noun heads and verify shared-head coordination collocations**: keep required noun heads rather than truncating verbs or modifiers into bare objects (`从……招聘启事来看`、`完成……系统集成验证工作`、`学习……推理优化技术`, §2.6).
- **Substantive transitions, concrete motivation, and accurate connectors (跨页衔接、具体场景切入与真实逻辑连接)**:
  - Bridge every cross-slide topic shift through a substantive link (`围绕这一方向……`、`开学读博之后我主要研究……`、`系统迭代离不开工程基础`) or, at macro-section openings, a concise spoken signpost (`首先介绍我的背景。`、`下面介绍目标职业的核心需求。`、`下面依次介绍经历，先看……`), never leaving an abrupt unbridged cold cut across slides or relying on `｜` to mask one.
  - Motivate research or engineering directions with **concrete real-world tasks and working conditions** matched to the source's task goal (e.g., “当前，制造和仓储等行业存在大量劳动密集型作业和危险作业，部分工序需要由机器人替代人工完成”, or “……提出了机器人辅助作业的需求” when the source specifies assistive operation) rather than rhetorical self-explanation (`之所以……是因为……`) or abstract industry clichés (`从实验室演示走向稳定部署`).
  - Remove exam-answer framing such as “对照岗位要求……”. Recount chronological experience in real temporal order rather than parallel boilerplate such as “一方面……另一方面……”; conversely, connect parallel responsibilities within one role using additive connectives (`并`) rather than fabricating a sequential `先……再……` order. For future or post-hire plans, include explicit prospective verbs or modals (`入职后，我计划先独立承担……`、`后续会进一步加强储备`) rather than stating future roles as bare declarative facts.
- **Follow the page-type spoken skeleton matched to the page's rhetorical role (按页面承担的论证任务选择单页骨架，而非仅凭标题字面归类)**:
  - **Project, engineering, or personal-experience page** (including personal or project engineering-integration and field-testing experience pages):
    1. Bridge from the preceding page, then establish the overall system/project mission and personal end-to-end workflow scope (varying goal phrasing naturally across consecutive slides instead of repeating `目标是……` on every page).
    2. Group joint core technical actions under one explicit subject before stating their shared engineering effect (do not insert the effect after the first action and leave the second action dangling).
    3. State each module's primary functional mechanism before its quantitative or resource benefit (`支持……经共享内存传给 ARM 核输出，同时节省了 50% 的内存占用`), name the target beneficiary explicitly on adaptations (`为新核心支持了……`), and follow with the headline deliverable/scale.
    4. Point out a genuine difficulty briefly only when one actually exists (avoid unframed chronological activity logs and manufactured difficulties).
  - **Research or in-progress method page**: open with a **plain umbrella concept** (e.g., “机器人的记忆系统”) before introducing specialized mechanism names (“共享技能与情景记忆”“双层记忆构想”), then present the core bottleneck, mechanism design, and—when verifiable validation progress exists in the source—current validation progress; describe mechanism endpoints by their **actual technical carrier and function** rather than pointing back to an internal diagram box label (“巩固回慢层”), and when contrasting two complementary mechanisms in speech, optionally close each dense mechanism clause with a brief conceptual role anchor (e.g., `……完成“记忆”；……完成“学习”`) so listeners grasp the functional division immediately.
  - **Technical-choice page (algorithm, framework, controller)**: lead with (1) what it is (core mechanism), (2) why it fits the scenario, and (3) its key advantage or trade-off. Do not bury the core point under peripheral preconditions or step-by-step operational trivia (such as “确认视野没有遮挡” or “先移动到夹具上方”).
  - **System-architecture integration or downstream-deliverable specification page** (pages presenting a system's architectural design, module interface, or downstream deliverable specification, as distinct from personal project-experience narratives): lead with the core engineering problem, the main architectural idea, and what artifact or interface is produced and delivered downstream. Do not recite component lists, table fields/columns, or illustrative sample IDs (such as `B-01`, `B-02`) as a mechanical inventory.
  - **External system-survey page**: retain the three-paragraph expert-report skeleton (system positioning and target users → “在技术实现上” one representative mechanism → core focus).
  - **Academic-talk page**: retain the established research-question, method, supporting evidence (formal proof/derivation, experimental measurements, or statistical estimates matched to the study's method), and implication chain.
- **Describe concrete facts rather than evaluative labels (客观描述事实，替代评价性标签)**: report verified results with concrete venues, topics, industrial platforms, role titles, artifacts, or measured outcomes instead of prestige or evaluative labels (for example, say “本科在 IJCAI 发表过视频目标分割论文” rather than “本科发表过人工智能顶会论文”, and name concrete platforms and roles on first mention), and omit self-deprecating or weakening qualifiers (state “发表” directly instead of “合作发表” when author-order breakdown is not requested). When a setting specifically asks for individual scope or authorship rank, state the concrete responsibility or rank plainly.
- **No layout narration or source lines**: do not inventory visual elements, components, or repositories, do not append a source line, and do not narrate “第一行是……”“标红部分……”. Name a figure only while citing its content.
- **Dual-format convention, sentence-per-line rehearsal layout, and bidirectional file check (排练稿按句分行与多格式双向核验)**:
  - **Rehearsal manuals (排练稿 / 排练手册)**: format multi-sentence slide scripts as **one sentence or one semantic beat per line** (with an optional blank line before a concluding summary or troubleshooting beat) so the speaker's eyes can track position easily on a narrow teleprompter window instead of scanning a dense paragraph; use light breath/pause cues (`/` or `｜`) sparingly only for mid-sentence pauses, and `**加粗**` for vocal emphasis, ensuring the underlying prose still transitions smoothly once markers are stripped.
  - **Embedded PowerPoint speaker notes and TTS scripts (e.g., `notes_to_audio.py`)**: by default (and whenever TTS is used), write pure spoken prose with zero breath/pause marks (`/` or `｜` used as pause or structural delimiters; inherent slashes in technical names, units, or ratios such as `I/O`, `TCP/IP`, `50 MB/s` remain valid), Markdown emphasis (`**`), bracketed stage directions (`[过渡]` / `[停顿]`), headings, bullet markers, or duration lines (retaining clean per-sentence line breaks in PowerPoint notes; spell out numbers or percentages for TTS when literal reading would be awkward, e.g., “百分之六十八”; keep per-slide title/timing note lines only when updating an existing non-TTS deck that already establishes that note-header template).
  - **Bidirectional check across companion presentation files**: when `.pptx`, legacy `.ppt`, rehearsal `.md`, or packaged submission archives coexist, check each file's SHA-256 against its recorded baseline hash (when available); whenever no baseline exists, timestamps were skewed, or multiple files differ from baseline, compare modification times and diff slide and speaker-notes text directly from the native relationship-bound archive/record structure (for `.pptx`, resolve slide order/parts from `ppt/presentation.xml` `p:sldIdLst` + `ppt/_rels/presentation.xml.rels` and bind each slide's notes via the resolved slide part's `<slide_dir>/_rels/<slide_name>.rels` `notesSlide` relationship—never pairing `slideN.xml` with `notesSlideN.xml` by filename number—using typed records or reversibly escaped structural tokens that separate literal slide text from paragraph ends `</a:p>`, including empty paragraphs, and explicit `<a:br/>` breaks; for legacy `.ppt`, parse OLE2 active `PersistPtrIncrementalBlock` directory records (`SlidePersistAtom` → `SlideContainer.SlideAtom.notesIdRef`, where `0` denotes no notes and any non-zero reference must resolve via `NotesPersistAtom.notesId` / `persistIdRef` to `NotesContainer.NotesAtom.slideIdRef`, recording `extraction failed` if unresolved or forward/reverse mismatched) directly—distinguishing `0x0D` paragraph ends from `0x0B` soft line breaks—rather than `soffice --convert-to pptx`, which drops `RT_Notes`; treat `ppt-master/scripts/source_to_md/ppt_to_md.py` output only as an auxiliary reading aid because it omits empty paragraphs, flattens `<a:br/>` breaks, and maps read errors to empty strings, and record per-slide canvas status `extracted`/`intentionally empty`/`extraction failed` plus notes status `no notesSlide relationship`/`notes body intentionally empty`/`extracted`/`extraction failed` when verifying edited binary targets; in portable or web environments, inspect readable files natively and record unreadable **unmodified auxiliary** legacy binary `.ppt` notes under `未核验项`—never an edited target file itself—rather than claiming bidirectional synchronization). Preserve newer user-edited `.ppt`/`.pptx` wording and sentence breaks as authoritative rather than overwriting from a stale `.md`, strip `｜`/`**` when writing PPTX notes, update word/time summary headers in the rehearsal `.md` and companion metadata, and flag suspected IME homophone typos or cross-view factual discrepancies explicitly rather than silently overwriting user text or propagating typos.

### 1.7 Audience-resolvable citations (manuscripts vs. slides)

- **Written reports and manuscripts**: cite papers, standards, official documents, datasets, or source code in the requested citation format. Local repositories, private notes, and file paths can guide retrieval but cannot serve as audience-facing evidence.
- **Slides**: a figure or table taken from a paper may carry its in-paper locator beside it (figure/table number or section, e.g., `原文 Fig. 3`、`§4.2`); the paper's own source (title, authors, venue, year, arXiv id) is annotated only on the slide that first introduces that paper. No other source lines, citation footnotes, or provenance labels appear on slide canvases; keep those citations in the written manuscript or task evidence notes.

## 2. Grammar and sentence relations

### 2.1 The subject must perform the predicate

Incorrect: “演示未报告硬件延迟。”

Correct: “演示材料中未列出硬件延迟。”

A bare artifact or activity noun (such as “演示”“现场自动驾驶”) does not automatically inherit the reporting or validation actions of its authors. Use “演示材料中未列出”“论文报告”“文献 [17] 报告”“表 2 列出”“实验显示” according to what the actual source and subject do (a cited publication or titled work such as `\emph{Beyond Frameworks} [6]` may serve metonymically as the subject of “报告”).

Keep verb-object and comparative collocations idiomatic in Chinese rather than calqued from English noun phrases:

- **Eliminate relational translationese (`系统面对 + 内部组件/参数`)**: a system or method cannot confront (`面对`) its own base model, architecture component, or hyperparameter (reject `*系统面对较强底座模型或更多讨论轮次仍会出现准确率回落`). Unpack English `facing X or Y` modifiers into Chinese verb-object clauses (`在部分数学推理任务中增加讨论轮次仍会导致准确率下降。换用较强底座模型后……`).
- **Match qualitative nouns vs. scalar metrics to their comparatives, and align verbs with semantic objects**: qualitative nouns (`表现`, `性能`, `能力`) pair with evaluative comparatives (`优于`/`弱于`/`强于`), whereas scalar quantities (`准确率`, `得分`, `延迟`, `开销`) pair with numerical comparatives (`高于`/`低于`/`大于`/`小于`); match transitive verbs to their actual objects (`过滤低质量消息` or `减少低质量消息传播`, rejecting cross-wired `*过滤低质量消息连接`).
- **Unpack terse negated compressions while preserving training-regime specificity**: omit non-restrictive filler intensifiers (`单纯`) only when the preceding context or definition logically entails the scope and applicable precision remains unchanged (retaining load-bearing precision qualifiers such as `准确状态` when task tolerance depends on exact state fidelity, and retaining exact training-regime terms such as `多智能体强化学习训练差异化角色` rather than softening to generic RL when ablation claims depend on that training setup), and unpack stiff negated classical compressions (`满足鞅性质，正确信念期望不随讨论轮次递增`) after the property has been defined (`单个智能体对正确答案的期望信念不随讨论轮次变化`).

### 2.2 No silent subject switching or dangling opening clauses

When the second clause changes subject, name the new subject or split the sentence. Check especially sentences containing “通过”
“从而”“并”“同时”“因此” as well as temporal or conditional opening clauses (“……之后”“当……时”“在……条件下”).

Pattern 1 (hidden subject switch to an observed result): “系统聚合消息并完成投票，显著降低了计算量。” The second clause may be an observed result rather than an action
performed by the same operation. Write the mechanism and measured result separately when their relation needs evidence.

Pattern 2 (dangling opening clause + meta-subject switch): “安全模块审核放行实验任务单之后，这一部分主要说明机器人如何在实验台上完成测试。” The opening temporal clause belongs to a technical actor (“安全模块”), while the main clause jumps to a document meta-subject (“这一部分主要说明……”) that cannot stand in temporal succession to the action. Keep the technical actor and original object consistent: “安全模块审核并放行实验任务单后，机器人系统在实验台上完成测试。”

### 2.3 Clear pronouns and references

“Its”“该”“其”“这一”“上述”“前者”“后者” must have one unambiguous referent. Repeat the noun when several systems, methods,
experiments, or claims intervene.

Avoid “前者／后者” in long or multi-item comparisons. Name the methods directly.

### 2.4 Modifier scope

Check which noun a modifier describes and which clause a condition governs. Long chains of “的” often hide relations. Split the chain
into a definition, mechanism, or condition.

Do not move a qualifier such as “在相同预算下”“仅”“主要”“分别” to a position that broadens or narrows the original claim.

### 2.5 Comparison objects must align

Distinguish two comparison tasks and match controls to the claim being made (`structure.md` §1.2):

- **Mechanism-attribution comparison (isolating a component, protocol, or ablation variable)**: explicitly identify the studied variable(s) (such as topology, aggregation rule, sample count, or base model) and control the remaining confounders that could affect interpretation (such as task, dataset, tool permissions, answer parsing, and unstudied training or sampling settings), distinguishing **initial sample count**, **system budget cap**, and **actual realized consumption** rather than conflating them under a generic “same budget”.
- **Cost-benefit or architecture-selection comparison**: actual token consumption, latency, or training cost is allowed to differ on the same task and dataset because measuring that resource-vs-quality trade-off is the objective; report or recompute the cost difference alongside quality metrics (§4.4; `structure.md` §1.2, §2.7), and ensure candidate baselines satisfy deployment constraints (permissions, inference-time information availability, and latency limits). When conditions are not comparable across tasks or setups, report observed values without drawing a causal conclusion.

Avoid comparing a method with a framework, a component with a full system, or an averaged score with a single-task score. Keep comparative objects after `优于` / `弱于` / `高于` / `低于` concise and matched in abstraction level to the subject: replace sprawling (> ~15-character) redundant modifier descriptions of standard baselines with their established concise names or plain verb-object phrases without coining compressed labels or dropping scope-defining architectural or baseline qualifiers (§2.7, §3.1, §4.3; for example, `显著优于长窗口全文输入的单智能体基线与静态检索增强生成基线` rather than `显著优于直接读入完整长文本而不分段的单智能体与静态检索增强生成基线`, retaining both `单智能体基线` and `静态` unless an already-defined baseline name carries those restrictions; when an empirical baseline requires multiple control conditions with no short standard name, introduce that baseline once in the methods or paragraph lead and give measurement conditions in the caption as needed rather than stacking all modifiers after the comparative).

For empirical or measured performance comparisons, judge change verbs (`由 x 升至 y`, `从 x 降到 y`, `提高至 y`) by **measurement process and experimental design**, never by surface phrasing (analytical complexity reductions or mathematical parameter-regime derivations follow their explicit equations and variable domains):
- Change verbs are valid in **two** settings: (1) **longitudinal, multi-round, training-step, or time-series observations of the same entity/system** under comparable measurement conditions (`在连续七天的运行记录中，服务的 P95 响应时延由 32 ms 升至 47 ms`); and (2) **a controlled intervention recorded within the same study** that modifies a specified configuration variable while holding confounders comparable and naming the baseline state (`细化各角色的职责规范后，任务成功率由 25.0% 提高至 34.4%`、`将单智能体改为中心协调架构后，九款模型的平均成功率由 34.9% 提高至 63.1%`、`较同框架同时发言将准确率由 46.2% 提升至 58.8%`).
- Independent systems, separate studies, or uncontrolled architectures on a benchmark form a **static comparison**: write `A 为 x，B 为 y`, `x 对比 y`, or `较 A 高出 Δ` (`CoA 的 F1 得分为 24.38，单智能体为 7.23`). Rewriting two independent systems into the surface pattern `将 A 改为 B 后` does not establish an intervention (`需修`).

### 2.6 Parallelism and shared-head coordination follow meaning

Parallel grammatical forms are useful only when the content is genuinely parallel. Do not shorten or distort terms to make rows,
bullets, or headings look symmetrical. Semantic precision and intelligibility outrank visual or rhetorical symmetry.

When coordinating two items before a shared head noun (`A 和 B + 中心语`), verify that `A + 中心语` and `B + 中心语` are each idiomatic on their own. If `A` is a physical substance or object whose failure or action requires its own event noun, restore `A`'s event noun according to the source-confirmed fault or action type rather than truncating it into the shared head (for example, when the test record specifies brake-fluid leakage, write “刹车油泄漏和充电故障” rather than “刹车油和充电故障”; if the source does not specify the fault mode, mark it for author confirmation rather than guessing “泄漏”), and retain required noun heads rather than truncating modifiers or verbs into bare objects (for example, “传感器标定与滤波技术” after “学习”, or “参考公开招聘信息” rather than “参考公开招聘”).

Coordinated technical concepts (`A 或 B`, `A 与 B`) must also sit at the **same architectural layer and register**: pair standard technical expressions rather than mixing a formal systems term with a colloquial metaphor (`*并发或接力`), while matching the actual execution and data-dependency semantics (`并发执行或依次接收上游结果继续处理` when asynchronous concurrency and sequential handoff are meant, or `并行或串行` only when parallel computation vs. serial execution is specifically contrasted).

### 2.7 Single-sentence information load and clean splitting

Each written declarative sentence carries **one primary proposition**. The condition, compared objects/baseline, metric, and observed difference required to express **one controlled comparison or single-concept definition** constitute one complete proposition (`examples.md` §5). Appearance of `≥4` analytical components serves as a **review signal** to inspect parseability rather than a mechanical slot-count rejection. Put intermediate causal rationales, secondary baseline setups, and data-collection or calibration sub-steps into separate follow-up sentences or table notes. Anti-coinage rules (§3.1) and grammatical completeness (§2.1, §2.6) always take precedence over shortening: split overloaded sentences cleanly rather than compressing phrases into coined labels.

- **Mandatory split triggers (`需修`)**:
  1. **Multi-judgment or nested-causality overload forcing backtracking**: chaining multiple independent judgments, intermediate causal explanations + comparative outcomes, or multi-stage sampling/calibration/scoring steps into a single unnumbered sentence so the reader must backtrack to resolve modifier attachment or clause scope (`examples.md` §44, §47). *(A structured sentence using explicit intra-sentence enumerators such as `（1）……；（2）……`、`其一，……；其二，……`、or `第一阶段……；第二阶段……` to segment genuinely parallel items under one framework exempts only the overall multi-item length—at most `建议` when long—while each numbered sub-item must still individually satisfy all single-proposition, parenthetical, and single-explanation rules.)*
  2. **Multi-clause narrative, procedural, or double-gloss mid-sentence parentheticals**: stuffing independent cross-benchmark/cross-framework methodological caveats, duplicate `，即……` definitions (§3.2a), multi-step data-collection/blind-annotation/calibration procedures, or an independent secondary experiment inside mid-sentence parentheses `（……）` (`（因各框架评测基准不同，该失败率……）`, `（在三人独立盲标的 15 条校准子集上标注一致性达……）`). Concise non-narrative parentheticals remain valid across prose and captions: foreign original names, acronym expansions, and paper-internal option/protocol codes (`（P1）`, §3.2a); mathematical symbol bindings, parameter domains/defaults/special cases, notation mappings, and non-duplicative metric-definition anchors (`（$\pi_i=\pi_0$）`, `（与式 (1.1) 一致；$R=0$ 即不经交互的独立采样多数投票）`, `（记为 $\mathrm{Mgr}$，原论文记为 $M$）`, `平均成功率（即财务指标核查准确率）`); compact same-comparison numerical deltas, baseline reference scores, effect sizes, or confidence intervals (`（较单智能体基线相对低 50.3%）`, `（低于单次作答基线的 72.05%）`, `（CoA 的 F1 得分为 24.38，单智能体为 7.23）`); brief scope or single-metric validity qualifiers (`（因依赖测试集真实标签，仅作为机制诊断的理论上限）`), concrete model/task examples (`（如 PDDP）`, `（Llama3-8B-Instruct、……）`), or compact dataset attributes; figure/table/citation locators and caption provenance or legend keys (`（引自文献 [4] 图 3）`, `（据……绘制）`); and brief first-mention glosses where the surrounding clause or equation does not already state that definition. Promote independent cross-benchmark caveats, independent comparisons, and calibration procedures to standalone sentences or table notes.
  3. **Self-repeating compound enumeration lead-ins**: opening an enumerated point (`第一，……。`, whether bolded or plain) with a compound summary sentence that chains `≥2` distinct mechanisms or semicolon-joined propositions and that the rest of the paragraph immediately re-explains clause by clause (`examples.md` §47). Keep an enumerated topic lead-in to one single-claim proposition followed by concrete evidence (without re-stating the claim), or group distinct mechanisms into separate focused paragraphs.
- **Allowed shortening operations (only these two)**:
  1. split at a clear logical joint and restore in the new sentence the subject, condition, comparator, or referent it needs (for example, link the
     second sentence with a natural deictic anchor such as “此时……” or repeat the concrete noun, avoiding stiff boilerplate lead-ins like “该设定下，在多项……基准上”);
  2. delete a qualifier only when the immediate context or preceding definition logically establishes it, when it repeats within the sentence (`未裁剪的完整通信图` →
     `完整通信图`), when it duplicates an explanation already given outside parentheses (§3.2a), or when it is non-decisive secondary benchmark framing in macro synthesis prose (§4.3, §4.5, §6.1). **Whenever deleting a baseline comparator or governing condition would change the direction of comparison, reverse a metric difference, or alter the claim's applicable scope, retain that comparator or condition—starting a separate sentence for the comparison if needed (`examples.md` §44).**
- **Compression is not a shortening operation**: shortening never introduces a new coinage, abbreviation, or literal calque of an
  English term, never drops a required noun head or verb (§2.6), never stacks verb phrases with `、`, and never replaces a
  descriptive phrase with a short label that was not defined in exactly that form. Fusing several modifiers into one stacked noun
  label is compression: rewriting `不经通信、未经额外训练且无上下文示例的单智能体单次作答` as `零样本单智能体单次作答` is allowed only when
  `零样本单智能体单次作答` itself was formally defined earlier with those exact conditions; an earlier definition of `零样本单智能体` covers reuse of `零样本单智能体`
  only (never equating “untrained” alone with “zero-shot” when few-shot prompts exist), so the shortened clause keeps its own predicate (`零样本单智能体独立作答一次`).
- **Severity**: any sentence hitting the three mandatory split triggers above—or dropping a decisive comparator/premise or introducing any coinage, calque, stacked noun label, or dropped noun head while shortening—is `需修`. A readable sentence of 4–5 clauses that expresses one continuous reasoning step, a clearly semicolon-delimited parallel supplementary-experiment sentence in a body empirical paragraph without modifier/subject backtracking ambiguity, or genuinely parallel items under one framework segmented by explicit markers such as `（1）……；（2）……`、`其一，……；其二，……`、`第一阶段……；第二阶段……` (where each item is individually clean) without backtracking overload or narrative mid-sentence parentheticals is at most `建议`. Spoken-script modifier splitting follows §1.6.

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
- **严禁自造四字格或生硬压缩词（严重违反 / `需修`）**：禁止为追求紧凑、对称或「像术语」而把动宾、偏正短语硬性压缩为领域内并不存在的生造复合词或缩略词。此类造词会破坏中文自然语感、掩盖真实机制，属于**严重缺陷**，须按来源已确认的物理机制、几何对象、故障形态或任务阈值直接展开为自然的完整表达（保留原有独立技术对象的指称，不得擅自补充来源未交代的控制方式或达标判断；来源未交代具体机制时标记待核实）：
  - 例：「多外形抓取」→「抓取不同外形的样件」；
  - 例：「精密贴合」（来源定义为样件底面贴紧热源时）→「使样件底面贴紧热源」（保留接触对象与贴合条件，不泛化为丢失物理条件的「精细安装」）；
  - 例：「柔顺调姿」→ 按来源确认的控制方式展开（如来源仅确认接触力反馈柔顺控制时写作「结合接触力反馈调整姿态」，来源明确定义沿受力方向自动调姿时写作「顺着受力方向自动调整姿态」）；
  - 例：「跨外形粗搬运」→「对不同外形的样件进行初步搬运」（保留与后续精确定位阶段相区分的初步搬运含义）；
  - 例：「热测」「精停」「测后」「翅片几何」「留档剔除」→ 按来源含义分别展开为「散热测试」「精确停靠」「测试后」「翅片的几何参数」（保留“翅片”这一局部结构对象，不泛化为样件整体外形）及「保留每次测试的原始记录，并将超差结果排除在比较之外」。
  - 判定标准：如果一个二至四字压缩词或四字短语既不是标准中文词，也不是该学科文献中稳定通用的固定术语，而是写作时临时拼凑出来的压缩标签，一律判定为严重违反（`需修`）并按来源已确认含义展开重写。
  - 适用范围：为缩短句长（§2.7）、追求对称或节省版面而产生的压缩同样适用本条；英文术语的字面直译压缩并拟人化的造词（例如把 homogeneous agents 写成未经界定的「同质成员」）也属于本条，按 §3.2a 的三档方式处理。本条优先级高于 §2.7 的精简要求：句子过载时应拆分为完整短句，不得通过生造压缩词压短句长。
  - **源文档草稿不构成术语依据**：作者本人的报告、论文或讲稿仍在修订，或带有早期草稿痕迹时，其中的临时复合修饰词（如“同质成员”“单调版本守卫”“强因果串行状态耦合”“非对称核验”“摘要策展”“双基线账本”）不因出自源文档而豁免本条，搬入摘要、幻灯片、图内标签或讲稿前同样展开。只有该学科文献中稳定通用的术语，或源文档按 §3.2a 正式界定过的术语，才按既定术语保留。源图表内部的标签同样适用：作者持有图源（.tex、TikZ、绘图脚本）时，先在图源中按来源各自已确认的证据范围改写再截图（例：“单调版本守卫”→“校验版本不回退”；对于“底座已饱和或成本倒挂”，仅有增益收敛证据时写作“协作增益趋于稳定”，有明确递减数据时写作“随着单智能体成功率提高，协作带来的额外收益趋于减小”，不得由增益收敛或递减单向推导“成本高于收益”或“单智能体已够用”——仅当来源另有明确达标阈值或另有费用、任务价值与净收益依据时，方可分别表述“单智能体已满足任务要求”或“协作新增成本高于期望收益”）。

Label a component by its actual role: 运行框架、系统软件、计算硬件、通信协议、决策模块. Do not repeat a vendor or project prefix already
carried by the heading unless needed for disambiguation.

**画布与口播通用自明性（Self-Explaining）**：
- **禁止凭空抛出无上下文内部词**：画布与口播须让初次接触材料的读者或听众当场读懂，禁止在缺少前文或紧邻解释时直接抛出依赖内部语境的简称或黑话（例如未作交代的“三阶段”“四方链路”“自愈”）。确需使用时，先交代所指或紧邻阐明机制，否则直接展开为直白中文表述。
- **删去与主线无关的次要底层细节**：画布与口播聚焦支撑当前论点或机制理解的信息，去掉与讲述主线无关的次要底层工具名、内部流水线或环境代号（如 `JsonLogic`、`FAT/Mirror`；当该工具、协议或格式本身构成当前页面或章节的核心分析对象时正常保留）。
- **单页主题聚焦**：每一页画布及其对应口播只围绕本页单一主题展开，不将相邻页职责或其他模块的零散内容杂糅进本页。

### 3.1a Chinese parallel-item punctuation

书面报告的章、节标题及动态页眉按 §7 采用无结构分隔标点的名词短语（含连词或共用中心语的并列名词短语内部可使用顿号，如“数据集、基线与评价指标”）。正文及普通标签中的中文并列项之间统一使用中文顿号（`、`），不使用西文中点（`·`）或随意的斜杠分隔（例如在名词性标签中写“跨工位移动、样件安装、散热测试”，不写“跨工位移动 · 装夹 · 热测”）。中点仅用于英文短语分隔或全稿既定的元数据栏（如“章节 · 汇报人”）。在正文和口述稿中，连续动作或完整事件仍应写成完整分句，避免用顿号堆叠压缩动词短语。

### 3.1b Audience-calibrated terminology (avoid unnecessary out-of-domain jargon)

Match lexical specificity to the target audience's discipline (identified in the task frame). Retain domain terms that are load-bearing for the technical argument, and replace unnecessary shop-floor or out-of-domain jargon with ordinary Chinese when no technical accuracy is lost.

- Example (presenting a robotics chapter to a computer-science audience): prefer “安装”“测试位置”“测试区域”“原定轨迹” over mechanical-engineering jargon such as “换装”“装夹”“预装夹位”“夹具”“风道”“名义轨迹”, unless the specific mechanical distinction is central to the point being argued.
- When an out-of-domain term is genuinely required by the mechanism (for example “接触热阻” or “导纳控制”), keep the term and state its concrete physical role in plain language on first use.
- Any explicit terminology preference or domain-jargon constraint stated by the user takes precedence and is treated as a mandatory rule (`需修` if violated).

### 3.2 Faithful translation

Translate from the source's meaning and context, not from isolated word frequency. Preserve distinctions such as evaluation versus
performance, capability versus reported demonstration, framework versus operating system, and latency versus throughput.

Keep an established English term or abbreviation when it is clearer to the intended audience in written reports or on slide canvases. At first use, provide a Chinese explanation or expansion in the §3.2a format when the term is not common knowledge in the audience's field; afterwards keep one form. For spoken scripts and speaker notes, apply the two-step calibration in §1.6: leave secondary stack/format/protocol tokens (`TensorRT / ONNX`, `ELF`, `RSP`, `JsonLogic`) on the slide canvas while stating the capability functionally in speech; for concepts actually spoken, expand workflow/delivery shorthand according to the source referent (`CI` → `持续集成` or `持续集成平台` when a platform is specified, `OTA` → `远程无线升级`) and retain foundational CS/systems/robotics identifiers (`DAG`, `gdb-stub`, `IMU/GNSS`, `RISC-V`, `ARM`) alongside established venue/platform proper names (`IJCAI`), optionally paired with a short category noun (`DAG 数据结构`).

### 3.2a English technical concepts entering Chinese prose (three tiers)

Aligned with GB/T 7713.2—2022《学术论文编写规则》 and common Chinese graduate-thesis conventions: scientific and technical terms
follow the standard names published by the 全国科学技术名词审定委员会 (searchable at 术语在线) or, where none is published, the name
widely used in the field's Chinese literature; a term stays consistent throughout the document; a non-common foreign term or
abbreviation is annotated with its original form and explained at first occurrence; the abstract, titles, and figure/table captions
are self-explanatory. Handle each English concept by one of three tiers.

1. **Ordinary technical objects: use the field's standard everyday Chinese word, without personification, bureaucratic legalese, or coinage.** Translate
   `agents` as “智能体”, `peer agents` as “其他智能体” or “相邻节点” (match the source's graph or protocol meaning),
   `minority response` as “少数智能体生成的候选答案”, and `cross-domain data isolation` as “跨域数据隔离”. Name the actual technical entity and operation directly (智能体、模型、节点、样本、候选答案、由不同智能体分别处理); social or
   human nouns applied to agents, models, or their outputs (“成员”“同伴”“其余 $n-1$ 人”“少数派”“团队”“点名”) as well as bureaucratic or legalistic substitutes (“分置决策主体”“跨主体数据隔离”“受权限约束禁止拼入”) count as `需修`, unless the source itself formally defines that term.
2. **Reused core foreign terms, non-common acronyms, and paper-internal codes/symbols: annotate at first body occurrence without double-glossing (`需修`).** Distinguish three cases: (a) reused foreign concepts carry `中文术语（English Term）`; (b) reused non-common foreign acronyms expand their foreign full name at first body occurrence as `中文术语（English Full Name，缩写）`; (c) paper-internal option/protocol codes (`全体节点每轮固定发言（P1）`、`各节点自主决定是否发言及向哪些节点发言（P2）`、`中心节点统一提炼摘要（C3）`), table or experimental baseline/variant shorthand codes operationally defined in Chinese (`多数投票的无通信基线（表中记为 MV）`、`（原论文记为 Vanilla）`), and mathematical component symbols (`独立汇总节点（Manager，记为 Mgr，原论文记为 M）`) require only a clear operational definition or symbol mapping—use the cited source's exact formal foreign name when quoting one (for example, `Summary by the Instructor` for `C3`), and never invent nonexistent or descriptive English paraphrases for internal codes.
   - **Single-explanation rule (严禁正文与括注双重释义，`需修`)**: explain what a concept means or does **at most once** at its first body introduction. When the surrounding clause or immediate equation already states the phenomenon, mathematical condition, or operational role, the parentheses hold **only the foreign original, acronym/code, and any concise symbol mapping permitted by §2.7 item 2**—**never** append `，即……` to repeat the explanation inside parentheses, and never state the same defining property both before and after naming the term (`examples.md` §31, §45):
     - Phenomenon/operation first, then name: `关键事实位于上下文中部时更容易被遗漏，这一现象称为“中间迷失”（Lost in the Middle）。` / `各节点在独立短窗口内处理分块并仅传递相关证据，这种做法称为上下文隔离（Context Isolation）。` / `少数智能体起初回答正确，但在后续讨论中容易改为接受多数智能体的错误答案，这种现象称为多数同化效应（Majority Conformity）。`
     - Named protocol, method, taxonomy, or metric defined once in its predicate or immediate formula (after the section's problem context is established): `模型上下文协议（Model Context Protocol，MCP）为智能体应用访问外部工具和数据资源提供了统一接口。` / `研究者通过人工标注归纳出三大类共 14 种失效模式，构建了多智能体失效分类体系（Multi-Agent System Failure Taxonomy，MAST）。` / `该研究以任务准确率与加权词元消耗之比刻画单位成本收益，定义了词元—准确率比（Token-Accuracy Ratio，TAR）：[公式]` / `采用中心节点统一提炼摘要（C3）时，中心节点按步或按轮筛选相关记录，整理成摘要供后续节点读取。`
     - Inline `（……，即……）` is permitted **only** when the surrounding clause or immediate equation does **not** already state that definition (§2.7 item 2)—such as on a compact slide bullet, in a self-explanatory figure/table caption (tier 3 below), on a one-off subordinate cross-discipline mention, or for a concise operational metric/parameter anchor (`平均成功率（即财务指标核查准确率）`).
   - **Restrained scope and consistent typography**: first-use Chinese terms in running report prose may use plain text, uniform first-use boldface, or core-concept-only first-use boldface (bolding primary defined concepts while keeping background benchmarks or auxiliary option codes in regular weight); avoid repeating parentheses or boldface on later mentions. Domain-universal abbreviations (for example `GPU`, `CPU`, `SQL`, `I/O`, `API`), standard evaluation-metric short names (`F1`, `ROUGE`, `BLEU`, `AUC`), and established benchmark, dataset, model, method, framework, or system proper identifiers—especially when paired with a Chinese task, role, or category descriptor (`数学应用题基准 GSM8K`, `SVAMP`, `ASDiv`, `AQuA`, `人类偏好对齐基准 HH-RLHF`, `GPT-4o`, `拓扑裁剪方法 AgentDropout`, `通信边裁剪方法 AgentPrune`, `MetaGPT`, `优化器 AdamW`, without inventing calqued Chinese translations)—need no English full-name expansion. Established academic/theoretical concepts, named distributions or models, source-paper taxonomy dimensions, and paper-specific symbols or codes reused in equations, figures, or tables may carry their concise anchor once without `，即……`; for ordinary everyday operational phrases whose English form adds no technical precision, write plain Chinese directly (`建议` if benignly over-glossed once, `需修` if paired with duplicate `，即……`).
   - The abstract and the body are read independently, so a non-common abbreviation or core foreign term reused in the body still carries its concise `（English Term[，缩写]）` annotation at first body occurrence even if mentioned in the abstract.
3. **Abstract, titles, and figure/table captions: self-explanatory on their own.** Readers often scan these first, so they carry no
   bare non-common abbreviation or unexplained rare term. In the abstract, prefer transparent descriptions (“各智能体”“少数智能体”); if a non-common
   term or abbreviation is unavoidable there, give its full name or explanation at its first occurrence in the abstract, and when a plain Chinese phrase alone risks obscuring the formal statistical or algorithmic mechanism (for example, writing “多次独立采样投票” for test-time ensembling), append the concise standard English concept in parentheses at first mention (`独立采样投票（Ensembling）`). Captions state the meaning directly (for example, 图 2.1 的图题写“五个采用相同生成策略的同质智能体的多轮辩论过程”, or briefly gloss a figure symbol once inside parentheses when not already explained in the caption). Titles avoid uncommon abbreviations, acronyms, codes, and formulas. Never pair an outside defining clause with a duplicate `，即……` parenthetical.

Channel-specific use: slide canvases may use parenthesized English (`同质智能体（Homogeneous Agents）`) with the definition in a
short label or the speaker notes; a cross-discipline standard term on which the page's conclusion
depends (for example “鞅” for a computer-science audience) may carry a concise `（English Term，即……）` gloss inline at its first
canvas use when the bullet itself does not define it, and may be one of the page's key-phrase emphases (§7); speaker notes and spoken scripts state the Chinese meaning in speech and
omit the parenthesized English (§1.6). A calque that is neither a standard term nor explained at first use is an ad-hoc compression
under §3.1 (`需修`).

### 3.3 One concept, one name

Establish one canonical name for each concept and use it across the abstract, body, figures, tables, conclusion, slides, and notes.
Do not alternate between near-synonyms for stylistic variety. Pairing an established written abbreviation on a slide canvas (e.g., `CI`) with its source-matched canonical Chinese expansion in spoken notes (`持续集成` or `持续集成平台` when referring to a platform) per §1.6 and §3.2 is consistent, provided each channel keeps one fixed form.

Check especially:

- 共享记忆 / 共享状态 / 全局记忆;
- 通信开销 / 消息成本 / 协作成本;
- 中心协调 / 集中协调 / 中央控制;
- 观测时效 / 状态新鲜度 / 信息实时性.

These are not automatically synonyms. Choose the term that matches the defined concept, then keep it. If two concepts differ, define
the difference instead of merging their names.

- **禁止同词异义混用（One name, one concept）**：同一词语在同一页或同一份材料中只能指代同一概念，禁止在相邻模块或同一段落中将同一个词分别指代不同层级、模块或实体（例如在同一页内用“平台”交替指代边缘节点、诊断服务与整套项目）。
- **标签与正文逻辑对齐**：画布上的栏目标签、卡片标题、表格列头及口播提领语，须与其下方正文保持一致的分类维度与逻辑关系，禁止标签承诺某一维度（如“核心优势”“阶段划分”）而正文填入另一维度（如背景过程或零散获奖信息）。

### 3.4 Terms are defined before reliance

**问题先于答案**。研究问题只提出待解释的现象或待比较的对象。删去“递进的”等自明修饰。即使每个词都易懂，也禁止把后文才归纳出的自变量、分类、优胜方案或结论写成问题的前提。可问“何种情况下引入多智能体系统反而会导致算力冗余或性能下降？”，将任务特征和单模型能力水平留到相应证据出现后归纳。此条同样适用于摘要中的问题句与幻灯片开篇提问（`examples.md` §40）。问题对比与评估类标题和标签不得提前使用后文才引入的优胜方案、任务结论或未证比较胜负；方法、架构与系统设计类标题（§7、`structure.md` §1.3）及形式推导/理论分析类标题可直接命名本节紧邻正式定义、构建或证明的模块、算法、数学对象、性质维度或标准领域概念。

**正文按阅读顺序建立概念**。摘要按 GB/T 7713.2—2022 独立自明，可概述全文结论。正文从开篇至末章重新建立论证，摘要或关键词中的出现记录不能代替正文定义。逐节只使用读者已获得的信息，绪论文献比较表、基线对比原则与各章导言按 `structure.md` §2.4 匹配体裁界定问题或前提（任务比较与综述章首可用具体任务矛盾或已引文献的实证反差引出待分析因素，理论推导、观测估计、元分析与工程设计章首可分别直接给出形式前提与目标性质、采样条件与目标估计量、纳入范围与合并估计对象或运行约束与设计目标；一律禁止作目录预告或提前宣告尚未展开的跨节综合结论）。问题驱动的综述与比较报告须在对应问题、比较条件与证据展开后再归纳跨节综合结论；原创实证、方法、理论推导或系统设计论文/报告允许按 §5.4 与 `structure.md` §2.4 在引言/绪论末段简明概述核心贡献与主结果/主定理性质（仍禁目录式章节预告），无独立摘要的工程技术简报允许在开篇给出核心核验结论；专题小节或分析段首句可先提出有明确适用范围、由本段或紧邻段落证据直接支撑的局部判断（§5.2，`structure.md` §2.4）。

- **单次界定（现象/作用 → 术语，或谓语/紧邻公式一次性定义）**。首次引入抽象概念或机制时，先交代具体困难、现象或做法，再给出名称与英文括注（`……这种做法称为上下文隔离（Context Isolation）`）；在问题语境已建立的小节中引入具名协议、框架、分类体系或评价指标时，可直接点出`中文名称（English Name，缩写）`并在本句谓语或紧邻公式中一次性说明其作用或定义（`模型上下文协议（Model Context Protocol，MCP）为……提供了统一接口`）。严禁抛出未经解释的陌生术语，亦严禁在正文已说明含义后又在括号内重复`“，即……”`（§3.2a）。
- **先引述后置图表（适用于具有连续正文的书面报告）**。在书面报告中，正文先界定阅读该图表所依赖的核心概念或总体分类框架并引述图表，再放置图、表及题注（独立幻灯片画布不适用书面正文先引述要求，按 §1.7 与 §7 标注自明标题或原文图号）。分类汇总表、术语符号表与文献/基准对照表可在表头或单元格中首次列出可独立理解的来源类别、方法名称、数据集名称与对应章节列（其中需专门展开的子概念在紧邻下文或对应分析节正式界定）；后续推理依赖的陌生概念、自造简称或未定义符号仍须在使用前界定。图表须保持独立可读（§3.2a 第三档、§7）。
- **跨节举证禁令**。在分析节中论证某一判断时，举例与比较只能使用此前或本节已建立的方法及相应数据；后文分析节才定义的专门方法和配套数据留在该处，前文改用已有证据（此条不限制合规的方法/架构/理论性质小节标题、原创实证/方法/理论/系统设计论文或报告的引言末段贡献概述及无摘要技术简报开篇结论）。若证据不足，后移判断或收窄论断，指向后文的章节号不能代替解释。

以上任一违规均为 `需修`（`review.md` §8.2 第 3、7、11 项，`examples.md` §§40–43、§45–46）。非通用术语与缩写的首现标注遵循 §3.2a。保留来源正式定义的术语，按 §3.1 展开草稿中的临时简称，避免引入很少复用的非标准缩写。

## 4. Claims, evidence, and degree

### 4.1 Match claim strength and inference scope to evidence

Choose degree words from the evidence. Do not strengthen “suggests” into “proves”, weaken a measured result into a vague impression,
or turn a single-system observation into a general claim.

A statement that holds for one system names that system. An unnamed example reads as a general claim.

Tighten two high-risk inference leaps (`需修` if violated; `examples.md` §30, §34, §47):

- **Individual property vs. collective decision accuracy**: a theorem establishing an invariant marginal expectation for a single agent (for example, single-agent posterior belief forming a Martingale whose expectation does not change across symmetric debate rounds) does **not** by itself prove an extremum for collective majority voting (`此时直接采用多次独立采样投票即可达到准确率峰值`), because collective vote accuracy also depends on inter-agent correlation and vote-flip asymmetry ($n_{01}$ vs. $n_{10}$). Attribute collective voting accuracy comparisons explicitly to their empirical measurements (`相关实验表明，多轮辩论相较于独立采样投票未能稳定提高准确率`) unless a formal collective theorem under those exact correlation assumptions is being cited.
- **Empirical instability vs. universal impossibility**: when theoretical models cover restricted symmetric assumptions and empirical benchmarks show inconsistent, task-dependent, or small gains (`未能稳定提高准确率` / `未表现出稳定优势`), do **not** escalate the conclusion into an unrestricted universal negation (`正向期望净收益条件无法成立` / `不可能获得正收益`), which would require mathematical impossibility across all task distributions, cost differences, and payoff weights $V$. State the actual evidence-backed scope and exact criterion (`未能稳定提高成功率；当协作相对于可行单智能体基线带来的期望交付价值增量超过期望总成本增量时，协作方案的期望净收益高于该基线`). Conversely, when explicit baseline scores, cost values, and domain constraints mathematically entail strict dominance (for example, $q_M < q_S$ and $C_M > C_S$ under $V>0$), stating that the net-gain inequality cannot hold under that baseline is valid.

### 4.2 Unreported is not absent

When a paper or project does not report a capability, experiment, or mechanism, write “未报告”“未给出”“尚未覆盖于本次评估” as
appropriate. Claim that the capability itself is absent only after checking the relevant primary sources and finding evidence of absence.

### 4.3 Match conditions to section granularity (core premise vs. detailed controls)

In empirical results sections, tables, and captions reporting specific measurements, retain applicable measurement and control conditions (such as task, dataset, model, baseline, budget, sample size, aggregation, or observation window, matched to the study type) once in the sentence, paragraph lead, table caption, or a clearly governing shared methods statement (`structure.md` §4).

In abstracts, syntheses of evidence already presented, and topic sentences about established mechanisms, retain **every decisive premise and—for comparative claims that rewrite a comparator-bearing source passage, report quantitative values/deltas/ratios, or assert cross-paradigm superiority—explicit baseline comparator whose removal would alter truth value, flip comparison direction, or erase a contrasted variable** (such as `在输入相同且缺少外部验证器的对称多轮辩论模型中` when verifier absence governs the result, or `未经额外训练的单智能体` contrasted against RL-trained agents; for standalone qualitative mechanism-capability sentences using `可……` in abstracts or conclusions where the paragraph or clause topic already bounds the scope to intra-mechanism design, adding an explicit intra-framework comparator such as `较同框架同时发言` is `建议`). Omit a pre-qualifier **only when the preceding definition or explicit model assumption in the text logically entails it without changing applicable scope**, or when it adds zero information increment (`该设定下，在多项推理与问答基准上`). Test falsifiability before stripping: if omitting a condition or comparator broadens the claim beyond what the cited model or evidence proves, keep it.

### 4.4 Observation, derivation, and inference

Keep two orthogonal distinctions explicit (`需修` if either is blurred):

1. **Result provenance and reproducibility (结果来源归属与推导可复核性)**:
   - **author primary measurement or statistical estimate**: directly measured or statistically estimated (`实验表明`/`实测`, `估计`/`合并分析`) in the author's own empirical or meta-analytic study under stated methods and protocols;
   - **source-reported observation**: the cited work directly states or measures it (every consequential factual or numerical claim in body analysis must carry an identifiable primary protocol, cited source, or derivation, `需修` if missing);
   - **formal mathematical or analytical derivation**: deduced under explicit model assumptions and equations (its provenance nature is carried by the stated formal model or assumptions, without applying secondary numerical labels such as `复算`/`折算` to mathematical theorems or analytical bounds);
   - **author secondary numerical recomputation**: the report calculates a derived ratio or quantity from identified source figures under stated assumptions (such as pricing weights or sample-count denominators)—provide the full input figures and assumptions at the primary body derivation or via explicit body table/equation reference so the reader can reproduce the calculation (`需修` if omitted in primary method, results, or analysis sections; an illustrative single-step ratio conversion in a discussion or limitation section that explicitly marks `折算`/`复算`, states its baseline comparator, cites the single primary source directly carrying the raw inputs, and requires no extra weighting or pricing assumptions is exempt, with supplying raw inputs as `建议`), and never attribute author-recomputed ratios to the cited authors. When an abstract or main conclusion section restates an observed, estimated, analytically derived, or recomputed result already established in full in the body, provenance nature may be established either per claim (such as `实验表明`/`实测`, concrete task/benchmark setup, `估计`/`合并分析`, cited source observations, explicit model assumptions for analytical derivations, or `复算`/`折算` for secondary numerical recomputations) or by the abstract's or section's governing method/setup statement whenever a single unambiguous provenance tier applies—requiring explicit per-claim markers whenever switching or mixing provenance or epistemic tiers (theoretical model vs. empirical observation vs. author proposal) or restating an author's secondary numerical recomputation (`复算`/`折算`) so it is never misattributed as primary or source-measured data—together with its decisive assumption and, when comparative per §4.3, baseline comparator, without forcing raw token tables or banned body-numbered figure/table/equation/theorem/reference labels into the abstract (`structure.md` §2.2);
   - **interpretation**: the author explains what the observation, estimate, analytical derivation, or recomputation implies.
2. **Conclusion nature (结论性质层级)**:
   - **theoretical propositions** bound to their formal model assumptions (`在同质智能体的对称辩论模型中，单个智能体对正确答案的后验概率序列构成鞅，其期望不随讨论轮次变化 [13]`);
   - **empirical observations** bound to tested benchmarks and actual stability (`相关实验表明……` / `在图 2.1 所示的实验中……` / `在数学推理任务上也未表现出稳定优势 [13, 14]`);
   - **the report's own architectural designs, criteria, or engineering recommendations** marked explicitly as proposals or recommendations (`宜优先采用……`、`本文提出……`、`本文将上述条件归纳为……`), never presented in the same factual register as proven theorems or measured benchmark results (`examples.md` §47).

Apply both distinctions across methods, empirical analyses, main conclusion sections, and appendices (`structure.md` §2.6, §2.7, §2.9), omitting empty unattributed throat-clearing (`理论推导与实验复算表明`, §4.5).

### 4.5 Necessary limitations without defensive padding or double-retreat hedging

Keep limitations that affect validity, interpretation, applicability, research design, safety, or correct use, stated once in their proper section.

- **Omit paragraph-redundant scope reminders**: once a paragraph's topic already establishes the scenario (for example, distributed-input communication), state the concrete condition directly (`当任务输入分散于多个节点时`) without defensively repeating `在确需……的场景中` or `仅适用于确需……时`.
- **Omit tier-conflating evidential lead-ins and vague double-retreat clichés without overstating certainty**: reject unattributed lead-ins that conflate distinct evidence or provenance tiers (such as `理论推导与实验复算表明`, `需修`); single-tier non-numbered markers (`实验结果表明`, `相关实验表明`, primary experimental statements in an original empirical study, and `理论分析表明` in abstracts or syntheses where no named model already self-identifies the theoretical tier—whereas trimming redundant `理论分析表明` before an already-named model is `建议`) as well as concrete numbered attributions in body prose (`定理 2 表明`, `由式 (3) 可知`, `表 2 显示`) remain valid. Replace vague double-retreat clichés (`往往无法带来净收益甚至导致性能下降`, `需修`) with the **evidence-matched directional mechanism or bounded empirical trend** (`跨节点传递中间状态容易造成信息损失` or `多智能体协作收益趋于饱和`, reserving deterministic or large-magnitude wording such as `显著降低成功率` for specific tested benchmarks where that drop was measured).

### 4.6 Plain mechanism

Replace opaque process wording with the mechanism and consequence. Prefer “运行时不自动检查匹配” to a vague expression such as
“兼容性需部署者对照元数据核查”, when that is the actual operation.

## 5. Paragraphs and connections

### 5.1 One paragraph, one main job

A paragraph may define, explain a mechanism, compare evidence, interpret a result, or qualify a claim. Avoid combining several jobs
unless they form one short, continuous reasoning step.

For a new finding, state the problem or locally scoped proposition, establish the comparison or mechanism, present the adjacent evidence or derivation, then explain its implication. A paragraph may lead either with a claim already established earlier or with a locally scoped judgment immediately supported within that paragraph or section (§3.4, §5.2).

Short paragraphs may contain only the steps that add information.

### 5.2 Topic sentences and section leads carry the core point immediately

A topic sentence names the object and governing point of the paragraph immediately. Replace “下面分析该方法的不足” with the open question or established limitation; replace “值得注意的是” with the observation itself.

In thematic sections and analytical paragraphs, judge core-first placement by **direct argumentative dependency** rather than a rigid sentence count: open directly with the core distinction, failure dimension, or locally scoped analytical judgment promised by the heading and immediately supported by the section's evidence—either in the opening sentence, or immediately after the concise, directly load-bearing experimental setup/constraint, formal definition, or theoretical model premise on which that judgment depends (including 1–2 tight formal premise sentences in a mathematical or theoretical deduction, for example establishing the symmetric-neighborhood belief equation of a Martingale before explaining how role differentiation breaks that premise, or opening directly with `单智能体调用外部工具与多个智能体协作的关键区别，在于交互对端是否维护独立的上下文并自主决策`), which is distinct from pre-announcing unargued cross-section synthesis conclusions in an introductory overview (`structure.md` §2.4). Delaying the titular topic or core judgment behind non-essential warm-up—such as a full-paragraph chronological tour of prior papers (`早期研究……Du 等……Liang 等……同期学界……然而……`), broad peripheral background, or unused tooling/implementation trivia—is `需修` (`structure.md` §2.4, `examples.md` §46; minor topic-sentence ordering polish where the core point is already immediate is `建议`).

### 5.3 Connectives express actual logic

- “因此”“所以”“从而”“因而”“故”“由此可见” mark a **supported consequence or motivated design choice**: in mathematical/logical deductions and empirical causal attributions, the stated premise and evidence must establish every element of the conclusion; in engineering design rationales (`因此采用……` / `因此，系统在算法侧按能力划分为……`), the stated problem or constraint must explain and motivate the chosen mechanism and its scope without implying no alternative design exists. If a conclusion clause introduces an extra architectural layer or component not motivated by the premise (for example, “单一算法很难同时覆盖三类任务，因此系统按能力划分为四个层次”，where the fourth layer is the OS and hardware rather than an algorithmic capability), restrict the `因此` sentence to what the premise motivates and state the extra layer separately (“因此，系统在算法侧按能力划分为导航层、大脑层与小脑层。底层运行时与硬件层为各算法模块提供执行与设备支撑。”，`需修` if unbridged).
- “然而” marks a genuine tension or contrast;
- “相反”“反之” mark **opposite poles along the same evaluation dimension** (for example, short vs. long input, or independent vs. coupled steps). When positive applicability cases (such as context capacity or data permission) and negative/constrained cases (such as inter-step state dependency or single-model capability saturation) belong to **different orthogonal dimensions**, connecting them with “相反” fabricates a binary opposition (`需修`); introduce the governing factors in an umbrella sentence/clause and unpack each dimension in parallel (`structure.md` §3.3);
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
- **Abstracts and conclusions** keep framing and closing sentences at the report's macro contribution level, stating honest methodological positioning (such as literature synthesis vs. original experimentation) without elevating local baseline controls, worked examples, or minor appendix verification scripts to headline methods or primary conclusions (`structure.md` §1.1, §2.2).
- **Architectural and protocol design explanations** establish the concrete failure pathology in the scenario before introducing the design mechanism and how it blocks that pathology (`structure.md` §3.2), avoiding unmotivated prescriptive mandates (`面向……任务，系统须结合 A 与 B`).
- **Report introductions and chapter openings** identify the problem and scope under `structure.md` §2.4: question-driven survey/comparison reports—and introductory comparison tables, baseline-principle sections, and body chapter openings across genres—do not pre-announce unargued cross-section findings or act as TOC previews; original empirical, method, theoretical/formal-proof, or system-design papers and reports may close the Introduction with a concise contribution and headline-result/main-theorem summary, and standalone technical briefs without a separate abstract may open with core validation conclusions.
- **Descriptions of established systems and architecture slides** state module roles, capabilities, and mechanism categories (for example “触发安全阈值或发生执行异常时立即停机”), rather than enumerating granular failure modes or low-level action steps (such as “样件编号不符” or “移至测试位置上方”).
- **Detail sections, module pages, and spoken scripts** lead with core substance matched to the page's rhetorical role (§1.6)—mission & scope → grouped joint actions → shared effect (primary mechanism before resource/quantitative benefit) → headline deliverable on project/experience pages (including personal integration/field-testing experience); plain umbrella concept → bottleneck → mechanism & model/physical carrier (plus verifiable validation progress when present in the source, and optional conceptual role anchors) on research pages; what/why/advantage on technical-choice pages; core problem, architectural idea, and delivered artifact/interface on system-architecture/deliverable specification pages; established skeletons on system-survey and academic-talk pages—rather than chronological activity logs, peripheral preconditions, uncontextualized fault triggers, long entity/component lists, low-level tooling details, table-field recitations, or sample IDs.

### 5.5 Cross-section technical mechanism consistency and companion-view sync

Descriptions of how modules interact, hand off control, or transform signals must remain technically consistent across all sections, slides, equations, diagrams, and companion views in the same document.

- **Inspect actual equations and diagrams before wording handoffs**: do not infer stage handoffs from slide titles alone. For example, if one page's control equation defines admittance control as adding a force-driven pose correction $\Delta x$ onto the nominal trajectory, the preceding page must not describe an incompatible exclusive “移交控制权” that implies discarding the trajectory input; describe the actual phase transition accurately (e.g., “切入导纳控制阶段，结合力反馈完成最后几厘米的下压”).
- **Verify operating regimes across levels**: check frequencies, isolation layers, inputs, and outputs across overview and detail sections so that no module is assigned contradictory roles or operating regimes.
- When synchronizing a written report, match the chapter title and running head exactly (§7). Keep introductory tables within the scope of `structure.md` §2.4, even when the abstract reports a finding.
- **Synchronize companion views on revision**: when revising a mechanism, term, timing, or scope in body/spoken text, update all companion views in the same document (abstracts, cue cards, summary tables, section headings, word/time estimates, and QA tables) so no stale contradiction remains—while preserving any user-locked wording.

## 6. Density and concision

### 6.1 Remove repetition and consolidate sub-mechanisms in syntheses

State each point once at the appropriate level. Abstracts, introductions, and conclusions serve different functions and must neither recycle the same sentence with minor substitutions nor re-unpack lower-level sub-mechanisms where an upper-level synthesis is required:

- **Consolidate parallel sub-mechanisms by information increment and omit body-table number dumps in abstracts and main conclusion sections (`需修`)**: judge repetition by **information increment** rather than sub-effect or word counts. When two or more sub-phenomena or experimental variants establish the same macro conclusion without adding a distinct applicability condition, evidence tier, opposite result, or necessary limitation (for example, minority correct answers assimilated by a wrong majority, majority correct answers disturbed by wrong derivations, and accuracy dropping over extra rounds after role differentiation), merge them into one bounded macro synthesis (`多轮交互相较于独立采样投票未能稳定提高准确率；在部分数学推理任务中，即便引入角色分化与多智能体强化学习，增加轮次仍会导致准确率下降`). Leave per-benchmark/per-ablation score and token breakdowns, proof-internal prior parameterizations, and external empirical screening heuristics whose cross-domain transferability is unverified to body analysis or limitations/discussion sections—whereas when a quantitative threshold or parameter estimate is itself a core finding of the study, retain the value together with its applicable conditions (`structure.md` §2.2, §2.9).
- **No repeating content owned by adjacent body chapters or co-speakers**: in a multi-chapter report or team presentation, identify what neighboring body chapters or speakers own before drafting. State only the brief handoff interface (what artifact is received or delivered) and omit restating checks, constraints, or mechanisms owned elsewhere (for example, do not re-explain authorization verification, safety-threshold loading, or limit-exceeded shutdown procedures in an execution chapter when a dedicated safety chapter already owns them); when a downstream body chapter's argument, theorem, threshold evaluation, or architectural selection directly depends on conditions established in an earlier chapter, a concise recap of those load-bearing conditions, baselines, assumptions, and established results is valid, while full derivations, execution workflows, and per-item data tables remain in the owning chapter. Abstracts, main conclusion sections, and standalone synthesis tables or decision trees remain exempt when summarizing the core governing conditions established across body chapters (while still omitting full derivations, execution workflows, and per-benchmark tables).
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

### 6.5 Avoid second-person reader address and stock meta-labels

Follow the shared-style canonical source's exact rules (`需修` if violated unless overridden by an explicit user/template requirement):
- **No second-person reader address (`你……` / `"you ..."`)**: write standalone technical and academic documents for an engineer/researcher reader without conversational second-person address.
- **Ban `“边界”` in headings and prose**: replace it with the concrete meaning needed in context (scope, supported claim, limitation, applicable condition, difference, or stop condition); when it appears as an explanatory label, remove both the label and its attached commentary rather than renaming the label.
- **Ban `“不做什么”` in headings and prose**: remove the label and the explanatory content introduced by it; do not replace it with another meta-label (`limitation`, `non-goal`, `scope`, etc.) unless the user explicitly asks to retain that content.
- **Ban `“一句话”` in headings and prose** (such as `一句话主线`, `一句话总结`, `用一句话概括`): use the direct label or state the content directly without deleting substantive body prose.
- **Avoid gratuitous negative directives (`“不要……”` / `"don't X"`)**: state the positive action unless omitting the negative would leave a real, likely error that positive wording cannot disambiguate.

### 6.6 Natural phrasing

Prefer natural human syntax to polished AI-style symmetry. Do not produce neat triples, antithetical pairs, or evenly sized paragraphs
when the content does not require them.

## 7. Titles, captions, tables, and lists

- **书面报告的标题体例**。检查对象限于作者拟定的各级章、节及下级标题文字与对应的动态章节页眉（如 `\leftmark`、`\chaptermark`）：统一采用无结构分隔标点的名词短语，逐级、跨章对照，禁用冒号、结构分隔用一字线连接号（—）、破折号、问号、斜杠、西文中点等结构标点，禁用“两类”“四类”等结构计数词（即使全篇统一使用同一种结构标点或计数也判为 `需修`）。含连词或共用中心语的单一名词短语标题内部按 GB/T 15834 使用顿号并列（如“数据集、基线与评价指标”“需求分析、系统架构与模块实现”）属于合规表达，无连词或中心语的词串拼盘（如“异源分片、拓扑裁剪、真值核验”）仍判为 `需修`。固定模板页眉页脚信息（如含书名号《》的课程名、刊物名或年份）、自动或手工生成的章/节/条目序号（如“第一章”“1.1”“（1）”）、正文段首加粗主题句或列表导语、“单智能体”“多步”等对象限定词、正式作品或标准名称的书名号，以及专有技术名称、通用技术缩写与标准复合技术名词内部的固有符号（如 `RISC-V`、`C++`、`GPT-4o`、`I/O`、`TCP/IP`、`编码器—解码器`）均不属于违规标点或结构计数。
- **章名与动态页眉**。逐章比对章标题文字与对应动态章节页眉的标题文字，必须逐字相同。LaTeX 同时核对 `\chapter`、`\chaptermark`、可选短题及排版后的动态章节页眉（排除固定模板页眉栏）。章名与对应动态页眉的标题文字有任何出入，包括残留旧题、缩写或同义改写，均为 `需修`。
- **章、节标题的职责**。除“绪论/引言”“相关工作”“预备知识”“问题形式化”“研究方法”“理论分析”“实验”“实验设置”“结果与分析”“消融实验”“总结与讨论”“主要结论”“研究局限与展望”等通用结构标题外，章、节标题须界定研究对象与讨论范围；当上级章、节标题已确立全局研究对象，或全文总标题已唯一确立单一全局研究对象且当前小节位于通用结构标题之下、不存在跨对象切换歧义时，下级标题可直接命名局部模块、子对象或评测维度（大小标题分别界定整体对象与局部问题，无需层层重复全局主语）。问题对比与评估类标题（含末章）不得提前写入具体实证结论、未证比较胜负或优胜机制组合（`examples.md` §17）；方法、架构与系统设计类标题（`structure.md` §1.3）及形式推导/理论分析类标题可直接命名本节紧邻正式定义、构建或证明的模块、算法、数学对象、性质维度（如“均衡存在性与唯一性”“遗憾界下界与极小极大最优性”）或标准领域概念，禁用生造压缩词与未经解释的罕见缩写。幻灯片副标题的做法不适用于报告章、节标题。
- Other titles name their subject directly. Restrict “从 A 到 B” to a single entity progressing along one continuum, such as simulation to hardware. An input and its output do not form such a continuum (e.g., “从获准程序到可信记录”).
- **Slide title hierarchy**: the main title (H1) names the scope the page focuses on, at the level of the question the page answers within the deck (“研究问题一：多智能体的适用条件”“多智能体通信方式设计”). It names a scope, not the page's content: picking representative mechanism or result words from the page (“异源分片控噪与拓扑裁剪节流”) or joining the page's panels into “A 与 B”“A、B 与 C” (“工程选型矩阵、真值核验黑板与跨模块展望”) fails. A coordinate main title is valid only when the scope itself consists of parallel items of equal rank, such as a module overview naming its two research questions. The subtitle bar (H2) states the page's condensed content (“两类适用条件与两类不适用情况”) or how the page unfolds (“关于按序发言、中心摘要提炼、交流拓扑成本核算、外部工具核验的讨论”) in plain words; listing the page's parts in reading order is a valid unfolding (“跨智能体协作定位、真实轨迹失效分布与核心研究问题”), and a loose `关于……的讨论` form is preferable to compressing labels to fit a short bar. The hierarchy holds under every presentation mode: when a mode favors assertion titles, the assertion goes into the subtitle bar and the main title keeps the scope. Panel headings name each panel's specific object or finding. Every level follows §3.1 and §3.4: no coined labels and no term that a later page introduces.
- **Slide key-phrase emphasis**: in bullet cards, mark one or two decisive phrases or short clauses per bullet (the mechanism or formal property that decides the conclusion, such as “单个智能体对正确答案的期望信念不随讨论轮次变化”“中心节点统一提炼摘要”) in the deck's accent color, bold. The emphasis stays on the decisive phrase rather than the full bullet, replaces summary banners, and is separate from the §3.2a term anchor.
- Figure captions identify what the figure shows and any condition needed to read it. Prefer a concise noun phrase; do not merely
  retell visible layout, and on slides do not retell the process already shown in the figure.
- Figures, tables, and their captions in written reports are self-explanatory when read apart from the body (GB/T 7713.2—2022): no bare
  non-common abbreviation or undefined term in a caption, table title, axis label, or legend (§3.2a tier 3). Quantity–unit labels on
  axes and table columns use the form `量的名称或符号/单位符号`.
- Table headers name dimensions precisely and avoid repeating the same filler word across adjacent columns.
- Bullets in analytical prose are complete statements when they describe mechanism, evidence, or consequence.
- Labels and noun-phrase titles remain concise; full sentences are reserved for content that asserts a relation or result.
- Use a list when items share a real dimension; prefer a paragraph when sequential reasoning or causality matters.

## 8. Final language checklist

Use this index as a post-drafting self-check entry point. This file and `structure.md` explain the prose and structural rules, `examples.md` holds full before-and-after cases, and `review.md` §8.2 provides the operational verification checklist and severity adjudication (`需修` / `建议` / `需本人判断`):

1. **Grammar, translationese, collocations, comparisons & surface accuracy** (`review.md` §8.2 item 1): §§2.1–2.6, §2.8 (spoken clause subjects and noun heads: §1.6).
2. **Causal, polar-contrast & general connective logic** (`review.md` §8.2 item 2): §1.1, §5.3 (orthogonal multi-factor applicability paragraphs: `structure.md` §3.3).
3. **Anti-coinage, draft-label expansion, single-explanation English terms & single-sentence information load** (`review.md` §8.2 item 3): §2.7, §3.1, §3.2, §3.2a, §3.4.
4. **Spoken-prose naturalness, abbreviation calibration, transitions & rehearsal/notes format** (`review.md` §8.2 item 4): §1.5, §1.6, §2.6, §3.1a, §3.2.
5. **Page-type skeleton, single-topic focus, report headings, slide title hierarchy & core-first substance** (`review.md` §8.2 item 5): §1.6, §3.1, §5.4, §6.1, §7.
6. **Adjacent-chapter / co-speaker ownership, macro-synthesis sub-mechanism consolidation & intra-document non-repetition** (`review.md` §8.2 item 6): §6.1 (`structure.md` §2.2, §2.9, §5).
7. **Ordinary Chinese semantics, audience-calibrated terminology, open questions, single-pass definition order & self-explaining labels** (`review.md` §8.2 item 7): §3.1, §3.1b, §3.2, §3.3, §3.4, §4.6.
8. **Cross-section mechanism consistency, canonical-term stability, chapter–running head identity & companion-view sync** (`review.md` §8.2 item 8): §1.6, §3.2a, §3.3, §5.5, §7 (`structure.md` §2.6, §2.10, §4).
9. **Evidence fidelity, inference scope, epistemic tier separation, audience-resolvable citations & formal declarative register** (`review.md` §8.2 item 9): §§1.1–1.5, §1.7, §2.5, §§4.1–4.2, §4.4, §§6.2–6.6, §7 (`structure.md` §§2.7–2.9).
10. **User-edit preservation & revision fidelity** (`review.md` §8.2 item 10): §1.6 (`review.md` §8.1; `../SKILL.md` Working contract).
11. **Macro structure, non-roadmap openings, topic-first leads, reading order, methodological positioning, paragraph causality & keywords** (`review.md` §8.2 item 11): §1.5, §3.4, §§5.1–5.2, §5.4, §6.1 (`structure.md` §§1–4).
12. **Section-calibrated condition granularity, core-premise/limitation retention & defensive-qualifier stripping** (`review.md` §8.2 item 12): §2.7, §§4.3–4.5.
