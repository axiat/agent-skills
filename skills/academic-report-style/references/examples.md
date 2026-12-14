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

> 演示材料中未列出系统延迟。

Rule: name the actual actor or locate the omission in the material (`演示材料中未列出……`, or `论文未报告……` when the source is a paper); a demonstration itself does not author a report.

## 3. Unreported capability is not proven absence

Original:

> 该系统不具备在线适应能力。

Revised when the source simply contains no relevant experiment:

> 论文未报告该系统的在线适应实验。

Rule: absence of evidence and evidence of absence require different wording. A capability-absence claim needs additional primary-source
support.

## 4. Claim must match the compared conditions

Original:

> 同一机器人同时在仿真和硬件上运行且实机成功率显著下降，说明模型与本体耦合。

Revised (when the same robot is evaluated on the same task set under comparable settings across simulation and physical hardware):

> 同一机器人在相同任务集上分别于仿真和实机环境中评测时，其在实机环境中的任务成功率显著低于在仿真环境中的任务成功率，说明模型表现受部署环境差异影响。

Rule: the stated evidence compares deployment environments on the same robot rather than changing robot embodiment. State the controlled task condition explicitly and match the conclusion strictly to the observed difference without broadening it.

## 5. An example cannot support an unrestricted generalization

Original:

> 实验表明，多智能体协作优于单智能体。

Revised pattern (static cross-system comparison; alternatively choose `较[单智能体基线]高出[差值]` / `较[单智能体基线]低[差值]` according to metric polarity, or for a controlled single-variable intervention recorded within the same study use `将[指标]由[基线值]提高至/降低至[结果值]` under `language.md` §2.5):

> 在[任务]与[预算]条件下，[具体协作方法]与[单智能体基线]的[指标]分别为[结果值]和[基线值]。

Rule: retain task, method, baseline, metric, and condition, matching static vs. controlled-intervention phrasing and metric direction (higher-is-better vs. lower-is-better) to the experimental design (`language.md` §2.5). Fill bracketed fields from the source rather than inventing them.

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

> 在所测范围内，通信开销随智能体数量增加而上升。

Rule: replace an empty importance marker with the specific empirical observation supported by the paragraph. Do not extrapolate from rising token overhead alone to net benefit cancellation unless the source also measures marginal benefit and cost in comparable units.

## 10. Split a hidden subject switch

Original:

> 协调器汇总各成员结果并完成投票，从而显著降低了任务成本。

Revised pattern:

> 协调器汇总各智能体结果并执行投票。在[条件]与[对照基线]下，[证据来源]显示该机制显著降低了[成本指标]。

Rule: separate the mechanism from the measured outcome, fill evidence type, conditions, comparator, and supported degree from the source (or flag missing evidence), and avoid personified `成员`.

## 11. Preserve core premises and warranted degree while stripping redundant framing

Original (missing core conditions and empirical degree):

> 该方法适用于硬件开销受限场景。

Original (stacked redundant framing and personified noun):

> 除单纯围绕分布式系统开展评估外，在确需关注硬件开销的设定下，当硬件开销受限、各成员能够访问共享状态存储且不依赖额外硬件加速时，该方法往往适用。

Revised (preserving narrow resource scope, decisive conditions, and empirical degree while stripping redundant framing and personification):

> 在硬件开销受限、各智能体能够访问共享状态存储且不依赖额外硬件加速的条件下，该方法往往适用。

Rule: retain every decisive premise and narrow resource scope (`在硬件开销受限、各智能体能够访问共享状态存储且不依赖额外硬件加速的条件下`) together with warranted empirical uncertainty (`往往`, `language.md` §4.1, §4.3), strip only redundant `确需……` or zero-increment framing in synthesis statements (`language.md` §4.5), and use the standard technical noun (`智能体`, avoiding personified `成员`, `language.md` §3.2a).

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

> [模块/节点]通过消息传递执行[核心交互机制]。在[条件]与[对照基线]下，该方案的[指标]为[结果值]。

Rule: use formal spoken prose about mechanism and evidence. Fill mechanism, conditions, comparator, and figures strictly from the actual slide/source without inventing unstated components.

## 17. 书面报告的章标题与节标题

- **反例（需修）**：`多智能体协作采用消息路由机制来提高协作效率。` → **正例**：`多智能体协作中的消息路由机制`（将效果判断留给正文）。
- **反例（需修）**：`单智能体推理—行动回路及其两类结构性瓶颈` → **正例**：`单智能体执行回路及其固有瓶颈`（去掉一字线连接号与结构计数）。
- **反例（需修）**：`协议职责划分：单智能体外部工具接入与跨智能体互操作` → **正例**：`外部工具接入与跨智能体交互的协议分工`（用名词短语直接说明协议的分工范围）。
- **反例（需修）**：`适用条件分析：何时有必要采用多智能体系统？` → **正例**：`多智能体系统的适用条件分析`（去掉冒号与问句，同步章名与页眉）。
- **反例（需修）**：`多智能体系统四类适用场景与选型决策树` → **正例**：`多智能体系统的典型适用场景与选型决策树`（去掉结构计数，保留适用场景与选型任务）。
- **反例（需修）**：`真实轨迹失效分布：任务核验失效与长程任务偏离机理` → **正例**：`现有多智能体系统的失效分布与成因`（补足多智能体系统这一研究对象，具体失效类型留给正文）。
- **反例（综合对比/评估小节，需修）**：`相同输入下的多轮辩论：信念更新的鞅性质与多数同化效应` → **正例**：`相同输入下的多轮辩论与独立投票对比`（在比较辩论与独立投票的评估节中列出比较双方，定理性质与实证现象留给正文推导和实验）。
- **反例（需修）**：`超长输入与多工具检索：注意力稀释与上下文隔离` → **正例**：`超长输入与多工具检索中的多智能体协作`（界定输入条件与协作问题，机制留给正文定义）。
- **反例（需修）**：`多步执行中的状态一致性保障：外部真值核验与带版本控制的共享黑板` → **正例**：`多步有状态任务中的结果核验与状态同步`（界定核验与同步问题，具体方案组合留给正文比较）。

章名已改为“多智能体系统的适用条件分析”时，若页眉仍为“适用条件分析”，即使两者都没有标点，也判为 `需修`。对应的 LaTeX 正例如下。

```tex
\chapter{多智能体系统的适用条件分析}
\chaptermark{多智能体系统的适用条件分析}
\section{相同输入下的多轮辩论与独立投票对比}
```

逐级、跨章检查全篇标题并核对实际页眉。在同时对比多轮辩论与独立投票实证表现的评估小节中，即使去掉冒号，“多轮辩论中信念更新的鞅性质”仍以局部推论替代了完整比较范围；若该小节本身为专门形式化定义信念更新过程并证明其鞅性质的理论推导节，则“多轮辩论中信念更新的鞅性质”属于合规的数学性质标题（`structure.md` §2.1，`language.md` §7，`review.md` §8.2 第 5、8 项）。

## 18. Do not add detail to sound academic

Original factual statement:

> 该方法使用中心协调器。

Unjustified revision:

> 该方法采用基于分层联邦式拓扑的中心协调器，实现高效鲁棒的协同决策。

Correct action:

> 该方法使用中心协调器。

Rule: additional architecture and evaluation language introduces unsupported claims. Formal style does not license factual expansion.

## 19. Expand AI-coined compressed four-character compounds

Original (where the system specification defines “柔顺调姿” as adjusting pose automatically along the measured force direction, “精密贴合” as seating the specimen base flush against the heat source, and “留档剔除” as archiving raw records while excluding runs whose post-test mounting deviation exceeds tolerance from comparison):

> 大脑负责多外形抓取，小脑通过柔顺调姿实现精密贴合，测试后完成留档剔除。

Revised:

> 大脑负责抓取不同外形的样件，小脑顺着受力方向自动调整姿态，使样件底面贴紧热源。系统保留每次测试的原始记录；如果测试后发现安装偏差超出允许公差，系统将该次测试结果排除在比较之外。

Rule: non-standard four-character coinages and ad-hoc 2–4 character compressions (“多外形抓取”“柔顺调姿”“精密贴合”“留档剔除”“测后”) are severe defects (`需修`), never stylistic preferences. Expand them into natural Chinese clauses strictly according to the source-confirmed physical mechanism, fault mode, and technical object (preserving distinct technical referents such as `翅片几何` → `翅片的几何参数`, and marking unstated mechanisms for author confirmation rather than guessing).

## 20. Do not compress verbs in spoken scripts

Original (spoken script; upstream safety-permit and threshold-loading checks are already owned by the preceding safety chapter):

> 系统依次完成核验许可、加载阈值、跨工位移动、样件抓取与测后归档。

Revised (spoken script):

> 任务启动后，系统先移动到目标工位，随后抓取样件，测试结束后将实验记录归档。

Rule: spoken scripts and speaker notes must pass a read-aloud check with full verbs and natural clauses—do not chain compressed action fragments with `、` or hide compressed verbs behind empty light verbs such as “完成/实现”. (Also omit upstream safety checks owned by another chapter.)

## 21. Fix a dangling opening clause and meta-subject switch

Original:

> 安全模块审核放行实验任务单之后，这一部分主要说明机器人如何在真实实验台上完成安装与测试。

Revised:

> 安全模块审核并放行实验任务单后，机器人系统在真实实验台上完成安装与测试。

Rule: the main clause after a temporal lead-in must continue with the technical actor rather than jumping to a document meta-subject (“这一部分主要说明……” combines a subject-predicate mismatch with self-navigation).

## 22. Match causal connective (`因此`) scope to its premise

Original:

> 单一算法很难同时覆盖跨工位移动、抓取不同外形的样件以及精细安装三类任务，因此系统按能力划分为导航层、大脑层、小脑层以及底层运行时与硬件四个层次。

Revised:

> 单一算法很难同时覆盖跨工位移动、抓取不同外形的样件以及精细安装三类任务。因此，系统在算法侧按能力划分为导航层、大脑层与小脑层。底层运行时与硬件层为各算法模块提供执行与设备支撑。

Rule: in engineering design rationales, “因此” connects a stated constraint to the design division it motivates (`导航层、大脑层与小脑层`). When the architecture also includes an underlying support layer not motivated by that constraint (such as the OS runtime and hardware layer), state that layer in a separate sentence instead of stretching `因此` over it (`language.md` §5.3).

## 23. Lead with core rationale or deliverable instead of peripheral steps or field lists

Original (spoken script for a technical-choice slide whose canvas states `任务调度采用行为树（模块化条件与动作节点），相比线性脚本或有限状态机支持前置检查与异常回退`):

> 首先检查相机视野没有遮挡、确认工位空闲、加载预设安全阈值，再按节点顺序触发移动命令，最后到达工位停车。

Revised (spoken script):

> 任务调度侧采用行为树，把实验流程拆分为模块化的条件节点与动作节点；相比线性脚本或有限状态机，行为树支持模块化配置前置检查与异常回退。

Original (spoken script for a deliverable slide whose canvas states `测试后自动打包标准实验记录（绑定测温曲线、安装凭证、运行参数与异常标记）交付 AI4Science；复核安装偏差超出允许公差时隔离异常记录并重装复测`):

> 记录包包含运行编号 B-01、夹紧图像、位姿字段、六维力曲线、风扇转速回读和环境温度六列；发现 B-01 偏差超限时改用 B-02 重测。

Revised (spoken script):

> 每次测试结束后，系统会自动打包交付一份标准实验记录给 AI4Science，把测温曲线与安装凭证、实际运行参数和异常标记绑定在一起；若事后复核发现安装偏差超出允许公差，系统会隔离异常记录并触发重新安装与复测，减少安装偏差对比较结果的影响。

Rule: lead technical-choice explanations with what it is, why it fits, and its advantage, and lead deliverable explanations with the core engineering problem, architectural idea, and produced artifact grounded in the slide/source rather than reciting peripheral checks, table columns, or sample IDs.

## 24. Align cross-section technical mechanism with equations and calibrate jargon to the audience

Original (Slide A prose for a CS audience, where Slide B's diagram and admittance equation specify computing pose correction $\Delta x$ from wrist 6-axis force feedback and adding $\Delta x$ onto the nominal trajectory during the final few centimeters of pressing):

> 到达预装夹位上方后，VLA 将控制权移交给导纳控制器，由导纳控制器沿名义轨迹下压完成装夹并撤出风道。

Revised:

> 机械臂按 VLA 生成的轨迹到达安装位置上方后，系统切入导纳控制阶段，依据腕部六维力反馈计算位姿修正量并叠加到原定轨迹上，完成最后几厘米的下压；样件固定好后，机械臂从测试风道内撤出。

Rule: ensure stage handoffs match neighboring equations (do not state an exclusive “移交控制权” when the next slide's admittance law adds $\Delta x$ onto the trajectory), and replace unnecessary out-of-domain mechanical jargon (“预装夹位”“名义轨迹”“装夹”) with plain Chinese for a non-mechanical audience while keeping load-bearing technical mechanisms (“VLA”“导纳控制”, `language.md` §3.1b) and exact physical referents (“测试风道”).

## 25. Project/experience spoken script: bridge, lead with the overall objective, expand workflow shorthand, and drop low-level tooling

Original (spoken script; the speaker's role summary records that CI platform refactoring was one part of full-time duties and the organization operated a single CI platform with no separate V1/V2 branches):

> 对照岗位要求，我在全职工作中负责 CI 平台 V2 重构｜先引入 JsonLogic 规则引擎，在 FAT/Mirror 环境下配置审批、构建、回滚与发布四方链路，兼容旧流水线后逐步替换，解决了无权限审计、发布周期长的问题，服务平台组、测试组、运维组、发布组和安全组五个团队。

Revised (spoken script, assuming the preceding slide covered system-development experience):

> 积累了前期系统开发经验后，在全职期间，我工作的一部分是持续集成平台的重构，总体目标是解决旧平台缺少权限审计、发布周期长的问题。具体做法是引入统一的规则引擎，把审批、构建、回滚和发布环节串联起来，补齐了权限审计并缩短了发布周期，服务了平台、测试、运维等多个团队；过程中主要的难点在于需要兼容旧流水线，上线时采取了先兼容、再逐步替换的方式。

Rule: follow the project/experience page skeleton (cross-slide bridge → overall objective → concrete actions and deliverables → genuine difficulty briefly stated), remove exam-answer framing (“对照岗位要求”) and hard-cut `｜`, state actual work share accurately (“我工作的一部分是……” rather than implying the entire full-time job was one project), expand workflow shorthand according to the source referent in speech (`CI` → `持续集成`, adding `平台` when the source confirms a platform; see §28 for retaining foundational CS/systems identifiers), omit uncontextualized version tags (`V2 重构` → `重构`) only when no coexisting versions need disambiguation, replace written contractions (`无`), drop low-level tooling (`JsonLogic`, `FAT/Mirror`) and context-free internal terms (`四方链路`), summarize long team lists instead of reciting five names, and preserve original facts without inventing mechanisms.

## 26. Spoken phrasing: natural chronological flow, objective outcomes, split modifiers, and exact subject-predicate match

Original (spoken script; the speaker's CV records first-author design of the method and publication at IJCAI):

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

Original (rehearsal script packed into one dense paragraph across four slides; the slides already display: Slide A `制造与仓储场景劳动密集型与危险作业机器人替代需求`; Slide B `阶段拆分、统一触发与基于 DAG 的企业发布规范前置单次编排时序校验（仅累计显式等待时间） → 降低配置难度、提升可复用性；核心模块单元测试覆盖率 22%→45%+；支撑 700+ 应用 5000+ 次合规生产发布`; Slide C `借助 Linux ARM 核为新引入的裸机 RISC-V 小核独立构建跨核日志（节省 50% RISC-V 内存占用）与 GDB Stub 适配，完成 ELF 段对齐缺陷临时规避并上报芯片厂商工具链团队`; Slide D `入职后阶梯：端侧部署与整机联调 → 逐步主导复杂场景架构设计`):

> 之所以转向工业机器人，是因为制造和仓储有大量劳动密集与危险作业，需要机器人从实验室演示走向稳定部署。｜在持续集成重构中，我拆分可复用阶段并统一触发规则，降低了配置难度，提升可复用性，核心模块单元测试覆盖率从 22% 升到 45% 以上；同时借助 DAG 数据结构设计算法，针对企业发布规范里发布间隔严格的难点只算明确等待、不计普通任务耗时，把复杂时序校验压缩到一次编排中，截至今年三月支撑七百多个应用五千多次合规生产发布。｜在底层项目中，目标是借助 Linux ARM 核给新引入的裸机 RISC-V 小核独立补齐两套调试工具：一套是跨核日志展示系统，省内存的同时支持 RISC-V 小核经共享内存传消息给 ARM 核输出；一套是 gdb-stub 适配，支持读写内存、寄存器和设置断点。排查数据缺失时，我定位出芯片厂商编译器的段对齐缺陷，做了临时规避并上报工具链团队。｜基于以上研发积累，入职后，我先独立承担端侧部署和整机联调，逐步主导复杂场景架构设计。

Revised (rehearsal `.md` formatted one sentence/beat per line, adding substantive cross-slide transitions, keeping subsidiary metrics and low-level rules on the slides, and preserving the sole quantitative engineering result on the debug slide):

> 当前，制造和仓储等行业存在大量劳动密集型作业和危险作业，部分工序需要由机器人替代人工完成。
>
> 系统迭代离不开工程基础。
>
> 在持续集成流程重构中，总体目标是简化发布流水线的接入配置并保障生产发布合规。
>
> 我拆分可复用阶段并统一触发规则，使用 DAG 数据结构设计算法把企业发布规范中复杂的时序校验压缩到一次编排中，降低了配置难度，提升了可复用性。
>
> 截至今年三月，重构后的流程支撑了**七百多个应用五千多次合规生产发布**。
>
> 除了上层工程流程，机器人还离不开底层调试。
>
> 在底层调试项目中，我借助 Linux ARM 核为新引入的裸机 RISC-V 小核独立补齐了两套调试工具：
>
> 一套是跨核日志展示系统，支持 RISC-V 小核经共享内存传消息给 ARM 核输出，同时节省了 **50% 的 RISC-V 内存占用**；
>
> 一套是 gdb-stub 调试代理，为新核心支持了 gdb 风格的调试能力。
>
> 开发中，我还定位出**芯片厂商编译器的段对齐缺陷**，做了临时规避并上报芯片厂商工具链团队。
>
> 基于以上研发积累，入职后，我计划先独立承担**端侧部署和整机联调**，逐步主导复杂场景架构设计。

Rule: (1) motivate target directions with concrete real-world tasks grounded in the slide rather than “之所以……是因为……走出实验室演示” slogans, and connect consecutive slides with substantive bridges (`系统迭代离不开工程基础`、`除了上层工程流程，机器人还离不开底层调试`); (2) establish each project page's overall objective before listing actions, leave subsidiary sub-metrics (`22% → 45%+`) and low-level rule mechanics on the slide canvas, **group joint technical actions under one explicit subject before stating their shared engineering effect**, **state each module's primary functional mechanism before its resource/quantitative benefit while keeping source-backed sole/primary quantitative results** (`节省了 50% 的 RISC-V 内存占用`, never reducing technical resource effects to casual `省内存`), and name both a concrete tool subject (`gdb-stub 调试代理`) and target beneficiary (`为新核心支持了……`); (3) in spoken engineering descriptions, prefer `使用` on self-implemented data structures/algorithms (`DAG 数据结构`) and `借助` on external entities/companion hardware (`Linux ARM 核`), mark extra deep-dive discoveries with `还`, specify counterpart team ownership (`芯片厂商工具链团队`) when bare “团队” would be ambiguous, and mark future stages with prospective markers (`计划`).

## 29. Substantive cross-slide transitions, role-requirement bridging, no patronizing glosses, shared-head collocations, and research conceptual anchors

Original (embedded PowerPoint speaker notes—pure prose without `｜`/`**`—across cover, role-requirement, competency-match, personal vehicle-integration project-experience, and early-stage research-concept slides; the preceding background slide ends with `现在攻读博士学位，转向具身智能。` before cutting straight to the requirements slide with no transition; the requirements slide lists `制造与物流场景劳动密集型及高危作业需求` and public job postings for `具身智能系统研发工程师`, the competency slide maps four matched engineering/research projects against three gaps, the vehicle-integration experience slide narrates the speaker's engineering mission `负责自动驾驶系统上车联调与场地自主通行验证` alongside `室内后轮架起台架测试 + 场地自动驾驶实车验证；排除网络不通、电池鼓包、刹车油泄漏及充电故障` rather than a system-architecture specification, the early-stage research slide presents only the dual-layer memory concept without preliminary validation results, and a dedicated four-path improvement-plan slide follows later in the deck):

> 各位评委老师好，我是计算机专业的博士研究生，我的意向岗位是具身智能系统研发工程师，包括模型开发和机器人系统集成。
>
> 制造和物流行业有许多劳动密集型工作和危险工作。从科研院所和机器人企业的招聘看，目标岗位的需求覆盖模型研发到现场交付全流程，包括模型训练和评测、让模型本地跑得快的端侧推理优化、整机部署联调和跨团队工程治理。
>
> 从这些需求看，我的四段经历和岗位有一定匹配度，分别对应实车集成、具身记忆研究、平台重构与底层调试；不过我在端侧推理优化、多机分布式训练和评测、复杂场景真机运行这些方面还有一定差距。
>
> 实车项目里，我从室内抬车测试到现场自动驾驶完成了实车验证，整个流程里解决了网络不通、电池鼓包、刹车油和充电故障等各类问题。
>
> 在研的双层记忆构想中，慢层总结通用规律；快层不再重复记，只记单靠共享知识和当前画面推不出的本轮事实，比如被遮挡物体的落点；系统周期性把新经验巩固到模型参数里，完成学习过程。

Revised (embedded PowerPoint speaker notes formatted with clean per-sentence line breaks inside each slide's plain-text notes box; the preceding background slide concurrently closes with `现在攻读博士学位，方向是具身智能。`):

封面页备注：

> 各位评委老师好，我是计算机专业的博士研究生，我的意向岗位是具身智能系统研发工程师，下面汇报我的求职规划。

岗位需求页备注：

> 下面介绍目标职业的核心需求。
>
> 当前，制造和物流等行业有许多劳动密集型工作和较为危险的工作，这些场景对机器人作业提出了需求。
>
> 从科研院所和机器人企业的公开招聘启事来看，具身智能系统研发工程师的工作内容一般覆盖从模型研发到现场交付的全流程，包括模型训练和评测、端侧推理优化、整机部署联调等。

能力匹配页备注：

> 从这些需求看，我的四段经历分别对应实车集成、具身记忆研究、平台重构与底层调试这几个方向。
>
> 不过我在端侧推理优化、多机分布式训练等方面经验不足，后续会针对这些方面进一步加强实践储备。

系统集成项目经历页备注：

> 围绕上述能力方向，在实车集成项目中，我承担了自动驾驶系统上车联调与场地自主通行验证任务。
>
> 我先在室内架起后轮完成了台架测试，随后在测试场地完成了自动驾驶实车验证。
>
> 整个流程里解决了网络不通、电池鼓包、刹车油泄漏和充电故障等各类问题。

在研方向页备注：

> 除了机器人系统集成，我还在研究机器人的记忆系统，关注机器人如何保留任务经验。
>
> 当前在研的双层记忆构想中，慢层总结通用规律。
>
> 快层不再重复记，只记单靠共享知识和当前画面推不出的本轮事实，比如被遮挡物体的落点，完成“记忆”。
>
> 系统周期性把新经验巩固到模型参数里，完成“学习”。

Rule: (1) keep cover self-introductions compact when a dedicated requirements slide unpacks role scope later, allow concise spoken section signposts (`下面汇报……`、`下面介绍……`) in speaker notes while stating current doctoral focus neutrally (`方向是……`); (2) avoid cold cuts across macro-sections and adjacent slides (bridging from vehicle integration into robot memory research and opening the research slide with a plain umbrella concept `机器人的记忆系统` before specialized layer names), connect industry tasks to the named role in job postings (`公开招聘启事`) and its typical scope (`一般覆盖……`), sample multi-card lists with `等` instead of reciting every card or abstract bucket (`跨团队工程治理`), and avoid redundant colloquial glosses (`让模型本地跑得快的`) on transparent technical terms (`端侧推理优化`); (3) on competency-match slides when the improvement-plan slide comes later, state the concrete correspondence directly without inflating supported fit or repeating `有一定……还有一定……`, and close sampled capability gaps (`经验不足`) with a prospective forward commitment (`后续会……进一步加强储备`); (4) separate distinct test stages into clauses with valid human/system subjects (`先在室内架起后轮完成了台架测试` vs. `随后在测试场地完成了自动驾驶实车验证`, not `*现场自动驾驶完成了实车验证`) and ensure every coordinated item collocates with a shared head noun (`刹车油泄漏和充电故障`, not `*刹车油和充电故障`); (5) optionally close complementary research mechanisms with brief conceptual anchors (`完成“记忆”` / `完成“学习”`).

## 30. Single-sentence information load and clean splitting without compression

Original:

> 当各智能体使用相同的短文本输入且缺少外部验证器时，理论分析表明多轮辩论不会提高期望正确率，在多项推理与问答基准上，直接对多次独立采样进行多数投票即可达到准确率峰值，继续增加辩论轮次不再提升准确率。

Revised (assuming the symmetric debate model has already been formally defined in the body):

> 在输入相同且缺少外部验证器的对称多轮辩论模型中，单个智能体对正确答案的期望信念不随讨论轮次变化。相关实验表明，在所评测的共享短文本输入推理与问答任务中，多轮辩论相较于独立采样投票未能稳定提高准确率。

Rejected shortening (compression):

> 同质短输入、无验证器时辩论不增益；多基准投票即达峰值。

Rule: keep each sentence focused on one primary proposition (`language.md` §2.7) and separate theoretical single-agent belief properties from empirical collective-voting results (`language.md` §4.1). Shorten by splitting at a clear logical joint and dropping redundant/unattributed lead-ins (`理论分析表明`, `language.md` §4.3, §4.5), never by coining compressed labels (`同质短输入`、`不增益`).

## 31. English concepts: standard term, single-explanation first use, self-explanatory captions

Original:

> 摘要：实验表明，同质成员之间的多轮辩论容易出现少数派被多数派同化的现象。
>
> 正文：实验记录显示，少数智能体起初回答正确，但在后续讨论中容易改为接受多数智能体的错误答案。这种现象称为**多数同化效应**（Majority Conformity，即少数智能体生成的正确答案在多轮交互中被占多数的错误结论覆盖的现象）。
>
> 图 2.1 图题：同质成员辩论示意图

Revised (where the source model and Figure 2.1 specify five agents sharing the same base model, prompt, and decoding configuration so that all nodes follow a common policy $\pi_0$):

> 摘要：实验表明，当各智能体采用相同的基础模型、提示词与解码配置时，少数智能体生成的正确答案在多轮辩论中容易被占多数的错误结论覆盖。
>
> 正文（首次定义处）　模型、提示词和解码配置的差异可能影响各节点的回答。为控制这些因素，实验让五个节点使用相同的基础模型、提示词与解码配置，对应共同生成策略 $\pi_0$；本文将采用相同生成策略的节点称为同质智能体（Homogeneous Agents）。若以 $\pi_i$ 表示节点 $i$ 的生成策略，则各节点满足 $\pi_i=\pi_0$。图 2.1 展示了五个同质智能体的多轮辩论过程。
>
> 图 2.1 图题：五个采用相同生成策略的同质智能体的多轮辩论过程
>
> 正文（结合实验记录分析）　为判断讨论能否保留正确答案，研究者逐轮比较了各智能体的回答。实验记录显示，少数智能体起初回答正确，但在后续讨论中容易改为接受多数智能体的错误答案，这种现象称为多数同化效应（Majority Conformity）。

Rule: follow the three tiers and single-explanation rule in `language.md` §3.2a, aligned with GB/T 7713.2—2022. Ordinary objects use the field's standard word without personification (`智能体`, not `成员`/`少数派`). When the surrounding prose or equation already defines a concept, retain its foreign original, acronym, paper-internal code, or concise symbol mapping as applicable under `language.md` §3.2a—without mandatory boldface and **never** appending a duplicate `，即……` explanatory gloss (`需修`). The abstract and captions state the meaning directly so they stay self-explanatory.

## 32. Short-talk slides from one's own report: scope titles, questions without answers, expanded draft labels, static comparison

Original (agent drafts of a five-page group-talk section condensed from the presenter's own 40-page report, which was still being revised; the P3 bullet and the figure labels come from an intermediate revision, the rest from the first draft):

> - P3 主标题：研究问题一：适用条件与负收益判据
> - P3 副标题：上下文污染隔离、跨主体隐私隔离与两项负收益条件
> - P4 主标题：研究问题二：异源分片控噪与拓扑裁剪节流
> - P1 研究问题二：确需协作时，如何控噪、裁剪拓扑并阻断长程偏离？
> - P4 要点一：分片交互控噪准则：采用按序发言（One-by-One）配合中心摘要策展
> - P4 要点二：拓扑裁剪节流：虽可裁边省词元，但每数据集抽取 40 题调图
> - P3 要点：在 NarrativeQA 未截断子集上，Claude 3 Opus 采用 8k 短窗口 CoA 仍显著优于 200k 全文单智能体，F1 由 7.23 升至 24.38。
> - P4 图内标签：版本化共享黑板；单调版本守卫

Revised (adapted slide example, governed by the slide hierarchy in `language.md` §7):

> - P3 主标题：研究问题一：多智能体的适用条件
> - P3 副标题：两类适用条件与两类不适用情况
> - P4 主标题：研究问题二：多智能体通信方式设计
> - P4 副标题：关于按序发言、中心摘要提炼、交流拓扑成本核算、外部工具核验的讨论
> - P1 问题二：多智能体应如何通信以提高准确率并控制通信开销？
> - P4 要点一（分布式输入通信协议，Beyond Frameworks）：在五段病历预测任务中，令各节点按序发言并由中心节点统一提炼摘要，准确率高于同框架同时发言
> - P4 要点二（共享输入通信图裁剪，AgentDropout）：通过分阶段裁剪节点与有向边减少多轮通信开销；原研究在每个目标数据集上抽取 40 个标注样本离线训练拓扑参数
> - P3 要点：在 NarrativeQA 未截断子集上，采用 Claude 3 Opus 的 8k 短窗口链式多智能体（Chain of Agents，CoA）与 200k 全文输入的单智能体基线的 F1 得分分别为 24.38 和 7.23。
> - P4 图内标签（改 .tex 后重新截图）：带版本控制的共享黑板；校验版本不回退

Rule: (1) the main title (H1) names the scope the page focuses on without stringing together representative mechanism words or joining the page's panels, whereas the subtitle bar (H2) condenses the page's content or unfolds its parts in reading order using plain words free of coined labels (`language.md` §7); (2) the opening question states the problem without prescribing the dimensions of the answer, while “控噪”“裁剪拓扑” are answers presented on later pages (`language.md` §3.4); (3) labels from the presenter's own draft and from inside its figures are expanded like any other coinage (`language.md` §3.1); (4) scores of two different systems are compared statically (`language.md` §2.5). The full deck pair is in `~/ppt-templates/references/report_to_short_talk/对照示例/`.

## 33. Honest methodological positioning and macro-level abstract framing

Original (abstract opening method statement and closing conclusion):

> 围绕“何种条件下确有必要采用多智能体系统”与“确需采用时如何组织低噪声通信与外部真值核验”两项核心问题，本文结合大规模真实执行轨迹的失效分布，在对齐采样预算与工具权限的单智能体基线下开展定量复算与机制分析。
>
> ……
>
> 本文进一步通过多约束协议对照实验验证了保留目标实体标识、保持关键约束路径连通与按版本号拦截过期写入三项协议要求，并结合云端部署案例归纳出多智能体系统选型决策树。

Revised:

> 围绕“何种条件下确有必要采用多智能体系统”与“确需采用时如何设计通信方式”两项核心问题，本文梳理并对比代表性理论与实证研究，系统分析不同任务场景下的多智能体协作收益与通信机制。
>
> ……
>
> 综合上述分析，本文最后梳理了多智能体系统的典型适用场景，并归纳出面向实际任务的架构选型决策树。

Rule: when literature synthesis and comparative mechanism analysis are the report's primary methods, state that methodology directly as synthesizing and comparing representative theoretical and empirical studies (`structure.md` §1.1, §2.2), avoiding phrasing that disguises secondary recomputation or literature synthesis as primary large-scale trajectory collection (reports whose primary method is meta-analysis, secondary recomputation, or threshold estimation on published data state that analytical method, its data sources, and its assumptions explicitly). Keep abstract opening questions free of later solution terms (`language.md` §3.4), and keep abstract framing and closing sentences at the macro contribution level rather than elevating local baseline-control details or minor appendix verification experiments to headline methods or primary conclusions (`structure.md` §2.2; `language.md` §5.4).

## 34. Retain decisive premises while stripping entailed or non-decisive framing

Original (after the body has already defined symmetric multi-agent debate as homogeneous policies sharing identical initial priors on an all-to-all graph):

> 针对适用条件问题，理论推导与实验复算表明，在各智能体接收相同输入、缺少外部验证器且共享同一初始先验与全连接通信图的对称多轮辩论模型中，单个智能体对正确答案的后验信念概率满足鞅性质，期望正确率不随讨论轮次递增。该设定下，在多项推理与问答基准上直接对多次独立采样进行多数投票即达准确率峰值，继续多轮讨论反而易使少数智能体得出的正确答案被占多数的错误结论同化。
>
> ……
>
> 针对通信拓扑裁剪，在确需运行多轮通信图的场景中，分阶段裁剪冗余节点与有向边虽可削减多轮交互词元消耗，但因仍需额外标注样本训练拓扑参数且主配置在线推理成本仍高于单智能体多次独立采样投票，该方法仅适用于确需运行多轮通信图时的开销控制。

Revised (synthesis after the body has defined the model, benchmark scope, and 4∶1 pricing recomputation):

> 在输入相同且缺少外部验证器的对称多轮辩论模型中，单个智能体对正确答案的后验信念满足鞅（Martingale）性质，其期望不随讨论轮次变化。相关实验表明，多轮辩论相较于独立采样投票未能稳定提高准确率。
>
> 相较于完整通信图，AgentDropout 通过分阶段裁剪节点与有向边减少多轮通信开销。原研究在每个目标数据集上抽取 40 个标注样本离线训练拓扑参数。在各节点共享短文本输入的六项评测基准上，其 8B 主配置平均得分较五次独立采样投票高 1.35 分；按输出词元单价为输入单价的四倍复算，其在线推理费用仍为该投票基线的 2.65 倍。

Rule: in abstracts and high-level mechanism syntheses, retain every decisive premise, task/configuration scope, and strong-baseline cost-benefit comparison not logically entailed by the defined term (`在输入相同且缺少外部验证器的对称多轮辩论模型中`, `AgentDropout 的 8B 主配置……较五次独立采样投票……`, `language.md` §2.5, §4.3, §4.4), omit only conditions already entailed by the preceding definition (`共享同一初始先验与全连接通信图`) together with non-decisive framing (`该设定下，在多项推理与问答基准上`)、unattributed throat-clearing (`理论推导与实验复算表明`)、and paragraph-redundant `确需……` reminders (`language.md` §4.5), and keep theoretical single-agent expectations distinct from empirical collective-voting observations (`language.md` §4.1).

## 35. Unpack relational translationese, align comparative collocations, and tighten comparative objects

Original:

> 在部分数学推理任务中，即便引入多智能体强化学习训练差异化角色，在共享同一输入时，系统面对较强底座模型或更多讨论轮次仍会出现准确率回落，表现甚至低于未经额外训练的单智能体。
>
> ……
>
> 一是长文档研读或多工具检索超出单窗口有效注意力容量，需由子智能体在独立短窗口内分段提炼证据以实现上下文隔离，其表现显著优于直接读入完整长文本的单智能体与静态检索增强生成；……在后序动作严格依赖前序精确状态的串行任务中……

Revised (where the body's evidence tables establish that on the non-truncated `<200k` subset of the NarrativeQA long-document QA benchmark—where the 200k single-agent baseline reads the full un-truncated text—Claude 3 Opus with multi-agent 8k short-window extraction achieves substantially higher F1 than 200k full-context single-agent and 8k static RAG baselines [24.38 vs. 7.23 and 6.13 in source Table 5; 23.96 vs. 6.56, with `>200k` samples truncated, and 5.86 on the full set], and on the multi-tool financial-report retrieval benchmark, where task success rate is defined as financial-metric verification accuracy, centralized coordination under a matched inference-token cap and tool-permission set raises the nine-model average success rate from 34.9% to 63.1% over the single-agent baseline):

> 在部分数学推理任务中，即便采用多智能体强化学习训练差异化角色，各节点接收相同输入时，增加讨论轮次仍会导致系统准确率下降。换用较强底座模型后，该系统在部分任务上的准确率甚至低于未经额外训练的单智能体基线。
>
> ……
>
> 在长文档问答中，当单窗口内的大量无关材料干扰关键证据提取时，可由多个智能体在独立短窗口中分段提炼证据以实现上下文隔离。在 NarrativeQA 未截断子集上，采用 Claude 3 Opus 的短窗口协作方案的 F1 得分显著高于长窗口全文输入的单智能体基线与静态检索增强生成基线。在多工具财报检索任务中，控制系统推理词元预算上限与工具调用权限后，中心协调架构在九款模型上的平均成功率亦显著高于单智能体基线。……在后续动作必须依据前一步准确状态执行的串行任务中……

Rule: unpack English-calqued `系统面对 + 内部组件/参数` structures into natural Chinese verb-object clauses and split distinct experimental judgments or separate benchmark comparisons into independent sentences while preserving task/model/metric specificity (`NarrativeQA`, `Claude 3 Opus`, `F1 得分`, `九款模型上的平均成功率`), training-regime specificity (`多智能体强化学习训练差异化角色`), parallel grammatical subjects (`该系统在部分任务上的准确率……低于……单智能体基线`), and state-fidelity premises (`必须依据前一步准确状态执行`, `language.md` §2.1, §2.5, §2.7, §4.3); reserve `低于`/`高于` for scalar metrics (`准确率`, `F1 得分`, `成功率`) while pairing qualitative nouns (`表现`) with evaluative comparatives (`弱于`/`优于`), and omit only non-restrictive filler adverbs (`单纯`) when the preceding definition logically entails the scope (`language.md` §2.1, §4.3). Replace sprawling (> ~15-character) redundant modifier descriptions of standard baselines after comparatives with established concise names while retaining scope-defining baseline qualifiers such as `静态` (`language.md` §2.5).

## 36. Expand orthogonal applicability factors in parallel without false `相反` pivots

Original:

> 除单纯利用并发调用缩短响应时间外，采用多智能体系统的必要性主要体现在两类场景：一是长文档研读或多工具检索超出单窗口有效注意力容量……；二是多源敏感数据受访问权限限制无法汇入同一窗口……。相反，在后序动作严格依赖前序精确状态的串行任务中，或当单智能体自身成功率已趋于饱和时，引入多智能体协调往往无法带来净收益甚至导致性能下降。

Revised (where the body's controlled cross-model comparison across tasks shows that as a single agent's baseline task success rate rises, the additional success-rate gain from multi-agent coordination diminishes and saturates, while the source study's ~45% empirical screening threshold has unverified cross-domain transferability and belongs in body analysis or limitations under `structure.md` §2.9):

> 多智能体系统的适用性主要取决于上下文规模、数据访问权限、独立子任务推理时延、步骤间状态依赖及单模型能力。对于长文档分析与多工具检索任务，子智能体可在独立短窗口内分别提炼证据，缓解长上下文中的注意力分散。对于多源敏感数据处理任务，按访问权限划分智能体可实现跨域数据隔离。对于推理耗时较长的独立子任务，相较于支持异步并发查询的单智能体，多智能体并行执行在关键路径上节省的推理与汇总时间需超过新增协调耗时，才能缩短响应时间。在后续动作必须依据前一步准确状态执行的串行任务中，跨节点传递中间状态容易造成信息损失。此外，随着单智能体自身成功率提高，多智能体协作带来的成功率增益逐渐减小并趋于稳定。

Rule: reserve `相反` / `反之` for opposite poles along the same evaluation axis (`language.md` §5.3). When positive applicability cases (context scale, data permissions) and constrained cases (inter-step state dependency, single-model capability) belong to orthogonal dimensions, open with an umbrella sentence naming the governing factors and state each dimension's evidence-matched mechanism or bounded empirical trend in parallel standalone sentences (`structure.md` §3.3; `language.md` §2.7), replacing vague double-retreat clichés (`往往无法带来净收益甚至导致性能下降`) without upgrading empirical uncertainty into deterministic universal degradation (`language.md` §4.5).

## 37. Explain architectural designs through failure pathology, mechanism, and causal resolution

Original:

> 面向多步有状态任务，系统须结合外部真值核验与读写隔离、带版本控制的共享黑板，按数据源版本号拦截延迟到达的过期观测，防止未经检验的中间结果引发长程任务偏离。

Revised (after the three mechanisms have been introduced under `language.md` §3.4):

> 在多步有状态任务中，未经检验的中间结果沿调用链传递易使局部偏差逐级放大，异步交互下滞后到达的旧消息还可能覆盖最新状态。对此，外部验证器可先拦截违反已覆盖约束的候选结果。共享黑板将候选写入区与受保护状态库读写隔离，并依据数据源版本号拒收过期写入，仅允许通过外部核验且版本号不回退的记录更新受保护状态。

Rule: replace unmotivated prescriptive mandates (`面向……任务，系统须结合 A 与 B`) with causal reasoning: first state why failure occurs in the task scenario (intermediate bias compounding along the call chain; delayed asynchronous messages overwriting newer state), then pair every introduced mechanism (external verification, read-write isolation between candidate staging and the protected state store, and non-regressing version checks) with the exact failure mode it blocks without dropping independent safeguards or overstating verifier coverage (`structure.md` §3.2; `language.md` §4.3, §5.4).

## 38. Align coordinated conceptual layers, replace bureaucratic legalese, and add clarifying English anchors

Original:

> 多智能体系统在此基础上扩展出多个并发或接力的决策单元……未能剥离多次独立采样投票本身的集成收益。
>
> ……
>
> 二是跨安全域敏感数据受权限约束禁止拼入同一窗口，须分置决策主体以实现跨主体数据隔离。

Revised:

> 多智能体系统在此基础上扩展出多个可并发执行或依次接收上游结果继续处理的决策单元……未能剥离多次独立采样投票（Ensembling）本身的集成收益。
>
> ……
>
> 当访问权限限制多源敏感数据汇入同一窗口时，可按授权范围划分智能体并分别处理本域数据，以实现跨域数据隔离。

Rule: keep coordinated technical expressions at the same register without distorting execution semantics (`可并发执行或依次接收上游结果继续处理的决策单元` rather than mixing formal `并发` with colloquial `接力` or falsely substituting `并行或串行` when asynchronous concurrency and sequential data handoff are meant, `language.md` §2.6). Replace stiff bureaucratic legalese (`分置决策主体`、`跨主体数据隔离`、`受权限约束禁止拼入`) with natural computer-science terminology (`按授权范围划分智能体并分别处理本域数据`、`跨域数据隔离`, `language.md` §3.2a tier 1) while matching modality to what the permission constraint actually supports (`可……` rather than upgrading data isolation into an unconditional necessity `需由不同智能体……` when deterministic local aggregation is not ruled out, `language.md` §4.1), and append a concise parenthetical standard English term (`（Ensembling）`) at first abstract mention when plain Chinese alone risks obscuring a formal statistical or algorithmic mechanism (`language.md` §3.2a tier 3).

## 39. Focus keywords on the top-level domain and core mechanisms

Original (keywords):

> 多智能体协作；适用条件；上下文隔离；通信机制；外部真值核验

Revised:

> 大语言模型；多智能体协作；上下文隔离；通信机制

Rule: choose keywords with literature-retrieval selectivity across the overarching foundation paradigm (`大语言模型`) and the report's core research object and primary mechanisms (`多智能体协作`、`上下文隔离`、`通信机制`), excluding non-selective generic question-dimension labels (`适用条件`、`选型建议`) and narrow local sub-techniques (`外部真值核验`) already covered by a primary mechanism (`structure.md` §2.3).

## 40. 研究问题与摘要

- **反例（需修）**：`围绕两项递进的核心研究问题展开分析` → **正例**：`围绕两项核心研究问题展开分析`。
- **反例（需修）**：`在何种任务特征与单模型能力水平下，引入多智能体系统反而会导致算力冗余或性能下降？` → **正例**：`何种情况下引入多智能体系统反而会导致算力冗余或性能下降？`

“两项”说明实际问题数量。“递进的”重复了问题之间已经可见的关系。任务特征与单模型能力水平是后文归纳的解释维度，问句只需指出待解释的现象。

摘要可独立概述有证据支持的结论，如“单智能体成功率较高时，多智能体协作收益趋于饱和”。将同一判断移到第 1 章开头作为提问前提，或直接当作第 2 章导言，均为 `需修`。正文在分析相应证据后再作归纳（`language.md` §3.4）。

## 41. 绪论文献总览表

本例中，文献总览表的分析角度列由“核心机制与本文对比重点”改为“研究切入点与本文分析维度”（亦可采用“比较条件与待检验问题”等符合功能的列名），逐行将结论移至相应分析章节。以下各条示范如何从文献设置引出问题，实际设置以原文为准：

- **反例（需修）**：`后验信念概率序列构成鞅` → **分析问题列正例**：`各智能体接收相同输入时，它们对正确答案的判断如何随讨论轮次变化？`
- **反例（需修）**：`MAD-oracle 仅代表理论上限 0.8259` → **分析问题列正例**：`给定同一组候选答案，不同选择规则如何影响准确率？`
- **反例（需修）**：`约 45% 的协作收益饱和经验阈值` → **分析问题列正例**：`在单模型成功率不同的任务上，引入协作后成功率如何变化？`
- **反例（需修）**：`在线推理费用仍达 1.58–8.68 倍` → **分析问题列正例**：`在同一任务上，不同通信方式的在线推理费用有何差异？`

审查按该列的功能与单元格内容判定，不硬绑单一固定列名；仅换列名而保留胜负判断或用未介绍的方法名替代实验设置，仍属 `需修`。原始数值及其比较条件和出处随分析保留（`structure.md` §2.4）。

## 42. 基线对比原则与各章导言

- **绪论基线对比原则（长输入任务）**
  - **反例（需修）**：`为比较长输入任务下的协作收益，先定义上下文隔离。`（或提前宣布短窗口分段协作优于长窗口单智能体）
  - **正例**：`分段阅读和并行检索应分别与具备相应能力的单智能体比较。对于长文档任务，短窗口分段协作应同时与单智能体长窗口全文输入和静态检索增强生成（Retrieval-Augmented Generation，RAG）方案比较。对于多工具检索任务，应允许单智能体并发发起独立查询，以区分工具并发与多节点并行推理各自带来的时延收益。`
- **绪论基线对比原则（同质多轮辩论）**
  - **反例（需修）**：`同质多轮辩论在缺少外部验证器时无法超越独立投票，故应以独立采样投票作为性能上界。`
  - **正例**：`同质智能体的多轮辩论应与独立采样投票比较。在输入相同的条件下，保持初始采样次数与投票规则一致，比较交互前后的准确率，即可评估后续讨论带来的增益。`
- **适用条件章导言（禁超前宣判与禁目录预告）**
  - **反例（需修）**：`缺少外部验证器的多轮自然语言互评与角色分化难以带来稳定的准确率提升。`（或用 400 字写“首先，针对……本章依次考察……其次……最后……”）
  - **正例**：`在相同的系统推理词元预算上限与工具调用权限下，多智能体协作对不同任务的影响可能截然不同。Kim 等 [16] 发现，将单智能体改为由中心节点协调的多智能体系统后，九款模型在财报检索任务上的平均成功率由 34.9% 提高至 63.1%，在物品合成规划任务上则由 56.8% 降至 28.2%。两项任务对信息交接的要求不同……判断协作能否带来额外收益，需要结合任务的可拆分程度、节点间的信息依赖和单智能体自身的能力。`
- **通信机制章导言**
  - **反例（需修）**：`按序发言配合中心节点统一提炼摘要可先行传递关键证据并过滤局部干扰。`（或逐条复述各小节标题）
  - **正例**：`多个智能体分头核查财务指标时，汇总节点需要获得指标数值及其对应的企业、报告期和数据出处。仅传递数值可能导致汇总节点误将不同报告期的数据相加，转发整份报表又会使其重复处理大量无关材料。通信机制需要根据下游任务确定消息内容、传递顺序和接收节点……`

导言保持紧凑（1–2 短段），用具体任务矛盾或前文/绪论总览表已引述的受控实证反差引出本章待解决的问题与判断依据（Kim 等 [16] 在同一实验设置与预算上限下对比架构干预，故可使用变化动词，`language.md` §2.5），既不提前宣告本章尚未论证的跨节综合结论，也不作目录式小节预告（`structure.md` §2.4）。

## 43. 术语首现与跨节举证

**反例（需修）**。绪论在基线原则中提前引入“上下文隔离”，长输入协作分析节先放示意图，再解释为什么需要分开处理输入。即使摘要已解释该词，正文仍缺少引入过程。

**正例**。绪论基线原则只保留 §42 长输入任务的比较条件，不在绪论提前定义“上下文隔离”。长输入协作分析节从单窗口注意力稀释与静态检索盲区引出问题，单次完成概念界定并引述示意图后再排图（括号内仅放英文原名，不重复“，即……”）。

> 长文档与多个工具返回的材料集中在同一窗口时，模型对关键证据的注意力可能被无关内容稀释。若检索范围在任务开始前就已固定，后续步骤需要的新证据还可能落在检索范围之外。在多智能体系统中，各节点可以在独立的短窗口内处理各自分得的材料，仅向后续节点传递与任务相关的证据。这种做法称为上下文隔离（Context Isolation）。图 2.2 展示了各节点如何检索并传递证据。
>
> 图 2.2　多智能体在独立窗口中的检索与跨节点证据传递

**反例（需修）**。协作收益受限分析节提前借用后章“通信拓扑裁剪与成本核算”小节才定义的 AgentDropout 与 AgentPrune 拓扑裁剪数据，论证单模型能力与协作收益的关系。

**正例**。协作收益受限分析节改用前文已介绍的同质多轮辩论、角色分化与受控跨模型对比实验，在分析可比结果后再归纳饱和趋势；AgentDropout 与 AgentPrune 的对比数据随方法定义留在后章拓扑裁剪小节（`language.md` §3.4，`structure.md` §4）。

## 44. 控制单句信息负荷、保留决定性对照对象并拆解句中长括注

Original (single abstract sentence packing condition + mechanism + intermediate rationale + comparator + dual outcomes, plus body sentence stuffing multi-clause calibration steps and double glosses into parentheses):

> 摘要：针对通信机制设计，当分散于各节点的局部材料信噪比差异显著且需围绕主干信息补充线索时，按序发言配合中心节点统一提炼摘要可抑制局部信息缺失引发的片面推测，较同框架下各节点同时发言显著提高准确率并大幅减少词元消耗。
>
> 正文：在此基础上，为按统一标准归类复杂交互中的错误成因，该研究先由人类专家对其中 150 余条轨迹（单轨迹平均逾 1.5 万行）开展定性标注（在三人独立盲标的 15 条校准子集上标注一致性达 $\kappa=0.88$），将观测到的失效归纳为三大类 14 种模式并构建**多智能体失效分类体系**（Multi-Agent System Failure Taxonomy，MAST，即涵盖系统设计缺陷、跨节点协调失配与任务核验失效的实证分类框架），再利用经人工样本校准的大模型自动评估器完成全部 1 642 条轨迹的失效分布统计 [12]。

Revised (where the primary source for the abstract comparison evaluates five-segment medical-record prediction and measures input-token consumption, and Cemri et al. [12] construct the initial taxonomy via qualitative analysis of 150 traces across five frameworks by six expert annotators [§3.1], reference those 150+ initial traces while calibrating inter-annotator agreement among three experts across three independent 5-trace rounds—refining the taxonomy after inter-round discussions and reporting a later-round mean Cohen's $\kappa=0.88$, which the draft parenthetical inaccurately collapsed into a pooled 15-item blind-annotated subset [§3.2], curate the full 1,642 execution traces across seven multi-agent frameworks in MAST-Data [§3.4], and plot benchmark-specific task failure rates of 41% to 86.7% across the six frameworks shown in Appendix B Figure 5 [`structure.md` §4]):

> 摘要：通信机制的设计应充分考虑信息分布与任务状态依赖。当局部材料质量差异较大且次要材料需要结合核心证据解读时，可由中心节点统一提炼摘要。原研究在五段病历预测任务中发现，在同一中心协调框架下，按序发言比同时发言的准确率更高，输入词元消耗更少。
>
> 正文：Cemri 等 [12] 构建的数据集收录了七款多智能体框架的 1 642 条执行轨迹；原论文附录图 5 列出的六款框架在各自评测基准上的任务失败率介于 41% 与 86.7% 之间。由于评测任务不同，这些失败率不宜用于跨框架排名。研究者通过人工标注归纳出三大类共 14 种失效模式，构建了多智能体失效分类体系（Multi-Agent System Failure Taxonomy，MAST）。
>
> 表注补充：分类框架由六名标注者对 150 条轨迹（单轨迹平均逾 1.5 万行）开展人工定性分析归纳得出。随后，三名专家开展了三轮一致性检验。每轮随机抽取 5 条轨迹，由三人分别独立标注。专家在每轮讨论后修订分类体系。后几轮的平均标注一致性系数为 $\text{Cohen's }\kappa=0.88$。全量 1 642 条轨迹的失效分布由校准后的大模型评估器统计。

Rule: one declarative sentence carries one primary proposition (`language.md` §2.7). Split unnumbered sentences that chain multiple independent judgments or nested causal/methodological steps forcing backtracking, and move narrative caveats or multi-step calibration procedures out of mid-sentence parentheses into standalone sentences or table notes without dropping verified measurement details (`需修`). **When shortening or splitting a comparison sentence, retain the governing task condition and baseline comparator (`原研究在五段病历预测任务中发现，在同一中心协调框架下，按序发言比同时发言……`)—and keep source provenance explicit whenever an abstract mixes primary/source empirical observations with secondary numerical recomputations—whenever removing them would blur provenance or flip the comparison direction across tasks or baselines (`language.md` §2.7, §§4.3–4.4).** In abstracts and conclusions, consolidate parallel sub-mechanisms by information increment (`language.md` §6.1).

## 45. 术语单次解释原则：删除与正文重复的括注“即……”及同句多重描述

Original (double/triple explanation across adjacent prose and parentheses — `需修`):

> 当同质智能体的初始先验相同，且通信拓扑为包含自身的全连接图（或由互不连通的同质全连接子组构成）时，该交互过程称为**对称多轮辩论**（Symmetric Multi-Agent Debate，即同质智能体在对等连通邻域内开展的多轮辩论）。
>
> 相邻节点间仅传递经逐段提炼更新的精简证据摘要，称为**通信单元**（Communication Unit，CU，即工作节点间按序交接的紧凑中间证据载体）。
>
> 该研究以任务准确率与加权词元消耗之比刻画单位成本收益，定义了**词元—准确率比**（Token-Accuracy Ratio，TAR，即衡量单位加权词元消耗所获任务准确率的效率指标）：[式 3.1]
>
> ……以及由中心节点统一筛选历史记录的**中心节点统一提炼摘要**（Instructor-Curated Summary，记为 C3，即由中心协调节点按步或按轮筛选整理全局相关摘要供后续节点读取的管理方式）。

Revised (retaining paper-internal option code `C3` without the draft's unverified English paraphrase; when quoting Wang et al. [ACL 2025, Fig. 2]'s formal English label, use `Summary by the Instructor`):

> 当同质智能体的初始先验相同，且通信拓扑为包含自身的全连接图（或由互不连通的同质全连接子组构成）时，该交互过程称为对称多轮辩论（Symmetric Multi-Agent Debate）。
>
> 相邻节点间仅传递经逐段提炼更新的精简证据摘要，该摘要称为通信单元（Communication Unit，CU）。
>
> 该研究以任务准确率与加权词元消耗之比刻画单位成本收益，定义了词元—准确率比（Token-Accuracy Ratio，TAR）：[式 3.1]
>
> 采用中心节点统一提炼摘要（C3）时，中心节点按步或按轮筛选相关记录，整理成摘要供后续节点读取。

Rule: every technical concept is explained **once** (`language.md` §3.2a, §3.4). When the preceding clause, main predicate, or adjacent equation already states the condition or definition, delete `，即……` inside parentheses (`需修`) and merge repetitive pre-/post-modifiers so the mechanism is described once in clean prose.

## 46. 章首禁作目录预告、节首首句直答节题与摘要主判据前置

Original (burying the abstract's applicability thesis behind half a paragraph of debate sub-effects, and chronological throat-clearing in §1.3 delaying failure analysis to paragraph end — `需修`):

> 摘要第二段：针对适用条件问题，当各智能体接收相同输入且缺少外部验证器时，对称多轮辩论中单个智能体的后验信念满足鞅性质，继续讨论易使少数正确答案被错误多数同化，引入角色分化后增加轮次仍会出现准确率回落；此外，采用多智能体系统的必要性主要体现在长文档上下文隔离与跨域数据隔离两类场景……
>
> 1.3　现有多智能体系统的失效分布与成因
>
> 早期大语言模型多智能体研究多在短文本算术或常识问答任务上考察多节点交互：Du 等……提出了多智能体辩论 [8]；Liang 等设计了由正反方辩论节点与评判节点组成的多智能体架构 [9]。同期学界还将多角色对话编排推广至软件开发与通用交互场景，提出了 MetaGPT [10] 与 AutoGen [11]。然而，当评测任务由封闭式短文本问答转向多文件代码开发与多步有状态工具调用时，单纯增加角色数量与对话轮次的局限性随之显现。

Revised:

> 摘要（按信息增量分段，适用条件段首直给主判据）：在输入相同且缺少外部验证器的对称多轮辩论模型中，单个智能体对正确答案的后验信念满足鞅（Martingale）性质，其期望不随讨论轮次变化。相关实验表明，多轮辩论相较于独立采样投票未能稳定提高准确率。……
>
> 多智能体系统的适用性主要取决于上下文规模、数据访问权限、独立子任务推理时延、步骤间状态依赖及单模型能力。对于长文档分析与多工具检索任务，子智能体可在独立上下文窗口内分别提炼证据，缓解长上下文中的注意力分散。……
>
> 1.3　现有多智能体系统的失效分布与成因
>
> 多智能体系统的任务失败往往与职责划分、节点间的信息交接及结果核验有关。随着任务从短文本问答扩展到多文件开发和连续工具调用，前序步骤遗漏的约束可能影响后续多个决策。
>
> 早期的多智能体辩论（Multi-Agent Debate，MAD）研究主要考察节点间的互评能否纠正推理错误。Du 等 [8] 令多个智能体围绕同一问题反复评议并修正答案，Liang 等 [9] 则引入正反双方和独立评判节点。MetaGPT [10] 和 AutoGen [11] 分别面向软件开发和通用会话任务组织多角色协作。在这些任务中，后续节点往往需要依据上游交付的中间结果继续执行，因而还需判断该结果是否满足原始任务要求。

Rule: in multi-question or multi-dimension long-report abstracts, separate distinct evidence tiers or applicability frameworks into functional paragraphs—with paragraph 1 stating the research problem, object, or purpose (plus the baseline gap when a comparative baseline gap directly motivates the study), and subsequent analytical paragraphs stating their governing factor list, proposition, or main result either directly in the opening sentence or immediately after a concise sentence establishing the directly load-bearing experimental constraint or formal premise (whereas standard single-paragraph abstracts unfold compactly under the skill's default convention as `research problem, object, or purpose [and motivating baseline gap when comparative] → method/model → principal results/theorems → bounded conclusion` without forced paragraph splits, pre-problem warm-up, or narrow sub-case detours, `structure.md` §2.2). In thematic body sections and analytical paragraphs, judge core-first placement by direct argumentative dependency—open directly with the core distinction or locally scoped analytical judgment promised by the heading and immediately supported by the section's evidence (or immediately after the concise formal premise/definition on which that judgment depends, `structure.md` §2.4, `language.md` §5.2), situating historical literature after establishing the analytical focus.

## 47. 收紧绝对化否定，在总结节区分理论结论、实验观察与工程建议

Original (escalating empirical instability into universal impossibility in an architecture-selection draft, and a 120-char bold conclusion header mixing empirical facts with author proposals — `需修`; see §§30, 34 for individual-martingale to collective-voting peak leaps):

> 选型判据节草稿：在单窗口足以容纳输入、各节点共享同一短文本输入且缺少外部验证器的封闭式推理任务中，多轮交互既受后验信念鞅性质与多数同化效应制约而难以使 $q_{M,m}$ 稳定高于多次独立采样投票成功率 $q_{S,m}$，又因跨轮重复读取消息或离线训练拓扑而使 $C_M > C_S$，正向期望净收益条件无法成立。
>
> 主要结论节草稿（以 5.1 节为例）：第二，**在通信与状态管理机制层面，按序发言配合中心节点统一提炼摘要可抑制局部信息缺失引发的片面推测，分阶段节点与有向边裁剪可按比例削减多轮通信开销，确定性外部真值核验配合读写隔离、带版本控制的共享黑板则可阻断错误中间结果扩散并防止异步状态回退**。……引入单元测试沙箱或约束求解器执行确定性外部真值核验可拦截错误中间结果，配合读写隔离、按底层数据源版本号拒收过期写入的共享黑板，能够保障跨节点状态单调一致。

Revised:

> 选型判据节（保留适用范围、收紧推论跨度并拆分为单命题短句）：在各节点共享同一短文本输入且缺少外部验证器的封闭式推理任务中，多轮交互相较于独立采样投票未能稳定提高成功率。架构选型需同时核算在线推理费用与分摊后的离线训练成本。当协作相对于可行单智能体基线带来的期望交付价值增量超过期望总成本增量时，协作方案的期望净收益高于该基线。
>
> 5.1　主要结论（多问题报告案例）
>
> **（1）多智能体协作的适用条件**
>
> ……对于可通过投票确定答案的推理任务，若各节点接收相同输入且缺少外部验证器，宜优先采用独立采样投票。在同质智能体的对称辩论模型中，单个智能体对正确答案的后验概率序列构成鞅，其期望不随讨论轮次变化 [13]。在图 2.1 所示的实验中，两款模型在七项基准上的平均投票准确率均在讨论前达到最高。引入角色分工或多智能体强化学习后，多轮讨论在数学推理任务上也未表现出稳定优势 [13, 14]。
>
> **（2）智能体间的通信与状态管理**
>
> ……对于多步有状态任务，本文提出将候选结果与已核验的状态分开存储。外部验证器检查候选结果是否满足任务约束，共享黑板依据数据源版本号拒收过期写入。本文将上述条件归纳为架构选型决策树（图 4.1）。

Rule: (1) do not escalate empirical instability (`未能稳定提高`) into universal mathematical impossibility (`无法成立`, `language.md` §4.1; see §§30, 34 for separating individual belief expectations from collective majority-vote accuracy), and split multi-judgment sentences cleanly at logical joints (`language.md` §2.7); (2) conventional structural headings (`主要结论`, `研究局限与展望`, numbered `5.1`/`5.2` here only as a report case) are valid (`language.md` §7); multi-question conclusion sections may optionally use concise thematic subheadings (`**（1）……**`) with focused paragraphs (guided by information increment rather than a rigid 2–4 sentence cap) to replace throat-clearing `本文归纳出以下主要结论` lead-ins and self-repeating compound `第一，……` topic sentences (`language.md` §2.7, `structure.md` §2.9); and conclusion sections explicitly separate model-bound theoretical properties, benchmark-scoped empirical observations, and author-marked engineering proposals or recommendations (`宜优先采用……`、`本文提出……`, `language.md` §4.4, `structure.md` §2.9).
