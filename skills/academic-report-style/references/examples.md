# Revision examples

These examples demonstrate language and reasoning edits. They do not establish the truth of the underlying technical claims. Preserve
the evidence available in the actual document when applying them.

## 1. A noun string does not define the object

Original:

> NVIDIA Isaac OS：计算图与控制／AI 参考应用

Revised:

> NVIDIA Isaac OS：面向机器人应用的运行时框架

Rule: a title may be a noun phrase, but it must define what the object is. A list of components is not a definition.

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

Revised when the paragraph's evidence shows that communication overhead grows with agent count:

> 协作收益可能被随成员数量增长的通信开销抵消。

Rule: replace an empty importance marker with the specific trade-off supported by the paragraph. Use “可能” only when the evidence does not establish the effect
unconditionally.

## 10. Split a hidden subject switch

Original:

> 协调器汇总各成员结果并完成投票，从而显著降低了任务成本。

Revised:

> 协调器汇总各成员结果并执行投票。实验结果显示，该机制在[条件]下降低了[成本指标]。

Rule: separate the mechanism from the measured outcome and preserve the conditions that support the outcome.

## 11. Preserve a necessary scope condition

Original:

> 该方法适用于资源受限场景。

Revised when the method requires a shared state store:

> 在成员能够访问共享状态存储的条件下，该方法适用于资源受限场景。

Rule: concision must not remove the prerequisite that determines applicability.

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

> 协调器先聚合各成员的关键证据，再依据投票规则生成团队决策。图中结果显示，在[条件]下，该机制使[指标]由[初值]变为[结果]。

Rule: use formal spoken prose about mechanism and evidence. Fill values from the actual source.

## 17. Keep titles as noun phrases

Suitable title:

> 多智能体协作中的消息路由机制

Unnecessary full-sentence title:

> 多智能体协作采用消息路由机制来提高协作效率。

Rule: titles and labels name their subject. Claims about mechanism and effect belong in body prose unless the report deliberately uses
assertion-style headings.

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
