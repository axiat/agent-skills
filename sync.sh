#!/usr/bin/env bash
# Re-sync skills, shared memory, and PPT templates from the live machine into this public repo,
# then strip private sections, local home paths, secrets, and third-party personal names.
# Idempotent. Pattern-based replacements embed no secret values or third-party name literals.
set -euo pipefail

SRC_SKILLS="$HOME/.agents/skills"
DST="$(cd "$(dirname "$0")" && pwd)"
HOME_SLUG="${HOME//\//-}"

SKILLS=(
  academic-report-style benchmark-paper-template embodied-ai-meeting-summary
  figure-designer idea-evaluator intro-drafter
  ppt-master pre-submission-reviewer project-contribution
  research-paper-reader stage-work-brief tech-paper-template
  vibe-research-workflow
)

mkdir -p "$DST/skills" "$DST/memory/claude-auto"

# 1. Skills (mirror; drop junk and any nested VCS metadata)
for s in "${SKILLS[@]}"; do
  [ -d "$SRC_SKILLS/$s" ] || { echo "skip missing $s"; continue; }
  rsync -a --delete \
    --exclude='__pycache__/' --exclude='*.pyc' --exclude='*.log' \
    --exclude='.DS_Store' --exclude='.git/' \
    "$SRC_SKILLS/$s" "$DST/skills/"
done

# 2. Memory / config (exclude private repo/proxy notes)
cp "$HOME/AI_SHARED_MEMORY.md" "$DST/memory/AI_SHARED_MEMORY.md"
cp "$HOME/.codex/RTK.md" "$DST/memory/RTK.md" 2>/dev/null || true
cp "$HOME/.claude/CLAUDE.md" "$DST/memory/CLAUDE.md" 2>/dev/null || true
rsync -a --delete --delete-excluded \
  --exclude='agent-skills-backup-repo.md' \
  --exclude='*proxy*' \
  "$HOME/.claude/projects/${HOME_SLUG}/memory/" "$DST/memory/claude-auto/" 2>/dev/null || true
cp "$HOME/.claude/projects/${HOME_SLUG}-code-orin/memory/prefer-parallel-speed.md" \
  "$DST/memory/prefer-parallel-speed.md" 2>/dev/null || true

# 2b. PPT templates and reference notes (text and small assets only; every .pptx stays local)
rsync -a --delete --exclude='*.pptx' --exclude='.DS_Store' "$HOME/ppt-templates/" "$DST/ppt-templates/"

# 3. Scrub helpers (portable in-place edit via temp file; works on BSD and GNU tools alike).
scrub() { # scrub <file> <sed-extended-script>
  local f="$1" script="$2" tmp
  [ -f "$f" ] || return 0
  tmp="$(mktemp)"
  sed -E "$script" "$f" > "$tmp" && mv "$tmp" "$f"
}

drop_md_sections() { # drop_md_sections <file> <heading-regex>
  local f="$1" pat="$2" tmp
  [ -f "$f" ] || return 0
  tmp="$(mktemp)"
  awk -v pat="$pat" '
    /^## / { skip = ($0 ~ pat) ? 1 : 0 }
    !skip { print }
  ' "$f" | awk '{ lines[NR] = $0 } END {
    end = NR
    while (end > 0 && lines[end] ~ /^[[:space:]]*$/) end--
    for (i = 1; i <= end; i++) print lines[i]
  }' > "$tmp" && mv "$tmp" "$f"
}

# 3a. Shared memory: strip machine/campus/cluster/personal sections and scrub remaining refs.
MEM="$DST/memory/AI_SHARED_MEMORY.md"
drop_md_sections "$MEM" '^## (BUAA Unified Auth|Remote Experiment Topology|Orin Board Access|千问录音归档)'
scrub "$MEM" 's|(password: `)[^`]+|\1<REDACTED>|g'
scrub "$MEM" 's|Reference sample: [^ ]* 组会 PPT \(`~/ppt-templates/references/buaa_forum_share/[^`]+`\)|Reference sample: a BUAA 组会 PPT template (`~/ppt-templates/references/buaa_forum_share/`)|'
scrub "$MEM" 's|（[^）]*、冻结VLA）与 `~/Qbsidian|（组会样例两份）与 `~/Qbsidian|'
scrub "$MEM" 's|未报销_2026-08-26_[^`]+_铁路电子客票_[0-9.]+元\.pdf|未报销_2026-08-26_<姓名>_G000_出发站-到达站_铁路电子客票_100.00元.pdf|; s|…_[0-9.]+元_出差审批表\.pdf|…_100.00元_出差审批表.pdf|'
scrub "$MEM" 's|date \+ [^ +]+ \+ matter|date + <姓名> + matter|; s|2026-09-02_[^_]+_助教申请表_v02\.docx|2026-09-02_<姓名>_助教申请表_v02.docx|'

scrub "$DST/memory/CLAUDE.md" "s|${HOME}/|~/|g"
scrub "$DST/memory/claude-auto/MEMORY.md" '/(agent-skills-backup-repo|proxy)\.md/d; /proxy/d'

# 3b. Skills: scrub internal proxy hosts, local absolute home paths, and personal binding.
scrub "$DST/skills/vibe-research-workflow/references/tool-selection.md" \
  '/serve this purpose\)/ s|hk\.[A-Za-z0-9.-]+ and vip\.[A-Za-z0-9.-]+|hk.<lab-proxy-host> and vip.<lab-proxy-host>|'

scrub "$DST/skills/academic-report-style/SKILL.md" "s|${HOME}/|~/|g"
scrub "$DST/skills/academic-report-style/references/language.md" "s|${HOME}/|~/|g"

scrub "$DST/skills/ppt-master/workflows/expert-presentation.md" "s|${HOME}/|~/|g"

# Generic pass: local absolute home paths in any synced skill text file become ~/.
# Only files that contain the path are rewritten (scrub's temp-file swap would otherwise reset modes).
for s in "${SKILLS[@]}"; do
  [ -d "$DST/skills/$s" ] || continue
  { grep -rlF --include='*.md' --include='*.txt' --include='*.json' "${HOME}/" "$DST/skills/$s" 2>/dev/null || true; } |
    while IFS= read -r f; do scrub "$f" "s|${HOME}/|~/|g"; done
done
scrub "$DST/skills/ppt-master/SKILL.md" \
  's|whose subject is explicitly the current user or [^,]+,|whose subject is explicitly the current user (matching `local-personal-profile.md`),|'
scrub "$DST/skills/ppt-master/workflows/personal-presentation.md" \
  's|explicitly about \*\*[^*]+\*\* or the \*\*current user'\''s own\*\*|explicitly about the **bound user** or the **current user'\''s own**|'
scrub "$DST/skills/ppt-master/references/local-personal-profile.md" \
  's|本绑定由[^于]+于|本绑定由<本地用户>于|; s|^- \*\*主体\*\*：.*|- **主体**：<本地绑定用户>（部署到本机时替换为实际姓名）。|; s|明确写“[^”]+”|明确写绑定主体姓名|; s|解析为[^；]+；|解析为当前绑定主体；|; s|^- \*\*入口\*\*：\[[^]]+\]\([^)]+\)|- **入口**：[个人展示资料](~/Sync/Resumes/<个人展示资料目录>/README.md)|'

# 3c. PPT template notes: strip local home paths, third-party names, and internal deck titles.
EXPERT_README="$DST/ppt-templates/references/buaa_expert_report/README.md"
scrub "$EXPERT_README" "s#${HOME}/#~/#g"
scrub "$EXPERT_README" \
  's#^\| `2026-05-07_[^`]+\.pptx` \|.*#| `2026-05-07_<主讲人>_项目汇报参考稿.pptx` | 项目汇报，16:9，42 页，首选风格来源。 |#; s#^\| `2026-04-19_[^`]+\.pptx` \|.*#| `2026-04-19_<主讲人>_研讨会参考稿.pptx` | 研讨会报告，41 页，含视频。用于封面、概念起源、架构分层、本团队系统和结束页。 |#; s#^\| 本团队系统 \| 26 \| .* \|#| 本团队系统 | 26 | 团队自研系统架构页 |#; s#~/Qbsidian/phd/presentations/2026-11-15_[^/`]+/#~/Qbsidian/phd/presentations/<立项汇报项目>/#g'

FORUM_README="$DST/ppt-templates/references/buaa_forum_share/README.md"
scrub "$FORUM_README" "s|${HOME}/|~/|g"
scrub "$FORUM_README" \
  's|2025-10-17_[^_]+_DSRL\.pptx|2025-10-17_<同学>_DSRL.pptx|g; s|[^。； ]+ DSRL 文件|组会 DSRL 示例文件|g; s|`[^`]*_端云协同演化_20260711\.pptx`|`<同学>_端云协同演化_20260711.pptx`（仅本机）|; s|博士论坛.{0,12} 8 页截图|博士论坛同学汇报的 8 页截图|; s|`冻结VLA_RL控制面_[^`]+\.pptx`|`冻结VLA_RL控制面_示例终稿.pptx`|; s|projects/[A-Za-z0-9_]+_forum_replica_ppt169_[0-9]+/|projects/<forum_replica_project>/|'

FORUM_SPEC="$DST/ppt-templates/buaa_forum_share/design_spec.md"
scrub "$FORUM_SPEC" "s|${HOME}/|~/|g"
scrub "$FORUM_SPEC" \
  's|2025-10-17_[^_]+_DSRL\.pptx|2025-10-17_<同学>_DSRL.pptx|g; s|；[^；。"]{2,4}DSRL|；同学 DSRL|g; s|；[^；。"]{2,4} 2025-10-17 DSRL|；同学 2025-10-17 DSRL|g; s|冻结VLA_RL控制面_[^."`]+\.pptx|冻结VLA_RL控制面_示例终稿.pptx|g; s|2026-07-11 博士论坛.{0,12}汇报《[^》]+》|2026-07-11 博士论坛同学汇报|'

echo "Synced + scrubbed. Run 'git status' to review before committing."
