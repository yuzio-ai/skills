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
    G --> D["Review a change<br/>Diff-Review"]
    G --> S["Reconcile review reports<br/>Diff-Synthesis"]
    class E human
    class P,L,D,S automatic
    classDef human fill:#fff1db,stroke:#bf8424,color:#603f0b
    classDef automatic fill:#e8f1ff,stroke:#547fb8,color:#193d6a
```

| Skill | Purpose | Entry | Version and protocol |
|---|---|---|---|
| perf-opt | Finds bottlenecks, isolates performance gains and implements authorized optimizations | [SKILL.md](perf-opt/SKILL.md) | [release.json](perf-opt/release.json) |
| arch-lens | Reviews architecture, identifies avoidable complexity and proposes or implements authorized simplifications | [SKILL.md](arch-lens/SKILL.md) | [release.json](arch-lens/release.json) |
| exp-dive | Explores ideas, challenges assumptions and weighs tradeoffs in conversation | [SKILL.md](exp-dive/SKILL.md) | [release.json](exp-dive/release.json) |
| diff-review | Reviews a change in the current agent and reports defects, missing requirements and verification gaps | [SKILL.md](diff-review/SKILL.md) | [release.json](diff-review/release.json) |
| diff-synthesis | Groups findings by root cause, checks conflicting evidence and gives a combined verdict | [SKILL.md](diff-synthesis/SKILL.md) | [release.json](diff-synthesis/release.json) |

## Install

Run the installation command for each skill you need from the target project's root:

```sh
npx skills add yuzio-ai/skills --skill perf-opt
npx skills add yuzio-ai/skills --skill arch-lens
npx skills add yuzio-ai/skills --skill exp-dive
npx skills add yuzio-ai/skills --skill diff-review
npx skills add yuzio-ai/skills --skill diff-synthesis
```

Installation defaults to project scope; add `-g` for user scope or `-a <tool-a> <tool-b>` to select tools. Use the source repository's absolute path for unpublished local content. Alternatively, copy the complete skill directory to a location supported by the host, including references, templates, scripts and hidden files. Installation does not initialize business projects.

Confirm that the host loads the intended directory and check its `release.json`, especially if both project and user copies exist.

## Invocation

Jump to: [Perf-Opt](#perf-opt) · [Arch-Lens](#arch-lens) · [Exp-Dive](#exp-dive) · [Diff-Review](#diff-review) · [Diff-Synthesis](#diff-synthesis).

After installation, enter `$skill-name` in the agent chat. Add an entry if applicable, then include the project, target, goal and constraints as needed. The examples below are **chat prompts**. Replace `<…>` with actual values. Other hosts use their own invocation syntax. Examples retain the Chinese labels used in the skill prompts.

Perf-Opt, Arch-Lens and Diff-Review default to the current project. Exp-Dive and Diff-Synthesis can start without a project. Diff-Synthesis checks findings against the supplied reports and any target you specify, and flags missing evidence. All skills work in chat and require no project storage directory. Committing, pushing and publishing require separate authorization.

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

### Diff-Review

`$diff-review` checks all uncommitted changes by default. You can specify the index, a commit, a branch or a PR. The current agent reviews the entire target, including affected callers, tests and documentation, without spawning subagents. Use each example separately.

```text
$diff-review
```

```text
$diff-review 审查当前分支相对 main 的变更。
```

```text
$diff-review 审查 PR #42，重点核对导出权限和错误处理。
```

Each [Diff-Review report](diff-review/SKILL.md) lists findings with locations, triggers, impact and evidence, followed by the source, versions, scope, checks and gaps. A confirmed issue yields `FAIL`. With no confirmed issues, missing critical evidence yields `INCONCLUSIVE`. Only adequate coverage and evidence with no confirmed issues yield `PASS`.

**Using multiple tools** — Give each coding agent the same requirements, baseline and target. To compare uncommitted work across tools, provide the same frozen snapshot and a verifiable identifier. Without one, the report records HEAD, scope and files inspected. Matching these alone cannot establish identical contents. Each agent stops after its own report. The caller combines the reports and handles remediation separately. The skill does not edit the project, post comments or repeat the review.

**Upgrading from Diff-Loop** — Install `diff-review`, update instructions and automation that call `diff-loop`, and remove rules requiring subagent reviews, automatic repairs or repeated reviews. The old name has no alias. Tools that relied on the custom digest of uncommitted changes must now use a shared snapshot identifier. Installing the new package leaves previous installations and issue records untouched.

#### Optional review before delivery

The rule below names the `diff-review` skill directly. Each agent uses its own method to load it. Install the skill where your agent can find it and add the rule to the instructions it reads before starting work.

Choose **one** instruction file supported by your agent.

- **One project** — Install Diff-Review in the project and add the rule to the project instruction file your agent reads from the repository root.
- **All projects** — Install it for your user with `npx skills add yuzio-ai/skills --skill diff-review -g` and add the rule to your agent's user-level instruction file.

If your agent uses an override file, add the block there instead. Start a new session to load the rule. For example, a feature, its tests, and its documentation are reviewed together.

```markdown
## Review Before Delivery

- If a task calls for a review before delivery, preserve its baseline before editing. Once the whole change is ready, use `diff-review` once on that change.
- The current agent performs the full read-only review. Do not delegate or consult other reviews. Identify the baseline, reviewed version and scope.
- Return this agent's findings, verification gaps and verdict, then stop. Leave consolidation and remediation to the caller.
```

### Diff-Synthesis

Paste reports, refer to earlier messages or provide file paths. You can mix Diff-Review reports with other tools’ findings. Diff-Review is optional. Use each example separately.

```text
$diff-synthesis 汇总上面几份审查报告。
```

```text
$diff-synthesis 以提交 <commit> 为目标，核实 codex-review.md 和 claude-review.md 中的问题。
```

[Diff-Synthesis](diff-synthesis/SKILL.md) groups findings by root cause, preserves attribution and reassesses severity against the target. It distinguishes confirmed, excluded, resolved and unverified issues. Each target has its own verdict and counts. Confirmed issues yield `FAIL`. With none confirmed, uncertainty about versions, coverage or critical evidence yields `INCONCLUSIVE`. Sufficient evidence with no confirmed issues yields `PASS`. If you specify no target and the reports have no verifiable common target, the overall verdict is `INCONCLUSIVE`. The current agent works independently in read-only mode, returns the report only in chat and does not launch reviews or repairs.

<a id="retired"></a>

## Retired skills and alternatives

On 2026-12-17 we retired four skills and moved their source and tests to the [archive](retired/README.md). Maintenance has ended. Choose an alternative by task. None provides an automatic upgrade or imports previous records.

| Retired skill | What to use now | What ended |
|---|---|---|
| [Cohestra](retired/cohestra/SKILL.retired.md) | [Exp-Dive](#exp-dive) for requirements and design discussions, [Diff-Review](#diff-review) for read-only change reviews | Persistent stages, handoffs and acceptance tracking |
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
