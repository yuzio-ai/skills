# YUZIO Skills

**English** · [中文](README.zh-CN.md)

Choose a skill for the task at hand. Each active skill is self-contained and works independently. See [retired skills and alternatives](#retired) for older workflows.

## Active skills

```mermaid
---
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 24
    padding: 8
---
flowchart TB
    G{"What do you need?"}
    G --> P["Performance optimization<br/>Perf-Opt"]
    G --> L["Architecture and simplification<br/>Arch-Lens"]
    G --> E["Explore ideas and test assumptions<br/>Exp-Dive"]
    G --> D["Review and repair a change<br/>Diff-Loop"]
    class E human
    class P,L,D automatic
    classDef human fill:#fff1db,stroke:#bf8424,color:#603f0b
    classDef automatic fill:#e8f1ff,stroke:#547fb8,color:#193d6a
```

| Skill | Purpose | Entry | Version and protocol |
|---|---|---|---|
| perf-opt | Finds bottlenecks, isolates performance gains and implements authorized optimizations | [SKILL.md](perf-opt/SKILL.md) | [release.json](perf-opt/release.json) |
| arch-lens | Reviews architecture, identifies avoidable complexity and proposes or implements authorized simplifications | [SKILL.md](arch-lens/SKILL.md) | [release.json](arch-lens/release.json) |
| exp-dive | Explores ideas, challenges assumptions and weighs tradeoffs in conversation | [SKILL.md](exp-dive/SKILL.md) | [release.json](exp-dive/release.json) |
| diff-loop | Reviews one change with multiple agents, fixes defects, updates stale content and verifies the result | [SKILL.md](diff-loop/SKILL.md) | [release.json](diff-loop/release.json) |

Diff-Loop requires at least two independent general-purpose subagents.

## Install

Run the installation command for each skill you need from the target project's root:

```sh
npx skills add yuzio-ai/skills --skill perf-opt
npx skills add yuzio-ai/skills --skill arch-lens
npx skills add yuzio-ai/skills --skill exp-dive
npx skills add yuzio-ai/skills --skill diff-loop
```

Installation defaults to project scope; add `-g` for user scope or `-a <tool-a> <tool-b>` to select tools. Use the source repository's absolute path for unpublished local content. Alternatively, copy the complete skill directory to a location supported by the host, including references, templates, scripts and hidden files. Installation does not initialize business projects.

Confirm that the host loads the intended directory and check its `release.json`, especially if both project and user copies exist.

## Invocation

Jump to: [Perf-Opt](#perf-opt) · [Arch-Lens](#arch-lens) · [Exp-Dive](#exp-dive) · [Diff-Loop](#diff-loop).

After installation, enter `$skill-name` in the agent chat. Add an entry if applicable, then include the project, target, goal and constraints as needed. The examples below are **chat prompts**. Replace `<…>` with actual values. Other hosts use their own invocation syntax. Examples retain the Chinese labels used in the skill prompts.

Perf-Opt, Arch-Lens and Diff-Loop default to the current project. Exp-Dive can start without a project. All four work in chat by default and require no project storage directory. Committing, pushing and publishing require separate authorization.

### Perf-Opt

Send `$perf-opt` on its own to diagnose the current project without naming a bottleneck. You can also narrow the scope or explicitly request implementation. Use each example separately.

```text
$perf-opt
```

```text
$perf-opt 重点检查 App 启动和首页滚动性能。
```

```text
$perf-opt 访客体验和工程运行效率都要优化，直接实施并验证。
```

By default, Perf-Opt leaves project files unchanged; approving a diagnosis or plan does not itself authorize edits. It prefers the project's existing tools, separates local and end-to-end gains, and distinguishes hypotheses, measurements and verified improvements. For architecture changes, you can also use Arch-Lens.

Full rules: [Perf-Opt](perf-opt/SKILL.md).

### Arch-Lens

Send `$arch-lens` to review the current project's architecture against its real requirements and workflows. It identifies what can be simplified and what should stay, even when you have no specific issue in mind.

```text
$arch-lens
```

You can also narrow the scope and request a design only.

```text
$arch-lens 重点检查数据持久化和状态管理，给出完整的精简重构方案，先不要改代码。
```

Diagnosis and design are read-only by default. If you want code changes, explicitly request implementation, even after approving the design.

```text
$arch-lens 实施刚才确认的精简方案，验证原有功能和受影响路径的性能。
```

Arch-Lens compares maintenance costs and risks and distinguishes expected gains from measurements. Use Perf-Opt for a dedicated performance investigation. See the [Arch-Lens instructions](arch-lens/SKILL.md).

### Exp-Dive

Use `$exp-dive` to explore an idea or challenge a proposal. Invoke it on its own to continue the current discussion, or describe the decision you face. No project or other skills are required.

Hosts that support implicit invocation can also select Exp-Dive when you ask to explore options together. Ordinary factual questions, direct implementation requests and discussions about Exp-Dive itself fall outside its scope.

```text
$exp-dive 收藏了很多文章却很少回看。一起想想原因，值得做推荐功能吗？
```

```text
$exp-dive 挑战一下刚才的方案，找出最容易出错的假设，再一起定下首版范围和验收条件。
```

A discussion can end with a decision. When you are preparing for development, Exp-Dive summarizes an actionable plan and asks you to confirm it as a whole before finalizing it. It keeps the discussion in chat unless you ask it to save a document such as `TASK.md`. Approving or saving a plan does not authorize implementation. See the [Exp-Dive instructions](exp-dive/SKILL.md).

### Diff-Loop

Run `$diff-loop` after a change. If requested when assigning a task, it preserves the baseline before editing and starts the review once implementation is complete. It defaults to repairing the current change and updating affected documentation. It follows callers and dependencies only as far as the impact extends. Use each example separately.

```text
$diff-loop
```

```text
实现设置页搜索，完成后执行 $diff-loop。
```

```text
$diff-loop 只审查最近一次提交及受影响的调用链，不修改文件。
```

Diff-Loop needs at least two independent general-purpose subagents. They can work in batches without a custom role. Each confirmed issue, including low-impact defects, requires independent verification. If an unrelated pre-existing issue blocks required checks, Diff-Loop reports the blocker and keeps the original scope. It checks for concurrent edits before applying isolated fixes and leaves the Git index and history untouched. Diff-Loop reviews one change in chat. It does not maintain a task queue or persistent handoff records. See the [Diff-Loop instructions](diff-loop/SKILL.md).

#### Optional review before delivery

The rule below names the `diff-loop` skill directly. Each agent uses its own method to load it. Install the skill where your agent can find it and add the rule to the instructions it reads before starting work.

For Codex, choose **one** [instruction file](https://developers.openai.com/codex/guides/agents-md/).

- **One project** — Install Diff-Loop in the project and use the repository’s root `AGENTS.md`.
- **All projects** — Install it for your user with `npx skills add yuzio-ai/skills --skill diff-loop -g` and use `~/.codex/AGENTS.md` (or `$CODEX_HOME/AGENTS.md` if set).

If the chosen directory has a nonempty `AGENTS.override.md`, add the block there instead. Start a new Codex session to load the rule. For example, a feature, its tests, and its documentation share one review cycle, even if fixes require several rounds of review.

```markdown
## Review Before Delivery

- For any task that changes a deliverable, the primary agent must load the `diff-loop` skill using the host’s supported method and follow its instructions to preserve the baseline before the first edit. After integrating all requested changes, start a single review cycle with that skill before delivery.
- Review each phase separately only if the user explicitly requests a separate delivery for each phase. Internal task breakdowns, implementation steps, parallel subtasks, conversation turns, and progress updates do not trigger separate cycles.
- Keep all changes made before delivery, including review fixes, in the same cycle. Repeat verification and review as required by the skill. Treat further changes after delivery as a new delivery.
- Report the engineering work as complete only when the final changes meet the skill’s completion criteria and receive a `PASS` verdict. If blocked, explain why. Never silently skip the review or substitute self-review for independent review.
- Discussion or analysis alone requires no review cycle. If the user asks only for a review of existing changes, use the `diff-loop` skill in read-only mode and report the actual verdict.
```

<a id="retired"></a>

## Retired skills and alternatives

On 2026-12-17 we retired four skills and moved their source and tests to the [archive](retired/README.md). Maintenance has ended. Choose an alternative by task. None provides an automatic upgrade or imports previous records.

| Retired skill | What to use now | What ended |
|---|---|---|
| [Cohestra](retired/cohestra/SKILL.retired.md) | [Exp-Dive](#exp-dive) for requirements and design discussions, [Diff-Loop](#diff-loop) for review and fixes | Persistent stages, handoffs and acceptance tracking |
| [Cadra](retired/cadra/SKILL.retired.md) | No direct successor. Plan and run tasks individually. | Batch scheduling, checkpoints and Run recovery |
| [Relatra](retired/relatra/SKILL.retired.md) | No direct successor. Ask for a summary of the relevant commits and task records. | Periodic reports, reusable ledgers and usage statistics |
| [Vistra](retired/vistra/SKILL.retired.md) | No direct successor. Use your project's design guidelines and visual tools. | Structured visual exploration, comparisons and handoffs |

Existing installations and local `.yuzio/` data stay in place. Keep any records you need and update prompts or automation that still call retired skills. Arch-Lens and Perf-Opt are independent tools for architecture and performance work.

## Maintenance and checks

For the full repository test suite, we recommend Python 3.12. Run the following command from the repository root.

```sh
python3 -B -m unittest discover -s tests -p 'test_*.py'
```

See the [test guide](tests/README.md) for test layout, per-skill commands and acceptance scenarios. Checks cover package metadata, document links, resource integrity in isolated copies and offline regressions. Actual installer behavior, agent execution and visual acceptance are validated separately.

Versions and protocols are maintained in each package's `release.json`. See the [maintenance and versioning rules](AGENTS.md#版本管理) for bump criteria, compatibility and pre-commit checks. Keep both README languages in sync. Commits, pushes and release tags require explicit authorization. License: [MIT](LICENSE).
