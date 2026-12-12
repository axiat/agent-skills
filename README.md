# agent-skills

自用的 AI agent 技能库与跨 CLI 写作/工作流规范公开仓库。单一事实来源为本机的 `~/.agents/skills/` 与对应配置原文件，本仓库通过 `sync.sh` 定期同步并脱敏后发布。

## 内容

- `skills/` — 13 个本人原创的可复用技能，每个含 `SKILL.md` 及脚本/引用/模板。
- `memory/` — 跨 agent 共享偏好与规范（同步时自动剥离本机认证、远程主机/集群、代理及个人归档段落）：
  - `AI_SHARED_MEMORY.md` — 写作风格、正式书面陈述规范、文件命名规范与跨 CLI 技能安装约定。
  - `prefer-parallel-speed.md` — 通用工作偏好：复杂任务并发子代理、独立核验、可复用结论及时落文件。
  - `RTK.md` — `rtk` token 优化代理用法。
  - `CLAUDE.md` — Claude 全局指令（以 `@` 引用前两者）。
  - `claude-auto/` — 通用跨会话自动记忆。
- `ppt-templates/` — 学术汇报模板说明、SVG 模板与措辞改写对照示例（所有 `.pptx` 均保留在本机）。

## 技能清单

| 技能 | 用途 |
|---|---|
| [academic-report-style](skills/academic-report-style/) | 中文学术报告、研究报告、技术报告、专家报告及讲稿的撰写、润色、结构规划与文风审查。本地版由独立子代理复核，[Gemini 网页版 ZIP](https://github.com/axiat/agent-skills/raw/refs/heads/main/gemini/academic-report-style.zip) 使用同一份 12 项清单逐项复查。 |
| benchmark-paper-template | 基准/评测论文脚手架：五支柱框架，产出完整性审计、六段式 Introduction、第 2–7 节骨架与投稿前清单。 |
| embodied-ai-meeting-summary | 具身智能组会报告整理为三层中文摘要，维护 Obsidian 论文索引、REGISTRY.md 组会日志与 append-only full_log。 |
| figure-designer | 论文三大核心图（Motivated Example、方案总览、实验结果）设计顾问，含通用规则审计与完整性门。 |
| idea-evaluator | 五维框架 + 致命缺陷门 + 范式转移探针 + 可行性检查评估研究想法，给出审稿式结论。 |
| intro-drafter | 起草六段式 Introduction 提纲（背景、局限、问题本质、挑战、方案、贡献），含类型定位与对齐检查。 |
| ppt-master | （本人修改版）AI 驱动的 SVG 幻灯片与原生 PPTX 制作/编辑流水线：含学术、专家汇报与个人汇报路由、图标库、预览与导出。 |
| pre-submission-reviewer | 投稿前五维评审 + 禁用 AI 腔词汇与破折号扫描，产出分级（CRITICAL/MAJOR/MINOR）发现与 1–10 评分。 |
| project-contribution | 把一个项目转为中文（可选双语）简历/简介要点：产出、构建物、只属于该项目的差异化点。 |
| research-paper-reader | 读并评估论文，产出快决策卡（A–D 评分）与详细分析报告，归档并更新阅读索引与 REGISTRY.md。 |
| stage-work-brief | 把阶段工作记录、git 历史与测试材料整理为按项目阶段组织的成果型工作简报（月报），供导师/管理者汇报。 |
| tech-paper-template | 规划论文逻辑骨架：七格思维模板表，定位 Technique vs New Problem/Setting，起草前四项一致性检查。 |
| vibe-research-workflow | 元技能：AI 辅助学术研究的 Vibe Coding/Figure/Writing 三子流程，含学术诚信规则与工具推荐。 |

## 收录范围

收录本人原创（含深度改造的 `ppt-master`）的可复用技能与通用规范。第三方开源技能、非原创技能以及强绑定本机账号或集群环境的本地技能不纳入本仓库。

同步脚本 `sync.sh` 采用模式匹配自动剥离敏感信息（本机认证/集群/代理段落、本机用户名绝对路径、第三方实名及内部参考稿标题等），脚本自身不含密钥或第三方实名字面量。

## 同步与复用

- 更新仓库：在本仓库根目录运行 `./sync.sh`，从 `~/.agents/skills/` 与原配置文件重新同步并执行脱敏，检查 `git status` 与 `git diff` 后提交。
- 使用技能：将 `skills/<name>/` 复制到 `~/.agents/skills/<name>/`；Claude Code 侧可建立符号链接 `~/.claude/skills/<name> -> ~/.agents/skills/<name>`（Codex/Grok/opencode 等工具直接扫描 `~/.agents/skills`）。
- 复用规范：按需参考 `memory/` 下文档并替换为本机路径与个人配置。
