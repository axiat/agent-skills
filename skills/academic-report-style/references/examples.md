# Revision examples

These examples demonstrate language and reasoning edits. They do not establish the truth of the underlying technical claims. Preserve
the evidence available in the actual document when applying them.

## 1. A noun string does not define the object on a slide

Original:

> NVIDIA Isaac OS：计算图与控制／AI 参考应用

Revised:

> NVIDIA Isaac OS：面向机器人应用的运行时框架

Rule: a slide label should identify the object and its role. For written report headings, apply §17.

## 2. The subject cannot perform the predicate

Original:

> 演示未报告系统延迟。

Revised:

> 论文仅给出演示，未报告系统延迟。

Rule: the paper reports or omits information; the demonstration itself does not author a report.

## 3. Unreported capability is not proven absence

Original:

> 该系统不具备在线适应能力。

Revised when the source simply contains no relevant experiment:

> 论文未报告该系统的在线适应实验。

Rule: absence of evidence and evidence of absence require different wording. A capability-absence claim needs additional primary-source
support.

## 4. Claim must match the compared conditions

Original:

> 同一机器人同时在仿真和硬件上运行，说明模型与本体耦合。

Revised:

> 同一机器人分别在仿真和硬件环境中运行，说明模型与部署条件耦合。

Rule: the stated evidence concerns deployment conditions, not a change of robot embodiment. Do not broaden the conclusion.

## 5. An example cannot support an unrestricted generalization

Original:

> 实验表明，多智能体协作优于单智能体。

Revised pattern:

> 在[任务]与[预算]条件下，[具体协作方法]相对[单体基线]的[指标]提高了[报告值]。

Rule: retain task, method, baseline, metric, and condition. Fill bracketed fields from the source rather than inventing them.

## 6. Colloquial operations become actual technical operations

Original:

> 把工具挂在 Agent 上，再将检索结果喂给模型。

Revised:

> 将工具注册到 Agent 的工具接口，并将检索结果作为上下文输入模型。

Rule: “注册”和“输入” describe the operations directly. The exact replacement still depends on the implementation.

## 7. Remove a canned contrast

Original:

> 该方法不是简单地增加 Agent 数量，而是重构协作机制。

Revised when the source specifies role allocation and message routing:

> 该方法通过调整角色分配和消息路由重构协作机制。

Rule: state the actual mechanism from the source rather than inventing one. Retain a contrast only when the rejected interpretation is concrete and relevant.

## 8. Replace decorative framing with the mechanism

Original:

> 该模块形成感知、规划与执行的闭环，为协作决策赋能。

Revised when the source describes this feedback loop:

> 该模块将执行反馈传回规划器，规划器据此更新后续动作。

Rule: identify the source-supported information flow and operation instead of using “闭环” and “赋能” as decoration. If the source omits the concrete flow, mark the missing mechanism instead of inventing one.

## 9. Make the topic sentence carry the point

Original:

> 值得注意的是，通信开销是一个非常重要的问题。

Revised in discussion after the evidence shows that communication overhead grows with agent count:

> 协作收益可能被随智能体数量增长的通信开销抵消。

Rule: replace an empty importance marker with the specific trade-off supported by the paragraph. Use “可能” only when the evidence does not establish the effect
unconditionally.

## 10. Split a hidden subject switch

Original:

> 协调器汇总各成员结果并完成投票，从而显著降低了任务成本。

Revised:

> 协调器汇总各智能体结果并执行投票。实验结果显示，该机制在[条件]下降低了[成本指标]。

Rule: separate the mechanism from the measured outcome and preserve the conditions that support the outcome.

## 11. Preserve the core premise while stripping stacked defensive qualifiers

Original (missing core premise):

> 该方法适用于资源受限场景。

Original (stacked defensive qualifiers and personified noun):

> 除单纯优化通信延迟外，在未引入额外硬件加速且评测多个分布式基准的设定下，当各成员能够访问共享状态存储时，该方法往往适用于资源受限场景。

Revised when applicability requires access to a shared state store:

> 在各智能体能够访问共享状态存储的条件下，该方法适用于资源受限场景。

Rule: retain the decisive premise that determines whether the claim holds (`在各智能体能够访问共享状态存储的条件下`), strip stacked defensive caveats and secondary benchmark reminders in synthesis statements (`language.md` §4.3, §4.5), and use the standard technical noun (`智能体`, avoiding personified `成员`, `language.md` §3.2a).

## 12. Convert defensive limitation into positive scope

Original:

> 本研究并不试图证明该结论适用于所有多智能体任务，而只是关注讨论与投票两类机制。

Revised:

> 本研究关注多智能体讨论与投票两类机制。

Rule: state the actual scope once without narrowing or expanding the original terms. Keep a separate limitation only when it affects interpretation and is not already clear from the scope.

## 13. Faithful translation over literal symmetry

Original:

> Developer resources：开发资源

Revised:

> Developer resources：开发者资源

Rule: translate the intended audience and source meaning, not merely the surface words.

## 14. Replace an opaque label with a plain mechanism

Original:

> 兼容性需部署者对照元数据核查。

Revised when this is the actual behavior:

> 运行时不自动检查接口匹配，部署者需要对照元数据核查兼容性。

Rule: name who performs which operation and what the runtime does or does not do.

## 15. A caption should add reading information

Original:

> 图 2 展示了左侧的消息输入和右侧的投票输出。

Revised pattern:

> 图 2 [条件]下协调器的消息聚合与投票流程

Rule: use a concise noun phrase that identifies the subject and reading condition conveyed by the figure. Do not merely describe where visual elements are placed or retell the process already visible on a slide.

## 16. Speaker notes discuss the subject rather than the layout

Original:

> 第一行是消息传递，标红部分是最终结果，大家记住这个数。

Revised pattern:

> 协调器先聚合各智能体的关键证据，再依据投票规则生成汇总决策。图中结果显示，在[条件]下，该机制使[指标]由[初值]变为[结果]。

Rule: use formal spoken prose about mechanism and evidence. Fill values from the actual source.

## 17. 书面报告的章标题与节标题

| 反例（需修） | 正例 | 修改依据 |
|---|---|---|
| 多智能体协作采用消息路由机制来提高协作效率。 | 多智能体协作中的消息路由机制 | 将效果判断留给正文 |
| 单智能体推理—行动回路及其两类结构性瓶颈 | 单智能体执行回路及其固有瓶颈 | 去掉一字线连接号与结构计数 |
| 协议职责划分：单智能体外部工具接入与跨智能体互操作 | 外部工具接入与跨智能体交互的协议分工 | 用名词短语直接说明协议的分工范围 |
| 适用条件分析：何时有必要采用多智能体系统？ | 多智能体系统的适用条件分析 | 去掉冒号与问句，同步章名与页眉 |
| 多智能体系统四类适用场景与选型决策树 | 多智能体系统的典型适用场景与选型决策树 | 去掉结构计数，保留适用场景与选型任务 |
| 真实轨迹失效分布：任务核验失效与长程任务偏离机理 | 现有多智能体系统的失效分布与成因 | 补足多智能体系统这一研究对象，具体失效类型留给正文 |
| 相同输入下的多轮辩论：信念更新的鞅性质与多数同化效应 | 相同输入下的多轮辩论与独立投票对比 | 列出比较双方，定理性质与实证现象留给推导和实验 |
| 超长输入与多工具检索：注意力稀释与上下文隔离 | 超长输入与多工具检索中的多智能体协作 | 界定输入条件与协作问题，机制留给正文定义 |
| 多步执行中的状态一致性保障：外部真值核验与带版本控制的共享黑板 | 多步有状态任务中的结果核验与状态同步 | 界定核验与同步问题，具体方案组合留给正文比较 |

章名已改为“多智能体系统的适用条件分析”时，若页眉仍为“适用条件分析”，即使两者都没有标点，也判为 `需修`。对应的 LaTeX 正例如下。

```tex
\chapter{多智能体系统的适用条件分析}
\chaptermark{多智能体系统的适用条件分析}
\section{相同输入下的多轮辩论与独立投票对比}
```

逐级、跨章检查全篇标题并核对实际页眉。即使去掉冒号，“多轮辩论中信念更新的鞅性质”仍提前写出了结论。章、节标题只交代研究对象与范围（`language.md` §7，`review.md` §8.2 第 5、8 项）。

## 18. Do not add detail to sound academic

Original factual statement:

> 该方法使用中心协调器。

Unjustified revision:

> 该方法采用基于分层联邦式拓扑的中心协调器，实现高效鲁棒的协同决策。

Correct action:

> 该方法使用中心协调器。

Rule: additional architecture and evaluation language introduces unsupported claims. Formal style does not license factual expansion.

## 19. Expand AI-coined compressed four-character compounds

Original:

> 大脑负责多外形抓取，小脑通过柔顺调姿实现精密贴合，测试后完成留档剔除。

Revised:

> 大脑负责抓取不同外形的样件，小脑顺着受力方向自动调整姿态，使样件底面贴平热源；如果测试后发现安装偏差超出公差，系统会保留原始记录并将其排除在比较之外。

Rule: non-standard four-character coinages and ad-hoc 2–4 character compressions (“多外形抓取”“柔顺调姿”“精密贴合”“留档剔除”“测后”) are severe defects (`需修`), never stylistic preferences. Expand them into natural Chinese clauses.

## 20. Do not compress verbs in spoken scripts

Original (spoken script):

> 系统依次完成核验许可、加载阈值、跨工位移动、样件抓取与测后归档。

Revised (spoken script):

> 任务启动后，移动底盘先驶向目标工位，随后机械臂抓取样件并搬运到测试位置，测试结束后再把实验记录回传给上游系统。

Rule: spoken scripts and speaker notes must pass a read-aloud check with full verbs and natural clauses—do not chain compressed action fragments with `、` or hide compressed verbs behind empty light verbs such as “完成/实现”. (Also omit upstream safety checks owned by another chapter.)

## 21. Fix a dangling opening clause and meta-subject switch

Original:

> 安全模块审核放行实验任务单之后，这一部分主要说明机器人如何在真实实验台上完成安装与测试。

Revised:

> 执行程序通过安全审核后，机器人系统负责在真实实验台上完成散热样件的安装与测试。

Rule: the main clause after a temporal lead-in must continue with the technical actor rather than jumping to a document meta-subject (“这一部分主要说明……” combines a subject-predicate mismatch with self-navigation).

## 22. Match causal connective (`因此`) scope to its premise

Original:

> 单一算法很难同时覆盖跨工位移动、抓取不同外形的样件以及精细安装三类任务，因此系统按能力划分为导航层、大脑层、小脑层以及底层运行时与硬件四个层次。

Revised:

> 这几个阶段对能力的要求差异很大，单一算法很难同时覆盖跨工位移动、抓取不同外形的样件以及精细安装，因此我们在算法侧按能力拆分，并结合底层系统与硬件，将整套架构划分为四个层次。

Rule: “因此” requires the premise to entail every part of the conclusion. When the conclusion adds a component outside the premise (such as the OS and hardware layer), bridge the added factor explicitly instead of stretching the causal link.

## 23. Lead with core rationale or deliverable instead of peripheral steps or field lists

Original (spoken script for a technical-choice slide):

> 首先检查相机视野没有遮挡、确认工位空闲、加载预设安全阈值，再按节点顺序触发移动命令，最后到达工位停车。

Revised (spoken script):

> 任务调度侧采用行为树，把实验流程拆分为模块化的条件节点与动作节点；相比线性脚本或有限状态机，行为树天然支持前置检查与异常回退，逻辑清晰且便于扩展。

Original (spoken script for a deliverable slide):

> 记录包包含运行编号 B-01、夹紧图像、位姿字段、六维力曲线、风扇转速回读和环境温度六列；发现 B-01 偏差超限时改用 B-02 重测。

Revised (spoken script):

> 每次测试结束后，系统会自动打包交付一份标准实验记录给 AI4Science，把测温曲线与安装凭证、实际运行参数和异常标记绑定在一起；若事后复核发现安装偏差，系统会隔离异常记录并触发重新安装与复测，确保回传数据真实可比。

Rule: lead technical-choice explanations with what it is, why it fits, and its advantage; lead deliverable explanations with the core engineering problem, architectural idea, and produced artifact rather than reciting peripheral checks, table columns, or sample IDs.

## 24. Align cross-section technical mechanism with equations and calibrate jargon to the audience

Original (Slide A prose for a CS audience, where Slide B's admittance equation adds $\Delta x$ onto the nominal trajectory):

> 到达预装夹位上方后，VLA 将控制权移交给导纳控制器，由导纳控制器沿名义轨迹下压完成装夹并撤出风道。

Revised:

> 机械臂到达安装位置上方后，系统切入接触柔顺控制阶段，依据腕部六维力反馈计算位姿修正量并叠加到原定轨迹上，完成最后几厘米的下压；样件固定好后，机械臂撤出测试区域。

Rule: ensure stage handoffs match neighboring equations (do not state an exclusive “移交控制权” when the next slide's admittance law adds $\Delta x$ onto the trajectory), and replace unnecessary out-of-domain mechanical jargon (“预装夹位”“名义轨迹”“装夹”“风道”) with plain Chinese for a non-mechanical audience.

## 25. Project/experience spoken script: bridge, lead with the overall objective, expand workflow shorthand, and drop low-level tooling

Original (spoken script):

> 对照岗位要求，我在全职工作中负责 CI 平台 V2 重构｜先引入 JsonLogic 规则引擎，在 FAT/Mirror 环境下配置审批、构建、回滚与发布四方链路，兼容旧流水线后逐步替换，解决了无权限审计、发布周期长的问题，服务平台组、测试组、运维组、发布组和安全组五个团队。

Revised (spoken script, assuming the preceding slide covered system-development experience):

> 积累了前期系统开发经验后，在全职期间，我工作的一部分是持续集成平台的重构，总体目标是缩短发布周期，并补齐权限审计。具体做法是引入统一的规则引擎，把审批、构建、回滚和发布环节串联起来，服务了平台、测试、运维等多个团队；过程中主要的难点在于需要兼容旧流水线，上线时采取了先兼容、再逐步替换的方式。

Rule: follow the project/experience page skeleton (cross-slide bridge → overall objective → concrete actions and deliverables → genuine difficulty briefly stated), remove exam-answer framing (“对照岗位要求”) and hard-cut `｜`, state actual work share accurately (“我工作的一部分是……” rather than implying the entire full-time job was one project), expand workflow shorthand into full Chinese names in speech (`CI` → `持续集成平台`; see §28 for retaining foundational CS/systems identifiers), remove redundant overlays (`V2 重构` → `重构`) and written contractions (`无`), drop low-level tooling (`JsonLogic`, `FAT/Mirror`) and context-free internal terms (`四方链路`), summarize long team lists instead of reciting five names, and preserve original facts without inventing mechanisms.

## 26. Spoken phrasing: natural chronological flow, objective outcomes, split modifiers, and exact subject-predicate match

Original (spoken script):

> 一方面，我本科期间合作发表了一篇面向工业场景的基于多传感器融合的无标注缺陷检测顶会论文；另一方面，进入研究生阶段后我将这套方法迁移至嵌入式平台，针对系统亟需降低推理延迟的问题做了部署优化。从匹配度看，目标岗位覆盖算法研发与底层部署。

Revised (spoken script):

> 本科阶段，针对工业场景的缺陷检测任务，我基于多传感器融合设计了一套不需要人工标注的检测方法，并在 IJCAI 发表了一篇论文。进入研究生阶段后，我把这套方法迁移到了嵌入式平台，针对系统迫切需要降低推理延迟的问题，重点优化了推理部署。目标岗位的需求覆盖算法研发与底层部署，这两段前后衔接的经历正好对应这两个核心方向。

Rule: recount chronological experience in real temporal order instead of using parallel “一方面……另一方面……”; describe verified outcomes concretely by venue, topic, or artifact rather than substituting evaluative labels (e.g., “在 IJCAI 发表过视频目标分割论文” rather than “发表过人工智能顶会论文”), and omit self-deprecating qualifiers (“发表” rather than “合作发表” when author-order breakdown is not requested); split long pre-nominal `的` chains and convert written contractions (`无`/`至`/`亟需`) into natural spoken Chinese while retaining accurate verbs; and keep spoken subject-predicate pairs exact (“目标岗位的需求覆盖……” rather than “目标岗位覆盖……” when referring to role requirements).

## 27. Canvas and spoken self-explaining: remove context-free internal terms, align labels with body logic, and prevent same-word collisions

Original (slide card and matching spoken note):

> 卡片标题：三阶段自愈架构
> - 感知阶段：使用平台采集传感器日志
> - 诊断阶段：平台汇总异常并定位根因
> - 恢复阶段：自动执行策略回滚，同时展示平台在高校竞赛中的获奖情况
>
> 口播备注：这套三阶段自愈架构由平台完成日志采集、根因定位和策略回滚，同时该平台也获得过高校竞赛奖项。

Revised (when the three components correspond to the edge node, diagnostic service, and control system; move the competition award to an achievements slide):

> 卡片标题：异常监测与自动恢复流程
> - 状态监测：边缘节点采集传感器日志
> - 根因定位：诊断服务汇总异常并定位根因
> - 自动恢复：控制系统自动执行策略回滚
>
> 口播备注：在异常监测与自动恢复流程中，边缘节点先采集传感器日志，诊断服务汇总异常并定位根因，随后控制系统自动执行策略回滚。

Rule: make slides and spoken prose self-explaining—replace context-free internal shorthand (“三阶段”“自愈”) with transparent descriptions, keep one word bound to one concept rather than letting “平台” refer to three different entities on the same page, align every label's dimension with its body text, unpack compressed spoken verb chains into full verbs, and move off-topic content (such as competition awards) to its own dedicated slide so each page stays focused on its single topic.

## 28. Spoken script vs. slide canvas division: group core actions before shared effect, lead with mechanism before quantitative benefit, and retain recognizable CS terms

Original (rehearsal script packed into one dense paragraph across four slides; the slides already display: Slide A `制造与仓储场景劳动密集型与危险作业机器人替代需求`; Slide B `阶段拆分、统一触发与基于 DAG 的企业发布规范前置单次编排时序校验 → 降低配置难度、提升可复用性；核心模块单元测试覆盖率 22%→45%+；支撑 700+ 应用 5000+ 次合规生产发布`; Slide C `借助 Linux ARM 核为新引入的裸机 RISC-V 小核独立构建跨核日志（节省 50% RISC-V 内存占用）与 GDB Stub 适配，完成 ELF 段对齐缺陷临时规避并上报华为编译器团队`; Slide D `入职后阶梯：端侧部署与整机联调 → 逐步主导复杂场景架构设计`):

> 之所以转向工业机器人，是因为制造和仓储有大量劳动密集与危险作业，需要机器人从实验室演示走向稳定部署。｜在持续集成重构中，我拆分可复用阶段并统一触发规则，降低了配置难度，提升可复用性，核心模块单元测试覆盖率从 22% 升到 45% 以上；同时借助 DAG 数据结构设计算法，针对企业发布规范里发布间隔严格的难点只算明确等待、不计普通任务耗时，把复杂时序校验压缩到一次编排中，截至今年三月支撑七百多个应用五千多次合规生产发布。｜在底层项目中，目标是借助 Linux ARM 核给新引入的裸机 RISC-V 小核独立补齐两套调试工具：一套是跨核日志展示系统，省内存的同时支持 RISC-V 小核经共享内存传消息给 ARM 核输出；一套是 gdb-stub 适配，支持读写内存、寄存器和设置断点。排查数据缺失时，我定位出自研编译器的段对齐缺陷，做了临时规避并上报编译器团队。｜基于以上研发积累，入职后，我先独立承担端侧部署和整机联调，逐步主导复杂场景架构设计。

Revised (rehearsal `.md` formatted one sentence/beat per line, adding substantive cross-slide transitions, keeping subsidiary metrics and low-level rules on the slides, and preserving the sole quantitative engineering result on the debug slide):

> 当前，制造和仓储等行业有许多劳动密集型工作和较为危险的工作，这些都可以借助机器人来完成。
>
> 系统迭代离不开工程基础。在持续集成平台的重构中，我拆分可复用阶段并统一触发规则，使用 DAG 数据结构设计算法把企业发布规范中复杂的时序校验压缩到一次编排中，降低了配置难度，提升了可复用性。
> 截至今年三月，新平台支撑了**七百多个应用五千多次合规生产发布**。
>
> 除了上层平台，机器人还离不开底层调试。在底层调试项目中，我借助 Linux ARM 核给裸机 RISC-V 小核独立做了两套工具：
> 一套是跨核日志展示系统，支持 RISC-V 小核经共享内存传消息给 ARM 核输出，同时节省了 **50% 的 RISC-V 内存占用**；
> 一套是 gdb-stub 调试代理，为新核心支持了 gdb 风格的远程调试能力。
>
> 开发中，我还定位出**自研编译器的段对齐缺陷**，做了临时规避并上报华为编译器团队。
> 基于以上研发积累，入职后，我计划先独立承担**端侧部署和整机联调**，逐步主导复杂场景架构设计。

Rule: (1) motivate target directions with concrete real-world tasks (supplying explicit anaphoric subject `这些` after an existential `有` clause) rather than “之所以……是因为……走出实验室演示” slogans, and connect consecutive slides with substantive bridges (`系统迭代离不开工程基础`、`除了上层平台，机器人还离不开底层调试`); (2) leave subsidiary sub-metrics (`22% → 45%+`) and low-level rule mechanics on the slide canvas, **group joint technical actions under one explicit subject before stating their shared engineering effect**, **state each module's primary functional mechanism before its resource/quantitative benefit while keeping source-backed sole/primary quantitative results** (`节省了 50% 的 RISC-V 内存占用`, never reducing technical resource effects to casual `省内存`), and name both a concrete tool subject (`gdb-stub 调试代理`) and target beneficiary (`为新核心支持了……`); (3) in spoken engineering descriptions, prefer `使用` on self-implemented data structures/algorithms (`DAG 数据结构`) and `借助` on external entities/companion hardware (`机器人`、`Linux ARM 核`), mark extra deep-dive discoveries with `还`, specify counterpart team ownership when bare “团队” would be ambiguous, and mark future stages with prospective markers (`计划`).

## 29. Substantive cross-slide transitions, role-requirement bridging, no patronizing glosses, shared-head collocations, and research conceptual anchors

Original (embedded PowerPoint speaker notes—pure prose without `｜`/`**`—across cover, role-requirement, competency-match, system-integration, and research slides; the requirements slide lists `制造与物流场景劳动密集型及高危作业需求` and public job postings for `具身智能系统研发工程师`, the competency slide maps four matched engineering/research projects against three gaps, the integration slide records `室内后轮架起台架测试 + 场地自动驾驶实车验证；排除网络不通、电池鼓包、刹车油泄漏及充电故障`, and a dedicated four-path improvement-plan slide follows later in the deck):

> 各位评委老师好，我是北京航空航天大学 2026 级博士研究生张明，我的意向岗位是具身智能系统研发工程师，包括模型开发和机器人系统集成。
> （背景页结句：现在在北航读博，转向具身智能。紧接岗位需求页，无衔接：）制造和物流行业有许多劳动密集型工作和危险工作。从科研院所和机器人企业的招聘看，目标岗位的需求覆盖模型研发到现场交付全流程，包括模型训练和评测、让模型本地跑得快的端侧推理优化、整机部署联调和跨团队工程治理。
> 从这些需求看，我的四段经历和岗位有一定匹配度，分别对应实车集成、具身记忆研究、平台重构与底层调试；不过我在端侧推理优化、多机分布式训练和评测、复杂场景真机运行这些方面还有一定差距。
> 实车项目里，我从室内抬车测试到现场自动驾驶完成了实车验证，整个流程里解决了网络不通、电池鼓包、刹车油和充电故障等各类问题。
> 在研的双层记忆构想中，慢层总结通用规律；快层不再重复记，只记单靠共享知识和当前画面推不出的本轮事实，比如被遮挡物体的落点；系统周期性把新经验巩固到模型参数里，完成学习过程。

Revised (embedded PowerPoint speaker notes):

> 各位评委老师好，我是北京航空航天大学 2026 级博士研究生张明，我的意向岗位是具身智能系统研发工程师，下面汇报我的求职规划。
> （背景页结句：现在在北航读博，方向是具身智能。）下面介绍目标职业的核心需求。当前，制造和物流等行业有许多劳动密集型工作和较为危险的工作，这些都可以借助机器人来完成。从科研院所和机器人企业的公开招聘启事来看，具身智能系统研发工程师的工作内容一般覆盖从模型研发到现场交付的全流程，包括模型训练和评测、端侧推理优化、整机部署联调等。
> 从这些需求看，我的四段经历分别对应实车集成、具身记忆研究、平台重构与底层调试，与目标岗位有较好的匹配度；不过我在端侧推理优化、多机分布式训练等方面经验不足，后续会结合博士培养进一步加强储备。
> 实车项目里，我先在室内将车轮架起完成了架车测试，在户外场地也完成了自动驾驶实车验证；整个流程里解决了网络不通、蓄电池鼓包、刹车油泄漏和充电故障等各类问题。
> 在研的双层记忆构想中，慢层总结通用规律；快层不再重复记，只记单靠共享知识和当前画面推不出的本轮事实，比如被遮挡物体的落点，完成“记忆”；系统周期性把新经验巩固到模型参数里，完成“学习”。

Rule: (1) keep cover self-introductions compact when a dedicated requirements slide unpacks role scope later, allow concise spoken section signposts (`下面汇报……`、`下面介绍……`) in speaker notes while stating current doctoral focus neutrally (`方向是……`); (2) avoid cold cuts across macro-sections, connect industry tasks to the named role in job postings (`公开招聘启事`) and its typical scope (`一般覆盖……`), sample multi-card lists with `等` instead of reciting every card or abstract bucket (`跨团队工程治理`), and avoid redundant colloquial glosses (`让模型本地跑得快的`) on transparent technical terms (`端侧推理优化`); (3) on competency-match slides when the improvement-plan slide comes later, state supported fit plainly without self-undermining `有一定……还有一定……` repetition and close sampled capability gaps (`经验不足`) with a prospective forward commitment (`后续会……进一步加强储备`); (4) separate distinct test stages into clauses with valid human/system subjects (`完成了架车测试` vs. `在户外场地也完成了自动驾驶实车验证`, not `*现场自动驾驶完成了实车验证`) and ensure every coordinated item collocates with a shared head noun (`刹车油泄漏和充电故障`, not `*刹车油和充电故障`); (5) optionally close complementary research mechanisms with brief conceptual anchors (`完成“记忆”` / `完成“学习”`).

## 30. Restrained sentence shortening without compression

Original:

> 当各智能体使用相同的短文本输入且缺少外部验证器时，理论分析表明多轮辩论不会提高期望正确率，在多项推理与问答基准上，直接对多次独立采样进行多数投票即可达到准确率峰值，继续增加辩论轮次不再提升准确率。

Revised:

> 当各智能体使用相同输入时，多轮辩论不会提高期望正确率。此时直接对多次独立采样进行多数投票即可达到准确率峰值，继续增加辩论轮次不再提升准确率。

Rejected shortening (compression):

> 同质短输入、无验证器时辩论不增益；多基准投票即达峰值。

Rule: sentence length is a soft preference ranked below meaning and the ban on compressed coinages (`language.md` §2.7). Shorten only by splitting at a clear logical joint—linking the new sentence with a natural deictic anchor (`此时`) rather than stiff boilerplate (`该设定下，在多项……基准上`)—and by deleting repeated qualifiers or non-decisive defensive caveats (`短文本`、`缺少外部验证器`、`理论分析表明`) while keeping the core premise (`language.md` §4.3, §4.5). Never shorten by coining labels (`同质短输入`、`不增益`) or dropping noun heads; if compression is the only way to shorten, keep the long sentence.

## 31. English concepts: standard term, first-use anchor, self-explanatory captions

Original:

> 摘要：实验表明，同质成员之间的多轮辩论容易出现少数派被多数派同化的现象。
> 正文：同质成员之间的多轮辩论容易让少数派的正确答案被覆盖。
> 图 2.1 图题：同质成员辩论示意图

Revised:

> 摘要：实验表明，当各智能体共享同一模型与提示词时，少数智能体生成的正确答案在多轮辩论中容易被占多数的错误结论覆盖。
> 正文（首次定义处）　模型和提示词的差异可能影响各节点的回答。为控制这两项因素，实验让各节点使用相同的基础模型和提示词配置。这样的节点称为**同质智能体**（Homogeneous Agents，即共享同一基础模型与相同提示词配置的智能体）。若以 $\pi_i$ 表示节点 $i$ 的策略，以 $\pi_0$ 表示共同策略，则 $\pi_i=\pi_0$。图 2.1 展示了五个同质智能体的多轮辩论过程。
>
> 图 2.1 图题：五个共享同一模型与提示词的同质智能体的多轮辩论过程
>
> 正文（结合实验记录分析）　为判断讨论能否保留正确答案，研究者逐轮比较了各智能体的回答。实验记录显示，少数智能体起初回答正确，但在后续讨论中容易改为接受多数智能体的错误答案。这种现象称为**多数同化效应**（Majority Conformity，即少数智能体生成的正确答案在多轮交互中被占多数的错误结论覆盖的现象）。

Rule: follow the three tiers in `language.md` §3.2a, aligned with GB/T 7713.2—2022. Ordinary objects use the field's standard word without personification (`智能体`, not `成员`/`少数派`). A reused core term is anchored once at its first body definition as `**中文术语**（English Term，缩写，即……）` and then reused as plain text. The abstract and captions state the meaning directly, so they stay self-explanatory without the bold anchor.

## 32. Short-talk slides from one's own report: scope titles, questions without answers, expanded draft labels, static comparison

Original (agent drafts of a five-page group-talk section condensed from the presenter's own 40-page report, which was still being revised; the P3 bullet and the figure labels come from an intermediate revision, the rest from the first draft):

> P3 主标题：研究问题一：适用条件与负收益判据
> P3 副标题：上下文污染隔离、跨主体隐私隔离与两项负收益条件
> P4 主标题：研究问题二：异源分片控噪与拓扑裁剪节流
> P1 研究问题二：确需协作时，如何控噪、裁剪拓扑并阻断长程偏离？
> P4 要点：分片交互控噪准则：采用按序发言（One-by-One）配合中心摘要策展……且需 40 题调图
> P3 要点：……仍显著优于单智能体，F1 由 7.23 升至 24.38。
> P4 图内标签：版本化共享黑板；单调版本守卫

Revised (adapted slide example, governed by the slide hierarchy in `language.md` §7):

> P3 主标题：研究问题一：多智能体的适用条件
> P3 副标题：两类适用条件与两类不适用情况
> P4 主标题：研究问题二：多智能体通信方式设计
> P4 副标题：关于按序发言、中心摘要提炼、交流拓扑成本核算、外部工具核验的讨论
> P1 问题二：多智能体应如何通信以提高准确率并控制通信开销？
> P4 要点：采用按序发言配合中心节点统一提炼摘要……且需 40 道校准样本学习拓扑
> P3 要点：在长文档问答上仍显著优于单智能体（F1 得分 7.23 对比 24.38）。
> P4 图内标签（改 .tex 后重新截图）：带版本控制的共享黑板；校验版本不回退

Rule: (1) the main title names the scope the page focuses on, and the subtitle bar condenses its content or states how it unfolds; neither strings together representative mechanism words or the page's panels (`language.md` §7); (2) the opening question states the problem without prescribing the dimensions of the answer, while “控噪”“裁剪拓扑” are answers presented on later pages (`language.md` §3.4); (3) labels from the presenter's own draft and from inside its figures are expanded like any other coinage (`language.md` §3.1); (4) scores of two different systems are compared statically (`language.md` §2.5). The full deck pair is in `~/ppt-templates/references/report_to_short_talk/对照示例/`.

## 33. Honest methodological positioning and macro-level abstract framing

Original (abstract opening method statement and closing conclusion):

> 围绕“何种条件下确有必要采用多智能体系统”与“确需采用时如何组织低噪声通信与外部真值核验”两项核心问题，本文结合大规模真实执行轨迹的失效分布，在对齐采样预算与工具权限的单智能体基线下开展定量复算与机制分析。
> ……
> 本文进一步通过多约束协议对照实验验证了保留目标实体标识、保持关键约束路径连通与按版本号拦截过期写入三项协议要求，并结合云端部署案例归纳出多智能体系统选型决策树。

Revised:

> 围绕“何种条件下确有必要采用多智能体系统”与“确需采用时如何设计通信方式”两项核心问题，本文梳理并对比代表性理论与实证研究，系统分析不同任务场景下的多智能体协作收益与通信机制。
> ……
> 综合上述分析，本文最后梳理了多智能体系统的典型适用场景，并归纳出面向实际任务的架构选型决策树。

Rule: state a literature-based report's methodology honestly as synthesizing and comparing representative theoretical and empirical studies (`structure.md` §1.1, §2.2), avoiding phrasing that disguises secondary recomputation or literature synthesis as primary large-scale trajectory collection. Keep abstract opening questions free of later solution terms (`language.md` §3.4), and keep abstract framing and closing sentences at the macro contribution level rather than elevating local baseline-control details or minor appendix verification experiments to headline methods or primary conclusions (`structure.md` §2.2; `language.md` §5.4).

## 34. Retain only the core premise and strip stacked defensive pre-qualifiers

Original:

> 针对适用条件问题，理论推导与实验复算表明，当各智能体接收相同的短文本输入且缺少外部验证器时，未经额外训练的对称多轮辩论中单个智能体对正确答案的后验信念概率满足鞅性质，期望正确率不随讨论轮次递增。该设定下，在多项推理与问答基准上直接对多次独立采样进行多数投票即达准确率峰值，继续多轮讨论反而易使少数智能体得出的正确答案被占多数的错误结论同化。
> ……
> 针对通信与决策机制，在确需拆分输入开展协作的场景中，……但因仍需额外校准样本训练拓扑参数且在线推理成本成倍高于单智能体多次独立采样投票，该方法仅适用于确需运行多轮通信图时的开销控制。

Revised (synthesis after the body has defined the property and presented the evidence):

> 针对适用条件问题，在各智能体接收相同输入的对称多轮辩论中，单个智能体对正确答案的后验信念概率满足鞅性质：期望正确率不随讨论轮次增加而增大。此时直接对多次独立采样进行多数投票即可达到准确率峰值，继续多轮讨论反而容易使少数智能体得出的正确答案被占多数的错误结论同化。
> ……
> 针对通信方式设计，当任务输入分散于多个节点时，……但需依赖标注样本预先训练拓扑参数，且过度裁剪易切断关键信息路径。

Rule: in abstracts and high-level mechanism syntheses, retain only the core premise that determines whether the property holds (`在各智能体接收相同输入的对称多轮辩论中`) and strip stacked defensive pre-qualifiers (`短文本`、`缺少外部验证器`、`未经额外训练的`、`该设定下，在多项推理与问答基准上`, `language.md` §2.7, §4.3). Omit unattributed evidential lead-ins (`理论推导与实验复算表明`) and paragraph-redundant `确需……` reminders once the paragraph topic already establishes the scenario, stating concrete conditions and directional trade-offs directly (`language.md` §4.5).

## 35. Unpack relational translationese, align comparative collocations, and tighten comparative objects

Original:

> 即便引入多智能体强化学习训练差异化角色，在共享同一输入时，系统面对较强底座模型或更多讨论轮次仍会出现准确率回落，表现甚至低于未经额外训练的单智能体。
> ……
> 一是长文档研读或多工具检索超出单窗口有效注意力容量，需由子智能体在独立短窗口内分段提炼证据以实现上下文隔离，其表现显著优于直接读入完整长文本的单智能体与静态检索增强生成；……在后序动作严格依赖前序精确状态的串行任务中……

Revised:

> 即便引入角色差异化乃至结合强化学习训练，在共享同一输入时，增加讨论轮次仍会导致准确率下降，换用较强底座模型后部分任务的表现甚至弱于未经额外训练的单智能体。
> ……
> 长文档或多工具检索内容超出单窗口有效注意力容量时，由子智能体在独立短窗口内分段提炼证据以实现上下文隔离，其表现显著优于直接输入全文与检索增强生成；……在后序动作依赖前序状态的串行任务中……

Rule: unpack English-calqued `系统面对 + 内部组件/参数` structures into natural Chinese verb-object conditional clauses, place the conceptual shift (`引入角色差异化`) ahead of its training tool (`强化学习训练`), pair qualitative nouns (`表现`) with evaluative comparatives (`弱于`/`优于`) while reserving `低于`/`高于` for scalar metrics, and drop gratuitous intensifiers (`严格`, `精确`) on ordinary dependencies (`language.md` §2.1). Replace sprawling (> ~15-character) redundant modifier descriptions of standard baselines after `优于`/`弱于` with established concise names or plain verb-object phrases without coining compressed labels (`language.md` §2.5).

## 36. Expand orthogonal applicability factors in parallel without false `相反` pivots

Original:

> 除单纯利用并发调用缩短响应时间外，采用多智能体系统的必要性主要体现在两类场景：一是……；二是……。相反，在后序动作严格依赖前序精确状态的串行任务中，或当单智能体自身成功率已趋于饱和时，引入多智能体协调往往无法带来净收益甚至导致性能下降。

Revised:

> 多智能体系统的适用性主要取决于上下文规模、数据权限、步骤间的依赖关系与单模型能力等因素：长文档或多工具检索内容超出单窗口有效注意力容量时，……；多源敏感数据受访问权限限制无法汇入同一窗口时，……；在后序动作依赖前序状态的串行任务中，跨节点转述中间状态会导致性能显著下降；单智能体自身成功率已较高时，多智能体协作收益趋于饱和。

Rule: reserve `相反` / `反之` for opposite poles along the same evaluation axis (`language.md` §5.3). When positive applicability cases (context scale, data permissions) and constrained cases (inter-step state dependency, single-model capability) belong to orthogonal dimensions, open with an umbrella clause naming the governing factors and state each dimension's specific directional consequence in parallel clauses (`structure.md` §3.3), replacing double-retreat hedging (`往往无法带来净收益甚至导致性能下降`) with concrete effects (`language.md` §4.5).

## 37. Explain architectural designs through failure pathology, mechanism, and causal resolution

Original:

> 面向多步有状态任务，系统须结合外部真值核验与读写隔离、带版本控制的共享黑板，按数据源版本号拦截延迟到达的过期观测，防止未经检验的中间结果引发长程任务偏离。

Revised (after the two mechanisms have been introduced under `language.md` §3.4):

> 在多步有状态任务中，未经检验的中间结果沿调用链传递易使局部偏差逐级放大，异步交互下滞后到达的旧消息还可能覆盖最新状态。对此，引入外部真值核验可阻断错误结果向下游扩散，配合带版本控制的共享黑板拒收过期写入，能够有效防止状态回退与长程任务偏离。

Rule: replace unmotivated prescriptive mandates (`面向……任务，系统须结合 A 与 B`) with causal reasoning: first state why failure occurs in the task scenario (intermediate bias compounding along the call chain; delayed asynchronous messages overwriting newer state), then pair each introduced mechanism with how it blocks that failure mode (`structure.md` §3.2; `language.md` §5.4).

## 38. Align coordinated conceptual layers, replace bureaucratic legalese, and add clarifying English anchors

Original:

> 多智能体系统在此基础上扩展出多个并发或接力的决策单元……未能剥离多次独立采样投票本身的集成收益。
> ……
> 二是跨安全域敏感数据受权限约束禁止拼入同一窗口，须分置决策主体以实现跨主体数据隔离。

Revised:

> 多智能体系统在此基础上扩展出多个并行或串行的决策单元……未能剥离多次独立采样投票（Ensembling）本身的集成收益。
> ……
> 多源敏感数据受访问权限限制无法汇入同一窗口时，需由不同智能体分别处理以实现跨域数据隔离；

Rule: keep coordinated technical terms at the same architectural layer and register (`并行或串行` at the execution-topology layer rather than mixing asynchronous OS/I/O `并发` with colloquial `接力`, `language.md` §2.6). Replace stiff bureaucratic legalese (`分置决策主体`、`跨主体数据隔离`、`受权限约束禁止拼入`) with natural computer-science terminology (`由不同智能体分别处理`、`跨域数据隔离`, `language.md` §3.2a tier 1), and append a concise parenthetical standard English term (`（Ensembling）`) at first abstract mention when plain Chinese alone risks obscuring a formal statistical or algorithmic mechanism (`language.md` §3.2a tier 3).

## 39. Focus keywords on the top-level domain and core mechanisms

Original (keywords):

> 多智能体协作；适用条件；上下文隔离；通信机制；外部真值核验

Revised:

> 大语言模型；多智能体协作；上下文隔离；通信机制

Rule: choose keywords with literature-retrieval selectivity across the overarching foundation paradigm (`大语言模型`) and the report's core research object and primary mechanisms (`多智能体协作`、`上下文隔离`、`通信机制`), excluding non-selective generic question-dimension labels (`适用条件`、`选型建议`) and narrow local sub-techniques (`外部真值核验`) already covered by a primary mechanism (`structure.md` §2.3).

## 40. 研究问题与摘要

| 反例（需修） | 正例 |
|---|---|
| 围绕两项递进的核心研究问题展开分析 | 围绕两项核心研究问题展开分析 |
| 在何种任务特征与单模型能力水平下，引入多智能体系统反而会导致算力冗余或性能下降？ | 何种情况下引入多智能体系统反而会导致算力冗余或性能下降？ |

“两项”说明实际问题数量。“递进的”重复了问题之间已经可见的关系。任务特征与单模型能力水平是后文归纳的解释维度，问句只需指出待解释的现象。

摘要可独立概述有证据支持的结论，如“单智能体成功率较高时，多智能体协作收益趋于饱和”。将同一判断移到第 1 章开头作为提问前提，或直接当作第 2 章导言，均为 `需修`。正文在分析相应证据后再作归纳（`language.md` §3.4）。

## 41. 绪论文献总览表

末列将“核心机制与本文对比重点”改为“研究切入点与本文分析维度”，逐行将结论移至相应章节。下表各行示范如何从文献设置引出问题，实际设置以原文为准。

| 反例（需修） | 研究切入点与本文分析维度 |
|---|---|
| 后验信念概率序列构成鞅 | 各智能体接收相同输入时，它们对正确答案的判断如何随讨论轮次变化？ |
| MAD-oracle 仅代表理论上限 0.8259 | 给定同一组候选答案，不同选择规则如何影响准确率？ |
| 约 45% 的协作收益饱和经验阈值 | 在单模型成功率不同的任务上，引入协作后成功率如何变化？ |
| 在线推理费用仍达 1.58–8.68 倍 | 在同一任务上，不同通信方式的在线推理费用有何差异？ |

只换列名、删掉数字后保留胜负判断、用未介绍的方法名替代实验设置，均为 `需修`。原始数值及其比较条件和出处随分析保留（`structure.md` §2.4）。

## 42. 基线对比原则与各章导言

| 位置 | 反例（需修） | 正例 |
|---|---|---|
| 第 1.4 节基线对比原则 | 为比较长输入任务下的协作收益，先定义上下文隔离。 | 为区分增加采样次数与智能体交互各自的影响，比较时统一采样预算与工具权限。 |
| 第 2 章导言 | 缺少外部验证器的多轮自然语言互评与角色分化难以带来稳定的准确率提升。 | 在各智能体接收相同输入或分别接收部分输入的场景中，协作如何影响准确率？在多步任务中，协作又如何影响执行结果？ |
| 第 3 章导言 | 按序发言配合中心节点统一提炼摘要可先行传递关键证据并过滤局部干扰。 | 当证据分散在多个节点时，智能体之间的发言顺序与信息汇总方式如何影响证据传递和通信开销？ |

导言可以界定要比较的场景与问题层次。哪种机制有效及其原因由相应章节的证据说明（`structure.md` §2.4）。

## 43. 术语首现与跨节举证

**反例（需修）**。第 1.4 节在基线原则中引入“上下文隔离”，第 2.3 节先放示意图，再解释为什么需要分开处理输入。即使摘要已解释该词，正文仍缺少引入过程。

**正例**。第 1.4 节只保留 §42 的比较原则。第 2.3 节从单窗口注意力稀释与静态检索盲区引出问题，按“动机 → 作用 → 术语”展开。正文完成术语定义并引用示意图后再排图。

> 长文档与多个工具返回的材料集中在同一窗口时，模型对关键证据的注意力可能被无关内容稀释。若检索范围在任务开始前就已固定，后续步骤需要的新证据还可能落在检索范围之外。为减少无关材料的干扰，各智能体可以在各自的窗口中按需检索，只向其他节点传递相关证据。这里的**上下文隔离**（Context Isolation，即不同智能体分别维护各自的输入上下文）限制了每个窗口接收的信息范围。图 2.3 展示了各节点如何检索并传递证据。
>
> 图 2.3　多智能体在独立窗口中的检索与跨节点证据传递

**反例（需修）**。第 2.4 节用第 3.2 节才定义的 AgentDropout 与 AgentPrune 的拓扑裁剪对比数据论证单模型能力与协作收益的关系。

**正例**。第 2.4 节改用前文已介绍的同质多轮辩论与角色分化实验，例如“在已比较的同质多轮辩论与角色分化实验中，单模型成功率较高时，协作带来的额外收益有何变化？”随后引用可比结果，证据支持时再归纳饱和趋势。AgentDropout 与 AgentPrune 的对比数据随方法定义留在第 3.2 节（`language.md` §3.4，`structure.md` §4）。
