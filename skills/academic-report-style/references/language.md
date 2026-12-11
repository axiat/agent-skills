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

### 1.5 No presentation navigation or meta-framing in written prose and slide canvases

In written reports and on slide canvases, remove instructions whose only function is to manage attention, describe the document's own performance, or refer to earlier drafts:
“看三条证据”“记住这个结构”“这个数先记下”“本页只做一件事”“本节先讲……”“下面来说……”“旧图”“之前那版”“原来的写法”。On slides, also remove
meta-navigation badges and inferred labels such as “【本次重点】”“【思考落点】”“本次不讲”“论证”“官方”。

Self-reference also includes two subtler forms that must be removed:

- **Chapter/slide number pointers in technical prose or slides**: replace “承接第 02、04 章”“第 04 章约束” with the actual upstream system or object (e.g., “获准程序”“安全阈值”).
- **Structural-count self-reference**: do not count the layout blocks the reader can already see (e.g., “分解为四个阶段与三项支撑”“包含以下三个模块”). State the mechanism or let the diagram show the structure directly.

In written prose and on slide canvases, replace meta-openings such as “本节先讲……” directly with the substantive claim or topic sentence. In **speaker notes and spoken scripts**, brief macro-section signposts at section openings (such as “下面汇报我的求职规划。”“首先介绍我的背景。”“下面介绍目标职业的核心需求。”“下面依次介绍具体经历，先看……”) are natural spoken transitions permitted by `AI_SHARED_MEMORY.md`; slide-layout walkthroughs (“第一行是……”“左侧卡片是……”“标红部分……”“看三条证据”) and exam-answer labels (“对照岗位要求……”) remain forbidden in speaker notes as well.

### 1.6 Speaker notes and spoken scripts (讲稿 / 口述稿)

Speaker notes and spoken rehearsal scripts are **natural, speakable Chinese prose** about the subject, written for immediate auditory comprehension rather than visual scanning:

- **Separate slide-canvas precision from spoken narrative arc (画布细节承载与口播高层主线分工)**:
  - Slide canvases carry fine-grained precision: subsidiary sub-metrics (such as unit-test coverage % alongside a headline release scale), complete multi-card enumerations, parenthetical subtitle scope tags, complete test or applicability conditions, and low-level protocol or implementation details.
  - Spoken prose operates at listening speed and keeps the high-level arc:
    - **Keep cover and opening introductions compact**: state greeting, identity, and clean topic or role title without repeating parenthetical subtitle breakdowns that a later slide unpacks.
    - **State technical resource benefits formally and preserve sole/primary quantitative results**: express resource optimizations in formal spoken Chinese (`压缩固件体积`、`节省片上内存占用`, never casual slang like `省内存`). Omit secondary sub-metrics only when a stronger headline metric already anchors the slide; when a verified figure on the slide or source is the sole or primary quantitative result for that page or module, retain the concrete figure in speech (`同时节省了 50% 的 RISC-V 内存占用`), without inventing numbers absent from sources.
    - **Sample multi-card enumerations with `等` and drop adjacent-sentence lexical echoes**: when an overview slide displays 3–4 parallel cards, name 2–3 concrete technical items closed with `等` rather than reading every card label or abstract organizational bucket aloud; across consecutive spoken sentences, omit redundant example items that echo words just spoken in the preceding sentence (e.g., after `目标是让质量检查可靠、不被绕过`, write `定位修复了并发重复写入等隐蔽漏洞` without repeating `和检查绕过`).
- **Distinguish spoken phrasing from slide shorthand (画布书面简写与口播自然语体分离)**: slide canvases may use compact terminology and common written shorthand, whereas spoken prose must read aloud as natural spoken Chinese while keeping core technical verbs accurate (部署、注入、编码、分割、融合、调度、校验等):
  - Replace stiff written contractions or compressed bench-test shorthand with natural spoken phrasing (e.g., `无` → `没有`, `至` → `到`, `亟需` → `很需要` / `迫切需要`, `后轮架空` → `将车轮架起完成架车测试`), keep natural perfective aspect markers (`了`) on completed milestones, and separate distinct validation stages into clauses with valid human/system subjects (`先在室内将车轮架起完成了架车测试，在户外场地也完成了自动驾驶实车验证`, rather than subsuming bench testing under `实车验证` or making an activity noun like `现场自动驾驶` the subject of `完成了实车验证`).
  - Split long pre-nominal modifier chains (`……的……的……`) into natural sequential clauses so listeners can parse them in one pass, and retain natural spoken pronouns, progressive markers, and deictic transitions (`现在正在研究……`、`我在……`、`这里，难点是……`、`我已经完成……`、`一套是……；一套是……` for two parallel items; `开发中，我还定位出……` when adding an extra discovery) rather than clipping subjects or counting items stiffly (`三方面还有差距`).
  - Remove synonymous overlays (e.g., avoid `V2 重构`; say `重构` directly) and name concrete systems, platforms, or roles on first mention rather than vague category paraphrases.
  - **Keep full, uncompressed verbs in action sentences**: write complete spoken clauses with explicit subjects/objects and natural transitions. Do not replace technical action sentences with telegraphic 2–4 character fragments chained by `、` (e.g., avoid “核验执行许可、加载安全阈值、越限即停” or “完成搬运、对准、下压、贴合、归档”) or coined compressions; a brief upfront workflow-stage scope overview naming standard phases before `这一整套流程` (followed by full-verb sentences detailing what was built) and established multi-noun engineering phrases (`整机部署联调`、`端侧推理优化`) remain valid. Every spoken sentence must pass a read-aloud check.
- **Prioritize immediate listener comprehension (以听众即时听懂为最高标准)**:
  - **Calibrate English terms, abbreviations, and technical glosses**: written reports and slide canvases may retain established English abbreviations broadly (§3.2), whereas spoken delivery gives listeners no visual backtrack:
    1. **Filter stack/sub-metric tokens by canvas-vs-spoken role**: leave secondary library/framework names, binary formats, wire protocols, bus standards, and sub-category breakdowns (`TensorRT / ONNX`, `ELF`, `RSP`, `objcopy`, `Tracepoint`, `JsonLogic`, `CAN`, or sub-counts folded into a headline total) on the slide canvas, and state the functional capability or aggregate metric in speech (`端侧推理优化`, `底盘控制驱动`, `跨核日志展示系统`, `段对齐缺陷`, `七百多个应用`).
    2. **For concepts actually spoken, choose Chinese vs. English by auditory recognition for the audience**: **expand** workflow or organizational shorthand whose concise Chinese form is smoother and clearer by ear (`CI` → `持续集成平台`, `OTA` → `系统升级`); **retain** foundational CS, systems, or robotics identifiers that technically trained listeners parse faster in English than via Chinese circumlocution (`DAG`, `gdb` / `gdb-stub`, `IMU`, `GNSS`, `RISC-V`, `ARM`, `AI`, `GPU`, or `ROS 2` when ROS itself is the spoken subject) as well as established venue, model, or hardware proper names (`IJCAI`), optionally paired with a short Chinese category noun (`DAG 数据结构`, `gdb 风格的调试能力`, `雷达/IMU/GNSS 多路数据`) rather than replacing the term with a verbose multi-clause paraphrase.
    3. **Gloss only genuinely unfamiliar terms, never self-explanatory domain vocabulary**: provide a plain Chinese gloss when a project-internal or cross-discipline term would otherwise be opaque to the stated audience, and never prepend patronizing baby-talk explanations to standard technical terms that CS, engineering, or review-panel listeners already understand (e.g., say `端侧推理优化`, never `让模型本地跑得快的端侧推理优化`).
  - **Avoid long entity/module lists and low-level tooling trivia**: do not rattle off four or five organizations, teams, or internal modules in sequence (summarize by role or name only the one or two most representative entries); omit low-level implementation tools or internal environment labels that carry no meaning for the audience (e.g., `JsonLogic`, `FAT/Mirror`).
  - **State actual work share and counterpart ownership accurately**: when describing one project inside a full-time role, reflect its true share of the job (e.g., “我工作的一部分是持续集成平台的重构”); when reporting cross-organization or external handoffs, name the specific counterpart organization when bare “团队” would be ambiguous (e.g., “上报芯片厂商工具链团队”).
  - **Keep spoken grammar, verb selection, and noun-head collocations exact**:
    - Spoken sentences obey the same subject-predicate precision as written prose (e.g., “目标岗位的需求覆盖……” rather than “目标岗位覆盖……”; after an existential `有` clause such as “制造和物流等行业有许多劳动密集型工作和较为危险的工作”，supply an explicit anaphoric subject “这些都可以借助机器人来完成” rather than dropping the new subject; name a concrete tool or actor rather than an abstract action noun as subject of `支持了……`, e.g., “一套是 gdb-stub 调试代理，为新核心支持了 gdb 风格的调试能力”).
    - **Prefer `使用` / `采用` for self-coded data structures and algorithms in speech, reserving `借助` for external leverage**: in spoken engineering prose, prefer `使用` or `采用` for data structures and algorithms directly implemented by the speaker (`使用 DAG 数据结构设计算法`), while using `借助` for external agents, companion hardware cores, or auxiliary platforms (`借助机器人来完成`、`借助带操作系统的 ARM 核`); established mathematical/theoretical collocations in written academic prose (`借助李雅普诺夫函数`) remain valid.
    - **Retain idiomatic noun heads and verify shared-head coordination collocations**: keep required noun heads rather than truncating verbs or modifiers into bare objects (`从……招聘启事来看`、`完成……系统集成验证工作`、`学习……推理优化技术`, §2.6).
- **Substantive transitions, concrete motivation, and accurate connectors (跨页衔接、具体场景切入与真实逻辑连接)**:
  - Bridge every cross-slide topic shift through a substantive link (`围绕这一方向……`、`开学读博之后我主要研究……`、`系统迭代离不开工程基础`) or, at macro-section openings, a concise spoken signpost (`首先介绍我的背景。`、`下面介绍目标职业的核心需求。`、`下面依次介绍经历，先看……`), never leaving an abrupt unbridged cold cut across slides or relying on `｜` to mask one.
  - Motivate research or engineering directions with **concrete real-world tasks and working conditions** (e.g., “当前，制造和物流等行业有许多劳动密集型工作和较为危险的工作，这些都可以借助机器人来完成”) rather than rhetorical self-explanation (`之所以……是因为……`) or abstract industry clichés (`从实验室演示走向稳定部署`).
  - Remove exam-answer framing such as “对照岗位要求……”. Recount chronological experience in real temporal order rather than parallel boilerplate such as “一方面……另一方面……”; conversely, connect parallel responsibilities within one role using additive connectives (`并`) rather than fabricating a sequential `先……再……` order. For future or post-hire plans, include explicit prospective verbs or modals (`入职后，我计划先独立承担……`、`后续会进一步加强储备`) rather than stating future roles as bare declarative facts.
- **Follow the page-type spoken skeleton (按页型划分单页骨架)**:
  - **Project, engineering, or personal-experience page**:
    1. Bridge from the preceding page, then establish the overall system/project mission and personal end-to-end workflow scope (varying goal phrasing naturally across consecutive slides instead of repeating `目标是……` on every page).
    2. Group joint core technical actions under one explicit subject before stating their shared engineering effect (do not insert the effect after the first action and leave the second action dangling).
    3. State each module's primary functional mechanism before its quantitative or resource benefit (`支持……经共享内存传给 ARM 核输出，同时节省了 50% 的内存占用`), name the target beneficiary explicitly on adaptations (`为新核心支持了……`), and follow with the headline deliverable/scale.
    4. Point out a genuine difficulty briefly only when one actually exists (avoid unframed chronological activity logs and manufactured difficulties).
  - **Research or in-progress method page**: open with a **plain umbrella concept** (e.g., “机器人的记忆系统”) before introducing specialized mechanism names (“共享技能与情景记忆”“双层记忆构想”), then present the core bottleneck, mechanism design, and current validation progress; describe mechanism endpoints by their **actual technical carrier and function** rather than pointing back to an internal diagram box label (“巩固回慢层”), and when contrasting two complementary mechanisms in speech, optionally close each dense mechanism clause with a brief conceptual role anchor (e.g., `……完成“记忆”；……完成“学习”`) so listeners grasp the functional division immediately.
  - **Technical-choice page (algorithm, framework, controller)**: lead with (1) what it is (core mechanism), (2) why it fits the scenario, and (3) its key advantage or trade-off. Do not bury the core point under peripheral preconditions or step-by-step operational trivia (such as “确认视野没有遮挡” or “先移动到夹具上方”).
  - **System-integration or deliverable page**: lead with the core engineering problem, the main architectural idea, and what artifact is produced and delivered downstream. Do not recite component lists, table fields/columns, or illustrative sample IDs (such as `B-01`, `B-02`) as a mechanical inventory.
  - **External system-survey page**: retain the three-paragraph expert-report skeleton (system positioning and target users → “在技术实现上” one representative mechanism → core focus).
  - **Academic-talk page**: retain the established research-question, method, empirical evidence, and implication chain.
- **Describe concrete facts rather than evaluative labels (客观描述事实，替代评价性标签)**: report verified results with concrete venues, topics, industrial platforms, role titles, artifacts, or measured outcomes instead of prestige or evaluative labels (for example, say “本科在 IJCAI 发表过视频目标分割论文” rather than “本科发表过人工智能顶会论文”, and name concrete platforms and roles on first mention), and omit self-deprecating or weakening qualifiers (state “发表” directly instead of “合作发表” when author-order breakdown is not requested). When a setting specifically asks for individual scope or authorship rank, state the concrete responsibility or rank plainly.
- **No layout narration or source lines**: do not inventory visual elements, components, or repositories, do not append a source line, and do not narrate “第一行是……”“标红部分……”. Name a figure only while citing its content.
- **Dual-format convention, sentence-per-line rehearsal layout, and bidirectional file check (排练稿按句分行与多格式双向核验)**:
  - **Rehearsal manuals (排练稿 / 排练手册)**: format multi-sentence slide scripts as **one sentence or one semantic beat per line** (with an optional blank line before a concluding summary or troubleshooting beat) so the speaker's eyes can track position easily on a narrow teleprompter window instead of scanning a dense paragraph; use light breath/pause cues (`/` or `｜`) sparingly only for mid-sentence pauses, and `**加粗**` for vocal emphasis, ensuring the underlying prose still transitions smoothly once markers are stripped.
  - **Embedded PowerPoint speaker notes and TTS scripts (e.g., `notes_to_audio.py`)**: by default (and whenever TTS is used), write pure spoken prose with zero breath/pause marks (`/` or `｜`), Markdown emphasis (`**`), bracketed stage directions (`[过渡]` / `[停顿]`), headings, bullet markers, or duration lines (retaining clean per-sentence line breaks in PowerPoint notes; spell out numbers or percentages for TTS when literal reading would be awkward, e.g., “百分之六十八”; keep per-slide title/timing note lines only when updating an existing non-TTS deck that already establishes that note-header template).
  - **Bidirectional check across companion presentation files**: when `.pptx`, legacy `.ppt`, rehearsal `.md`, or packaged submission archives coexist, check each file's SHA-256 against its recorded baseline hash (when available); whenever no baseline exists, timestamps were skewed, or multiple files differ from baseline, compare modification times and diff extracted slide/notes text across formats (extracting legacy `.ppt` notes directly from OLE2 via `ppt-master/scripts/source_to_md/ppt_to_md.py` rather than `soffice --convert-to pptx`, which drops `RT_Notes`). Preserve newer user-edited `.ppt`/`.pptx` wording and sentence breaks as authoritative rather than overwriting from a stale `.md`, strip `｜`/`**` when writing PPTX notes, update word/time summary headers in the rehearsal `.md` and companion metadata, and flag suspected IME homophone typos or cross-view factual discrepancies explicitly rather than silently overwriting user text or propagating typos.

### 1.7 Audience-resolvable citations (manuscripts vs. slides)

- **Written reports and manuscripts**: cite papers, standards, official documents, datasets, or source code in the requested citation format. Local repositories, private notes, and file paths can guide retrieval but cannot serve as audience-facing evidence.
- **Slides**: a figure or table taken from a paper may carry its in-paper locator beside it (figure/table number or section, e.g., `原文 Fig. 3`、`§4.2`); the paper's own source (title, authors, venue, year, arXiv id) is annotated only on the slide that first introduces that paper. No other source lines, citation footnotes, or provenance labels appear on slide canvases; keep those citations in the written manuscript or task evidence notes.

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

Scores of different systems, models, or architectures on the same benchmark are a static comparison: write `A 为 x，B 为 y`, `x 对比 y`, or `较单智能体提高 Δ`. Change verbs such as `由 x 升至 y` and `从 x 降到 y` describe one system changing across rounds, training steps, or versions; applied to different systems they describe a process that did not happen (`F1 由 7.23 升至 24.38` for a multi-agent system against a single agent → `F1 得分 7.23 对比 24.38`). Changing one setting inside the same pipeline is an intervention and may take a change verb when the baseline setting is named (`较同轮同时发言将准确率由 46.2% 提升至 58.8%`).

### 2.6 Parallelism and shared-head coordination follow meaning

Parallel grammatical forms are useful only when the content is genuinely parallel. Do not shorten or distort terms to make rows,
bullets, or headings look symmetrical. Semantic precision and intelligibility outrank visual or rhetorical symmetry.

When coordinating two items before a shared head noun (`A 和 B + 中心语`), verify that `A + 中心语` and `B + 中心语` are each idiomatic on their own. If `A` is a physical substance or object whose failure or action requires its own event noun, retain `A`'s event noun rather than truncating it into the shared head (for example, write “刹车油泄漏和充电故障”, not “刹车油和充电故障”), and retain required noun heads rather than truncating modifiers or verbs into bare objects (for example, “传感器标定与滤波技术” after “学习”, or “参考公开招聘信息” rather than “参考公开招聘”).

### 2.7 Long sentences (soft preference, lowest priority)

Sentence length is a soft readability preference. It ranks below meaning, grammatical completeness, every hard rule in this file,
and in particular below the ban on compressed coinages (§3.1) and the term-introduction rules (§3.2a). When shortening a sentence
would conflict with any of them, keep the longer sentence.

- **When to split**: the sentence contains multiple independent claims, a hidden subject change, several nested conditions, more than
  one causal step, or a semicolon chain of independent propositions, and each resulting sentence stays clear and unambiguous. Keep a
  compact mechanism in one sentence; splitting it only to reduce length loses the relation between its parts.
- **Allowed shortening operations (only these two)**:
  1. split at a clear logical joint and restore in the new sentence the subject, condition, or referent it needs (for example, open the
     second sentence with “该设定下……” so the premise of the first sentence still governs it);
  2. delete a qualifier that the context already establishes or that repeats within the sentence (`未裁剪的完整通信图` →
     `完整通信图`; a condition the reader assumes by default, or one stated in the preceding sentence, need not be restated; a phrase
     repeated across three parallel items can be stated once in the lead sentence). A condition that limits the claim's scope (§4.3:
     task, dataset, model, budget, evaluation setting) stays stated at least once in the sentence, paragraph lead, or table caption
     that governs the claim; deleting it is a change of claim, not a shortening.
- **Compression is not a shortening operation**: shortening never introduces a new coinage, abbreviation, or literal calque of an
  English term, never drops a required noun head or verb (§2.6), never stacks verb phrases with `、`, and never replaces a
  descriptive phrase with a short label that was not defined in exactly that form. Fusing several modifiers into one stacked noun
  label is compression: rewriting `不经通信、未经额外训练的单智能体单次作答` as `零样本单智能体单次作答` is allowed only when
  `零样本单智能体单次作答` itself was introduced earlier; an earlier definition of `零样本单智能体` covers reuse of `零样本单智能体`
  only, so the shortened clause keeps its own predicate (`零样本单智能体独立作答一次`). If compression is the only way to shorten a
  sentence, keep it long.
- **Restraint**: when most sentences are already readable, target only sentences of five or more clauses, or with a semicolon chain
  of independent propositions; leave other sentences of up to four clauses unchanged. Parallel definitions carrying explicit enumerators
  (`（1）……（2）……`) may stay in one sentence. If a split makes the meaning harder to follow, keep the original sentence.
- **Severity**: a long written sentence is at most `建议`. A coinage, calque, stacked noun label, or dropped noun head introduced
  while shortening is `需修`. The spoken-script rules in §1.6 (splitting long pre-nominal modifiers for listeners) keep their own severity, and their
  fixes follow the same two shortening operations.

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
  - 适用范围：为缩短句长（§2.7）、追求对称或节省版面而产生的压缩同样适用本条；英文术语的字面直译压缩并拟人化的造词（例如把 homogeneous agents 写成未经界定的「同质成员」）也属于本条，按 §3.2a 的三档方式处理。本条优先级高于 §2.7 的句长偏好：二者冲突时保留较长但不含压缩词的表达。
  - **源文档草稿不构成术语依据**：作者本人的报告、论文或讲稿仍在修订，或带有早期草稿痕迹时，其中的临时复合修饰词（如“同质成员”“单调版本守卫”“强因果串行状态耦合”“非对称核验”“摘要策展”“双基线账本”）不因出自源文档而豁免本条，搬入摘要、幻灯片、图内标签或讲稿前同样展开。只有该学科文献中稳定通用的术语，或源文档按 §3.2a 正式界定过的术语，才按既定术语保留。源图表内部的标签同样适用：作者持有图源（.tex、TikZ、绘图脚本）时，先在图源中改写再截图（例：“单调版本守卫”→“校验版本不回退”，“底座已饱和或成本倒挂”→“单智能体已够用或成本高于收益”）。

Label a component by its actual role: 运行框架、系统软件、计算硬件、通信协议、决策模块. Do not repeat a vendor or project prefix already
carried by the heading unless needed for disambiguation.

**画布与口播通用自明性（Self-Explaining）**：
- **禁止凭空抛出无上下文内部词**：画布与口播须让初次接触材料的读者或听众当场读懂，禁止在缺少前文或紧邻解释时直接抛出依赖内部语境的简称或黑话（例如未作交代的“三阶段”“四方链路”“自愈”）。确需使用时，先交代所指或紧邻阐明机制，否则直接展开为直白中文表述。
- **删去受众无感的底层实现细节**：画布与口播仅保留支撑当前论点或机制理解的信息，去掉与主线无关的底层实现工具名、内部流水线或环境代号（如 `JsonLogic`、`FAT/Mirror`）。
- **单页主题聚焦**：每一页画布及其对应口播只围绕本页单一主题展开，不将相邻页职责或其他模块的零散内容杂糅进本页。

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

Keep an established English term or abbreviation when it is clearer to the intended audience in written reports or on slide canvases. At first use, provide a Chinese explanation or expansion in the §3.2a format when the term is not common knowledge in the audience's field; afterwards keep one form. For spoken scripts and speaker notes, apply the two-step calibration in §1.6: leave secondary stack/format/protocol tokens (`TensorRT / ONNX`, `ELF`, `RSP`, `JsonLogic`) on the slide canvas while stating the capability functionally in speech; for concepts actually spoken, expand workflow shorthand (`CI` → `持续集成平台`) and retain foundational CS/systems/robotics identifiers (`DAG`, `gdb-stub`, `IMU/GNSS`, `RISC-V`, `ARM`) alongside established venue/platform proper names (`IJCAI`), optionally paired with a short category noun (`DAG 数据结构`).

### 3.2a English technical concepts entering Chinese prose (three tiers)

Aligned with GB/T 7713.2—2022《学术论文编写规则》 and common Chinese graduate-thesis conventions: scientific and technical terms
follow the standard names published by the 全国科学技术名词审定委员会 (searchable at 术语在线) or, where none is published, the name
widely used in the field's Chinese literature; a term stays consistent throughout the document; a non-common foreign term or
abbreviation is annotated with its original form and explained at first occurrence; the abstract, titles, and figure/table captions
are self-explanatory. Handle each English concept by one of three tiers.

1. **Ordinary technical objects: use the field's standard everyday Chinese word, without personification or coinage.** Translate
   `agents` as “智能体”, `peer agents` as “其他智能体” or “相邻节点” (match the source's graph or protocol meaning), and
   `minority response` as “少数智能体生成的候选答案”. Name the actual technical entity (智能体、模型、节点、样本、候选答案); social or
   human nouns applied to agents, models, or their outputs, such as “成员”“同伴”“其余 $n-1$ 人”“少数派”“团队”“点名”, are
   personification and count as `需修`, unless the source itself defines that metaphor as a term.
2. **Core foreign terms reused later: anchor them at first occurrence in the body as `**中文术语**（English Term，缩写，即……）`.** This
   tier covers terms with no accepted unique Chinese translation, terms whose literal translation is not self-explanatory, and
   standard terms from another discipline that the target audience may not know (for example “鞅” for a computer-science audience).
   Bold only the
   Chinese term; inside full-width parentheses give the English original (with its common abbreviation, if any), then a 一句话技术界定
   introduced by “，即……”. Afterwards reuse the same Chinese term in plain text without repeating the
   parentheses or bold. Examples:
   - **同质智能体**（Homogeneous Agents，即各节点共享同一基础模型与相同提示词配置的智能体，对应 $\pi_i=\pi_0$）
   - **异质智能体**（Heterogeneous Agents，即采用不同基础模型、不同角色提示词或经参数训练分化出独立策略 $\pi_i$ 的智能体）
   - **鞅**（Martingale，即给定当前历史信息时，下一轮正确信念概率的条件期望恒等于当前轮信念概率的随机过程）
   - **多数同化效应**（Majority Conformity，即少数智能体生成的正确答案在多轮交互中被占多数的错误结论覆盖的现象）
   A non-common abbreviation used later follows the same anchor (`**多智能体辩论**（Multi-Agent Debate，MAD，即……）`) and is then
   used in one fixed form. Abbreviations that are common knowledge in the field (for example GPU, CPU) need no anchor. Bold is the
   anchor mark in formats that support it (Markdown, Word, LaTeX `\textbf`); in plain-text targets keep the parenthesized form only.
   Use the anchor for core terms the argument relies on repeatedly; a term mentioned once is better written as a plain description.
   The abstract and the body are read independently, so a term already explained in the abstract is still anchored at its first
   occurrence in the body.
3. **Abstract, titles, and figure/table captions: self-explanatory on their own.** Readers often scan these first, so they carry no
   bare non-common abbreviation or rare term. In the abstract, write plain descriptions (“各智能体”“少数智能体”); if a non-common
   term or abbreviation is unavoidable there, give its full name or explanation at its first occurrence in the abstract, because the
   abstract is read independently of the body. Captions state the meaning directly (for example, 图 2.1 的图题写“五个共享同一模型与
   提示词的同质智能体”). Titles avoid uncommon abbreviations, acronyms, codes, and formulas. The formal bold + English + definition
   anchor belongs at the first definition in the body, not in the abstract, titles, or captions.

Channel-specific use: slide canvases may use the parenthesized English (`同质智能体（Homogeneous Agents）`) with the definition in a
short label or the speaker notes, without the bold anchor format; a cross-discipline standard term on which the page's conclusion
depends (for example “鞅” for a computer-science audience) carries the full `（English Term，即……）` definition inline at its first
canvas use and may be one of the page's key-phrase emphases (§7); speaker notes and spoken scripts state the Chinese meaning in speech and
omit the parenthesized English (§1.6). A calque that is neither a standard term nor anchored at first use is an ad-hoc compression
under §3.1 (`需修`).

### 3.3 One concept, one name

Establish one canonical name for each concept and use it across the abstract, body, figures, tables, conclusion, slides, and notes.
Do not alternate between near-synonyms for stylistic variety. Pairing an established written abbreviation on a slide canvas (e.g., `CI`) with its canonical Chinese full name in spoken notes (`持续集成平台`) per §1.6 and §3.2 is consistent, provided each channel keeps one fixed form.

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

Define an unfamiliar term's role and context at or before its first use, before later analysis relies on it (GB/T 7713.2—2022 requires
non-common terms and abbreviations to be explained at first occurrence; §3.2a gives the format).

Avoid introducing non-standard acronyms that are rarely reused. Retain source terminology that is standard in the field or formally
defined in the source (§3.2a) unless a local terminology list says otherwise; ad-hoc labels in a source draft are expanded under §3.1.

**Questions precede their answers.** A research question stated in an introduction, an abstract's purpose sentence, or a deck's
opening slide uses dimensions the reader understands on entry (“该如何设计通信方式（包括发言时序、交流拓扑、上下文管理方式与结果核验机制），
才能提升准确率并控制通信开销”). The specific solution that later evidence selects (“中心摘要提炼”), a task form not yet introduced
(“分片噪声”), or a conclusion verb (“控噪”“裁剪拓扑”) placed inside the question presupposes the answer and confronts the reader with terms
defined only later. The same holds for titles and labels on any page that precedes the page presenting the answer.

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
- **Detail sections, module pages, and spoken scripts** lead with core substance matched to page type (§1.6)—mission & scope → grouped joint actions → shared effect (primary mechanism before resource/quantitative benefit) → headline deliverable on project/experience pages; plain umbrella concept → bottleneck → mechanism & model/physical carrier (with optional conceptual role anchors) on research pages; what/why/advantage on technical-choice pages; core problem, architectural idea, and delivered artifact on integration/deliverable pages; established skeletons on system-survey and academic-talk pages—rather than chronological activity logs, peripheral preconditions, uncontextualized fault triggers, long entity/component lists, low-level tooling details, table-field recitations, or sample IDs.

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
- **Slide title hierarchy**: the main title (H1) names the scope the page focuses on, at the level of the question the page answers within the deck (“研究问题一：多智能体的适用条件”“多智能体通信方式设计”). It names a scope, not the page's content: picking representative mechanism or result words from the page (“异源分片控噪与拓扑裁剪节流”) or joining the page's panels into “A 与 B”“A、B 与 C” (“工程选型矩阵、真值核验黑板与跨模块展望”) fails. A coordinate main title is valid only when the scope itself consists of parallel items of equal rank, such as a module overview naming its two research questions. The subtitle bar (H2) states the page's condensed content (“两类适用条件与两类不适用情况”) or how the page unfolds (“关于按序发言、中心摘要提炼、交流拓扑成本核算、外部工具核验的讨论”) in plain words; listing the page's parts in reading order is a valid unfolding (“跨智能体协作定位、真实轨迹失效分布与核心研究问题”), and a loose `关于……的讨论` form is preferable to compressing labels to fit a short bar. The hierarchy holds under every presentation mode: when a mode favors assertion titles, the assertion goes into the subtitle bar and the main title keeps the scope. Panel headings name each panel's specific object or finding. Every level follows §3.1 and §3.4: no coined labels and no term that a later page introduces.
- **Slide key-phrase emphasis**: in bullet cards, mark one or two decisive phrases per bullet (about 2–10 characters: the mechanism or result that decides the conclusion, such as “期望准确率不随讨论轮次增加而提高”“中心节点统一提炼摘要”) in the deck's accent color, bold. The emphasis stays on the phrase rather than the full sentence, replaces summary banners, and is separate from the §3.2a term anchor.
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

1. Subjects, predicates, objects, pronouns, and modifier scopes are clear; no dangling opening clause, meta-subject switch, typo, missing character, or truncated word remains.
2. No hidden subject switch or misaligned comparison remains.
3. Terms have ordinary, source-faithful meanings, one canonical form without same-word different-sense collisions, audience-appropriate specificity (no unnecessary out-of-domain jargon or context-free internal terms such as “三阶段”“四方链路”“自愈”), and aligned label-to-body logic.
4. Zero AI-coined compressed four-character compounds, unnatural ad-hoc 2–4 character compressions, or undefined/personified calques of English terms remain (`需修`), including any introduced while shortening sentences; English concepts follow the three tiers of §3.2a (standard everyday term, first-use bold anchor `**中文术语**（English Term，缩写，即……）` for reused core terms, self-explanatory abstract/titles/captions).
4a. Sentence length is handled as a soft preference (§2.7): only clean splits and deletion of default or repeated qualifiers; long sentences that cannot be shortened without compression or ambiguity stay long.
5. Technical verbs describe actual operations; spoken scripts and speaker notes pass a read-aloud check in natural spoken Chinese distinct from slide shorthand and follow all §1.6 and §2.6 rules (canvas-vs-spoken division preserving sole/primary quantitative results and formal resource phrasing, audience-calibrated abbreviations without patronizing glosses, shared-head collocations and required noun heads, valid clause subjects across distinct test stages, substantive transitions or macro-section signposts without cold cuts, prospective markers on future plans, sentence-per-line rehearsal `.md` vs. pure-prose embedded notes, and bidirectional companion-file checks).
6. Causal connectives (`因此`/`所以`/`从而`/`因而`/`由此可见`) satisfy premise-conclusion scope coverage; all connectives encode real relations.
7. Core substance leads each section/page according to its page-type skeleton (§1.6, §5.4), and each slide stays focused on its single topic without peripheral checks, long entity/component lists, low-level tooling details, uncontextualized fault triggers, or field/ID inventories.
8. Cross-section and cross-slide technical mechanisms agree with neighboring equations, control laws, and diagrams, and all companion views (headings, cue/summary tables, timings, QA) are synchronized.
9. Claims preserve evidence strength and conditions; unreported evidence is not treated as proof of absence.
10. Paragraphs have one job and substantive topic sentences; titles, captions, bullets, and notes follow their own genres.
11. Intra-document repetition, adjacent-chapter/co-speaker overlap, filler, decorative jargon, canned contrast, and self-navigation are removed.
12. Necessary limitations and uncertainty remain precise, and the revision introduces no new factual claim.
13. Slide titles follow the §7 hierarchy (main title = scope, subtitle bar = condensed content or unfolding); opening questions and early titles use no later answers (§3.4); scores of different systems are compared statically (§2.5); labels carried over from a source draft or from inside its figures are expanded (§3.1).
