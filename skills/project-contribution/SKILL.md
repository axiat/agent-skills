---
name: project-contribution
description: >-
  Summarizes one project's contribution for a resume or bio: owned
  outcome, what was built, then only the 特别之处 that belongs to this
  project (proof/safety, solo delivery, or measured effect). Ctrip
  altitude, intern length, no worklog numbers. Use when the user asks
  to write resume bullets, 项目经历, 总结贡献, 简介, or to turn a repo/log
  into experience lines.
license: CC-BY-4.0
---

# Project Contribution

Turn one project into resume or bio lines. Default three bullets.
Extra bullets exist only to carry this project's 特别之处, not to fill
a template.

## When to use

- Write or rewrite 项目经历 / internship / work bullets.
- Turn a repo, worklog, or handover into experience lines.
- Write a short 简介 of one project.
- User says 总结贡献, 这段怎么写进简历, or 简介.

## When not to use

- Paper Introduction or contribution list in a manuscript.
  Use `intro-drafter` or `tech-paper-template`.
- Dumping git log, CAN IDs, RMSE, or test-report numbers as bullets.
- Inventing a vendor/field bullet or a 「提升 xx%」 the project does
  not have.

## Layers

**Always (skeleton)**

1. **做成了什么** — scope and result. One owned outcome. Category at
   the right altitude (自动驾驶, not 低速 crawl).
2. **造了什么** — artifacts handed over (drivers, interface, pipeline).
   Lead-in `软件栈：` or equivalent.

**Then only the 特别之处 this project actually has**

| 特别之处 | When it is real | Typical lead-in |
|---|---|---|
| 怎么证明 / 安全怎么做的 | layered test, fail-closed design, not a slogan | `验证流程：` |
| 事情是怎么被推完的 | one person ran vendor, materials, field, cadence | `项目推进、材料沟通与现场排查：` |
| 效果 | coverage, latency, scale, a measured delta | same slot as Ctrip 规模数字 |

Do not invent the empty columns. S20 used proof + solo delivery,
not 「提升 xx%」. Ctrip uses effect. Huawei internships often stop
at the artifact (layer 2).

## Procedure

1. Read the source (repo, log, user's draft). List owned outcome,
   artifacts, proof, delivery, effect. Cross out diary facts:
   versions, 「首次」, speeds, bus rates, checksum counts, RMSE,
   preprocess milliseconds, state-machine enums, parenthetical
   driver caveats. Those stay in the interview.
2. Name the category, not the lab note. 安全状态机 not
   DISARMED/ARMED/SAFE_STOP. 广播域不通 not 雷达/组合导航广播域与网段.
3. Draft intern-length bullets: header + about three, each a
   lead-in plus two or three clauses. Work-experience entries may
   nest one level, Ctrip-style (`覆盖…，完成…，并走完…`). Internship
   does not get Ctrip's three-level nest.
4. Do not restate the outcome in later bullets (no second
   「实现实地自动驾驶」).
5. No self-eval verbs except 「独立完成」 when they owned it.
   Not 主导完成, not 首次跑通. Do not list 车辆工程师 / 硬件工程师 /
   项目经理 as titles; delivery coverage lives in the optional
   fourth bullet.
6. If the user is iterating, argue altitude and 特别之处 first,
   then paste a full block. Do not drip single-phrase patches.

## Output

Paste-ready Chinese (and English if the resume is bilingual).

```
单位 / 职位 / 项目一行
- 做成了什么（owned outcome）
- 软件栈：造了什么
- [optional] 验证流程 / 效果 / 项目推进… 仅保留真实的特别之处
```

For 简介: the same altitude in a short paragraph — outcome +
built + the one 特别之处. No log numbers.

## Negative examples (do not emit)

- Autoware 0.51, planner max_vel 1.2 m/s, CheckSum 45/45,
  NDT 4199→69 ms, GNSS/LIO RMSE 1.555 m.
- 「多种手段共同保障人员安全」 with no mechanism.
- A fourth bullet of 对接/现场 on a team internship that did not
  run delivery.
- 「提升 xx%」 when the source has no such measurement.
