# YUZIO Skills

**English** · [中文](README.zh-CN.md)

Reusable agent skills maintained in one repository. Each skill directory is a complete installation unit; repository tests and maintenance documents are not runtime dependencies.

## Skills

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
    G --> C["One engineering task<br/>Cohestra"]
    G --> A["Several tasks to execute<br/>Cadra + Cohestra"]
    G --> V["Static visual work<br/>Vistra"]
    G --> R["Outcomes and usage<br/>Relatra"]
    G --> P["Performance optimization<br/>Perf-Opt"]
    G --> L["Architecture and simplification<br/>Arch-Lens"]
    G --> E["Explore ideas and test assumptions<br/>Exp-Dive"]
    G --> D["Review and repair a change<br/>Diff-Loop"]
    class V,E human
    class C,A,P,L,D automatic
    class R result
    classDef human fill:#fff1db,stroke:#bf8424,color:#603f0b
    classDef automatic fill:#e8f1ff,stroke:#547fb8,color:#193d6a
    classDef result fill:#e8f5ed,stroke:#57916c,color:#224c31
```

| Skill | Purpose | Entry | Version and protocol |
|---|---|---|---|
| cohestra | Runs engineering stages, single-task closeout, drift checks and read-only reports | [SKILL.md](cohestra/SKILL.md) | [release.json](cohestra/release.json) |
| cadra | Prepares tasks, calls Cohestra in fixed groups of up to two tasks, and manages execution state and recovery | [SKILL.md](cadra/SKILL.md) | [release.json](cadra/release.json) |
| relatra | Reports agent outcomes, outstanding work and observed usage across selected projects | [SKILL.md](relatra/SKILL.md) | [release.json](relatra/release.json) |
| vistra | Reviews, explores, compares and hands off static mobile, desktop and brand visuals | [SKILL.md](vistra/SKILL.md) | [release.json](vistra/release.json) |
| perf-opt | Finds bottlenecks, isolates performance gains and implements authorized optimizations | [SKILL.md](perf-opt/SKILL.md) | [release.json](perf-opt/release.json) |
| arch-lens | Reviews architecture, identifies avoidable complexity and proposes or implements authorized simplifications | [SKILL.md](arch-lens/SKILL.md) | [release.json](arch-lens/release.json) |
| exp-dive | Explores ideas, challenges assumptions and weighs tradeoffs in conversation | [SKILL.md](exp-dive/SKILL.md) | [release.json](exp-dive/release.json) |
| diff-loop | Reviews one change with multiple agents, fixes defects, updates stale content and verifies the result | [SKILL.md](diff-loop/SKILL.md) | [release.json](diff-loop/release.json) |

Each package owns its execution rules. Cohestra's stage entries execute one stage per call; explicit `closeout` orchestrates one task through review and acceptance. Cadra requires an available Cohestra skill to execute engineering stages. Relatra requires Python 3.9+ and uses only the standard library. Vistra requires host image capabilities to generate or edit images. Diff-Loop requires at least two independent general-purpose subagents.

## Install

Run the installation command for each skill you need from the target project's root:

```sh
npx skills add yuzio-ai/skills --skill cohestra
npx skills add yuzio-ai/skills --skill cadra
npx skills add yuzio-ai/skills --skill relatra
npx skills add yuzio-ai/skills --skill vistra
npx skills add yuzio-ai/skills --skill perf-opt
npx skills add yuzio-ai/skills --skill arch-lens
npx skills add yuzio-ai/skills --skill exp-dive
npx skills add yuzio-ai/skills --skill diff-loop
```

Installation defaults to project scope; add `-g` for user scope or `-a <tool-a> <tool-b>` to select tools. Use the source repository's absolute path for unpublished local content. Alternatively, copy the complete skill directory to a location supported by the host, including references, templates, scripts and hidden files. Installation does not initialize business projects.

See the [installation guide](cohestra/references/installation.md) for installation, updates and troubleshooting. Confirm that the host discovers the entry and check the actual loaded directory and `release.json`; do not assume precedence between project and user copies. Updating a skill does not migrate existing project data. Preserve unsupported old-protocol data and follow the relevant skill rules.

## Invocation

Jump to: [Cohestra](#cohestra) · [Cadra](#cadra) · [Relatra](#relatra) · [Vistra](#vistra) · [Perf-Opt](#perf-opt) · [Arch-Lens](#arch-lens) · [Exp-Dive](#exp-dive) · [Diff-Loop](#diff-loop).

After installation, enter `$skill-name` in the agent chat. Add an entry if applicable, then include the project, target, goal and constraints as needed. The examples below are **chat prompts**. Replace `<…>` with actual values. Other hosts use their own invocation syntax. Examples retain the Chinese labels used in the skill prompts.

Cohestra, Cadra, Perf-Opt, Arch-Lens and Diff-Loop default to the current task's project. Relatra needs a defined project set; Vistra needs a clear design target. Discussing skill rules does not start execution. Skills can be used independently; install only those needed and their actual dependencies. Engineering delivery does not itself authorize commits, pushes or releases.

| Term | Meaning |
|---|---|
| slug | Stable task ID, such as `search-history`; used to select or edit that task |
| Run / run-id | One execution batch and its ID; one Run can contain several tasks |
| handoff | A stage's delivery file, passed to later stages by its actual path |
| candidate | A fixed implementation version for review or acceptance: a commit or reproducible snapshot |

### Cohestra

Advance one engineering task. Start at any stage; **each stage call executes one stage**. If no entry is specified, the skill selects one based on the goal. Explicit `closeout` orchestrates independent review, necessary fixes and final delivery without a Cadra queue. It defaults to full acceptance.

| Entry | Purpose |
|---|---|
| `init` | Initialize or reuse project context without executing a task |
| `need` | Clarify requirements, scope and acceptance criteria |
| `design` | Clarify approach tradeoffs and define the design, implementation plan and validation methods |
| `code` | Implement clear requirements or an established design |
| `review` | Review a fixed candidate and report findings |
| `fix` | Assess and fix review findings |
| `validate` | Gather validation evidence and assess acceptance |
| `closeout` | Orchestrate independent review, necessary fixes, re-review, validation and final delivery for one task |
| `verify` | Check a stage's output against its upstream basis for drift |
| `report` | Read-only overview of project tasks, outstanding work and state anomalies |

`need` and `design` share [clarification rules](cohestra/references/clarification.md): investigate first, ask a few key questions with recommendations and tradeoffs, and preserve confirmed decisions. Unanswered key decisions stop dependent work; low-impact, reversible details may use explicit defaults. Confirming requirements or a design does not itself authorize implementation. Clarification is part of these stages, with no separate `clarify` entry.

Before completing either stage, present the complete requirements/design summary for the user to read and approve as a whole. Individual answers and ordinary delegation do not replace this final approval. Reuse approval of the same unchanged summary, or follow an explicit instruction to waive this final approval; otherwise stop dependent work while it is missing.

```text
$cohestra design
项目：<项目绝对路径>
需求：为搜索增加历史记录，最多保存 20 条，支持单条删除和清空。
```

To continue a task, attach the previous handoff file or task directory. Stage calls announce and minimally initialize missing project context; `report` neither initializes nor writes files. Execution data lives in `.yuzio/cohestra`; necessary formal documents follow project conventions.

After completing work in the original chat, call `$cohestra closeout` to close out that task. In another chat, provide its project and task directory:

```text
$cohestra closeout
项目：<项目绝对路径>
任务目录：<已有任务目录绝对路径>
```

Closeout creates an independent reviewer and reuses the existing stage contracts. It checks documentation and superseded content during review and requires independent re-review after fixes. Add `终点：工程交付` to stop after the final review when the candidate has the required engineering evidence and the user has agreed who will handle any deferred checks. Full acceptance uses `validate`. See [Single-task closeout](cohestra/references/closeout.md).

<details>
<summary>Acceptance, drift checks and evidence boundaries</summary>

`validate` assesses acceptance of a candidate. `verify` only checks a stage's output against its upstream basis; it does not modify implementation, supply acceptance evidence or replace review. These are independent calls; choose the one matching the goal. Cadra does not invoke `verify` automatically:

```text
$cohestra validate
任务目录：<已有任务目录绝对路径>
候选：<固定提交 SHA 或可复核快照>
验收依据：<已确认的需求及验收条件>

$cohestra verify
被核对：<design 交付文件绝对路径>
上游依据：<对应 need 交付文件绝对路径>
```

Identify the original task directory when continuing work. Automatic input handoff does not execute subsequent stages. A stage that reads business code without changing it can still write handoff files; `report` is the query entry that writes nothing. Checks and acceptance apply to a fixed candidate. A passing build does not establish runtime acceptance, and switching stages does not make the same author's review independent.

Review follows applicable risks through actual callers, assembly and lifecycle paths, with evidence for the fixed candidate and necessary unchanged dependencies. Zero findings do not establish complete coverage. Review fills coverage gaps within existing authorization first; if required paths cannot be verified, it reports blocked. Validate checks coverage and re-review evidence for the final candidate. See [Risk coverage](cohestra/references/review-coverage.md). Standalone review defaults to an independent reviewer subagent and stops after its delivery; it does not automatically fix or validate. Other ordinary standalone stages default to one agent; explicit closeout arranges its independent reviewer. A dispatched reviewer does not delegate again. Cadra's worker/reviewer arrangement follows [Orchestration dispatch](cohestra/references/workflow.md#编排派发).

</details>

Full rules: [Cohestra](cohestra/SKILL.md).

### Cadra

Prepare tasks, execute them in fixed groups of up to two tasks and recover interrupted runs. Engineering stages use Cohestra. Before execution, confirm a writable business-project Git working tree and a loaded Cohestra version supporting Cadra's required contract and unattended mode. Cadra does not create a Git repository or run business tasks in this skill source repository. Relevant write entries minimally initialize missing project containers; installing skills and initializing a project are separate actions.

| Entry | Purpose |
|---|---|
| `add` | Create or edit a task's requirements, priority, dependencies and flow |
| `ready` | Check whether goals, scope, acceptance criteria, inputs and dependencies permit execution |
| `list` | Read-only view of tasks, queues and runs |
| `run` | Create a run and execute fixed groups of up to two tasks; defaults to all ready tasks; automatically report after finalization |
| `append` | Atomically append admitted tasks to a running Run |
| `resume` | Continue or finalize an unfinished run; automatically report after finalization |
| `report` | Generate a summary file for a run and register its report link |

Cadra uses protocol `0.12` for writing, admission and execution. Only `list` can query original `0.10` and `0.11` records read-only. Compatible skill package updates reuse the existing data container. A cross-protocol cutover requires closing unfinished Runs in their original environment and archiving old records. See [Version boundaries](cadra/references/compatibility.md).

After `run` or `resume` successfully finalizes and rereads a `completed` Run or a `stopped` Run whose entries have all ended and groups have all closed, it automatically generates a report for that exact Run. The reply gives Run and report paths, result counts and necessary human actions, using saved results without repeating engineering stages or acceptance. Unfinished Runs do not automatically produce reports. A repeated `resume` on an already closed Run stays read-only; use manual `report` for a missing report, a progress report or a different focus. Report failures preserve execution results; if only link registration fails, retain the file and retry registration using its exact path instead of generating another report. Necessary formal project summaries still follow project conventions.

The recommended engineering combination is **Cadra for tasks and runs, with Cohestra for engineering stages**. `add` only records a task, `ready` checks admission, and `run` invokes Cohestra automatically within the task's flow. If requirements or the approach are unsettled, invoke `$cohestra need` / `$cohestra design` separately first, then set Cadra's flow to specify the implementation starting stage and allowed scope.

`add` uses scoped reads for creation, editing and existing-delivery binding. Old protocols are rejected without an upgrade entry. It checks definitions, reachable dependency graphs and Run ownership, then saves and rereads the Task; missing business inputs remain explicit gaps. It loads revision maintenance when editing and identity checks when binding, without preloading execution rules. Dependency completion, candidate suitability, the full execution contract and legal first actions belong to `ready` and subsequent execution checks. Existing context can confirm identity, but cannot waive these admission checks. Independent reads are batched; relevant records are reread before writing. No persistent cache or extra runtime dependency is introduced. See [add](cadra/references/add.md).

Before normal Run closure, [closeout consistency review](cadra/references/closeout.md) checks documentation and replaced content, then performs necessary remediation, independent re-review and validation within inherited permission. Review-only Runs stay read-only; reports only summarize recorded facts.

#### Choose a flow

| Flow | Start | Allowed stages | Use |
|---|---|---|---|
| `code` (default) | code | code, review, fix, validate | Execute planned development, refactoring and cleanup; also use for defects needing investigation |
| `fix` | fix | fix, review, validate | Remediate a known defect with established evidence and expected behavior |
| `review` | review | review, fix, validate | Review a fixed candidate, fix mandatory findings, independently re-review and validate |

A nonempty list containing only these four stages is also supported. Its first item sets the start; the remaining items define allowed scope, not execution order, and the last item does not declare an endpoint. Initial execution and restarts after requirements/flow revisions use that start; continuation and recovery determine the first action from the legal contract and admission rules. Implementation receives independent review; mandatory fixes require fix and re-review, and complete coverage with no mandatory fixes remaining permits validation within the allowed flow. Optional suggestions are deferred by default. Mandatory findings block tasks limited to `[review]` rather than expand their scope.

The `review` preset is stored as `flow: review`, equivalent to `[review, fix, validate]`. Mandatory findings follow review → fix → independent re-review → validate; complete coverage without mandatory findings proceeds directly to validate. Create a reviewer first and a worker only when fix/validate is needed. Review alone does not establish acceptance.

For an explicitly agreed engineering delivery endpoint, use `flow: [code, review, fix]` and record the required engineering evidence and any deferred checks with their owners in the Task Requirement. Cadra reports engineering delivery and acceptance separately and still runs the batch consistency closeout. See [Engineering delivery endpoint](cadra/references/flow.md#工程交付终点).

Prepare need/design outside Cadra with human participation. Existing decisions remain valid; small tasks need no fabricated earlier handoffs. Resolve goals, acceptance, product decisions and necessary design through interactive `$cohestra need` / `$cohestra design` before admission. A return to need/design during execution blocks for human input instead of completing the task.

#### Examples for each flow

These are four independent tasks. Replace paths and candidates; send each call separately.

```text
$cadra add
项目：<项目绝对路径>
任务：搜索历史
需求：按已确认方案增加最多 20 条搜索记录，支持单条删除和清空；不改搜索算法。
输入：<已确认需求、工程方案和必要视觉交付>
验收：重启后保留记录，删除与清空有效，超过 20 条移除最旧记录。
流程：code

$cadra add
项目：<项目绝对路径>
任务：修复空搜索崩溃
需求：按已有定位修复空输入崩溃；提示填写关键词且不发起请求。
输入：<复现记录、日志和已有定位依据>
验收：空输入不崩溃且不发请求，正常关键词仍可搜索。
流程：fix

$cadra add
项目：<项目绝对路径>
任务：审查并修复账单导出
需求：审查固定候选的数据范围、CSV 内容和错误处理；修复范围内的必做问题，经独立复审后验收。
输入：<候选提交 SHA 或可复核快照>、<需求与验收条件>
验收：审查覆盖完整，必做问题闭合，当前候选通过约定验证。
流程：review

$cadra add
项目：<项目绝对路径>
任务：审查账单导出实现
需求：审查固定候选的数据范围、CSV 内容和错误处理；不修改生产代码。
输入：<候选提交 SHA 或可复核快照>、<需求与验收条件>
验收：问题带位置、影响和证据；无问题时说明实际覆盖范围。
流程：[review]
```

#### Execute multiple tasks automatically

```mermaid
---
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 24
    padding: 8
---
flowchart TB
    A["add<br/>Record each task"] --> G{"ready passes?"}
    G -->|"No"| H["Complete inputs and decisions"]
    H --> G
    G -->|"Yes"| R["run<br/>Create one ordered batch"]
    R --> S["Scan the frozen queue<br/>Freeze one or two disjoint tasks"]
    S --> E["Cohestra<br/>Up to two concurrent stages<br/>Stage-local waits and serial verification"]
    E --> F["Finalization<br/>Check final inputs and close the group"]
    F -->|"Evidence invalidated: authorized re-review or revalidation"| E
    F -->|"Group closed"| M{"More queued business tasks?"}
    M -->|"Yes: next group"| S
    M -->|"No"| C["Run closeout consistency review"]
    C -->|"Current closeout passes"| O["Close and read back the Run<br/>Generate the report automatically"]
    class H human
    class R,S,E,F,C automatic
    class O result
    classDef human fill:#fff1db,stroke:#bf8424,color:#603f0b
    classDef automatic fill:#e8f1ff,stroke:#547fb8,color:#193d6a
    classDef result fill:#e8f5ed,stroke:#57916c,color:#224c31
```

The chart shows normal group progression. Further stages remain subject to the task's flow and budget; the per-task stop policy takes precedence. Unknown tool activity or unsafe residual changes leave the group unfinished.

Each `add` returns a slug. Run `ready` for each selected task, then start one `run` after they pass. There is no need to invoke Cohestra stages manually. For one code task and one fix task, send each call separately and wait for its result before proceeding:

```text
$cadra ready
任务：<code 任务的 slug>

$cadra ready
任务：<fix 任务的 slug>

$cadra run
范围：<code 任务的 slug>、<fix 任务的 slug>
```

**What to copy from replies** — these values are illustrative, not completed executions. Use the values actually returned for your task. `YYYYMMDD` is a date placeholder; response wording is not a fixed protocol.

| Reply source | Illustrative returned value | Use it in |
|---|---|---|
| `add` | slug: `search-history` | `ready` task or `run` scope |
| `run` | run-id: `run-YYYYMMDD-01` | `resume` Run if interrupted; optional manual `report` Run |
| Cohestra stage | Absolute path of the returned handoff | Downstream stage input or `add` reference inputs |

Copy task and Run IDs into selection fields; copy the handoff's full path, including its filename, into reference inputs.

You can also use `范围：全部 ready`. Queue admission follows priority from high to low, then slug alphabetical order; the scope list does not set queue order. Group selection scans that frozen queue for disjoint write scopes, so a later task may run alongside the first task before an intervening conflicting task. By default, a blocked or failed task does not stop later tasks. To stop the queue when that task fails or is blocked, set `执行策略：stop_queue_on_failure: true` during `add`.

Dependencies must already be completed for admission. If B depends on A, execute A first, check B with `ready`, then append it to a still-running Run or establish a subsequent batch. An unfinished dependency chain cannot enter one run together. A project can have at most one unfinished run. Use `resume` for interruptions; after a finished run, resolve gaps and explicitly select failed tasks for recovery in a new `run`. The controller creates a worker and independent reviewer with clean context as each task needs them; tasks limited to `[review]` create no worker, and reconciliation without stage calls creates no agents. Prefer reusing each role within its task, never across tasks. Each task executes one stage at a time; up to two stages run concurrently in a fixed group. Waiting releases all file leases without refilling the group. Verification is FIFO after writes stop. A deterministic in-package reducer checks scheduling; there is no daemon. See [Group scheduling](cadra/references/scheduling.md). Missing child-agent or identity-verification capabilities block execution explicitly.

Every successful task, including reconciliation without a new stage call, waits for final candidate checks and group closure before its Run entry becomes `completed`. Input fingerprints compare normalized path names and require explicit absence records. A stop policy blocks further engineering work while allowing an already finished stage to finalize without reacquiring write access. See [Group scheduling](cadra/references/scheduling.md) for the exact conditions.

After preparing additional tasks, append them while the original Run executes:

```text
$cadra append
Run：<running Run 的 run-id>
任务：<已 ready 的 slug 列表>
```

A batch is accepted or rejected as a whole. New tasks are sorted by priority and slug within the appended batch; dependencies must already be complete. Append neither takes ownership nor wakes the executor. Resume interrupted Runs first; closed Runs cannot be reopened.

| During a Run | What to do |
|---|---|
| A new requirement arrives | Use add and ready, then append to the running Run tail without reordering existing tasks |
| You want to stop | Send the executing agent a natural-language stop request, as below; there is no `$cadra stop` entry |

```text
停止当前 Run，并按 Cadra 规则收尾。
保留当前任务的实际执行结果，将后续未执行任务记为 skipped。
```

Finalization preserves actual results, marks the Run `stopped` and records unexecuted tasks as `skipped`, then automatically generates its report. If finalization is interrupted, use `resume` to reconcile it before creating another Run.

`run` rechecks admission when establishing a batch. Execution budgets are at most 2 failure retries per stage, 3 fix rounds for review blocking findings, and 16 stage calls per task per Run. If another call is needed but its budget is exhausted, the task is failed and listed for human action. `resume` does not reset budgets. See [Call contract and budgets](cadra/references/contract.md).

Use `list` to find actual slugs, current states and Runs. If several finished Runs exist and no run ID is supplied, manual `report` does not assume the latest one:

```text
$cadra list
项目：<项目绝对路径>
```

| State | Meaning | What to check next |
|---|---|---|
| Run completed | All entries have ended and the current closeout consistency review passed. Business tasks may still be blocked or failed | Inspect per-task results and human actions |
| Task completed | The configured scope ended | Check flow and acceptance; `[review]` does not establish engineering acceptance |
| Task skipped | Not executed in this Run | Apply original admission and recovery conditions before a new Run |

#### Human decisions and recovery

```mermaid
---
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 24
    padding: 8
---
flowchart TB
    B["Execution needs new requirements or design decisions<br/>blocked: save evidence and open questions"] -->|"Continue others or stop by policy"| H["Human participation in need / design<br/>Supply decisions"]
    H --> D{"Definition<br/>changed?"}
    D -->|"No"| R["Original Run finished<br/>New run: scope + recovery"]
    D -->|"Yes"| A["Original Run finished<br/>add revision → ready → new run"]
    R --> E["Verify recovery conditions<br/>Continue unattended"]
    A --> E
    I["Execution interrupted<br/>Run unfinished"] --> S["resume<br/>Reconcile, continue or finalize"]
    class B,H,D human
    class R,A,E,S automatic
    classDef human fill:#fff1db,stroke:#bf8424,color:#603f0b
    classDef automatic fill:#e8f1ff,stroke:#547fb8,color:#193d6a
    classDef result fill:#e8f5ed,stroke:#57916c,color:#224c31
```

Cadra dispatches code/review/fix/validate in `unattended` mode; it does not dispatch need/design. If execution reveals a requirements or design decision that needs the user, or the next stage points to need/design, save the investigation, options and open questions, mark the task `blocked` and return it for preparation with human participation. Do not switch to interactive mode inside the Run or treat that flow boundary as completion.

| Preparation gap | Example requiring human input | Handling of the current task |
|---|---|---|
| Requirements decision | Existing requirements do not establish whether cross-device sync is in scope | Record the scope choice and its impact; block and return to `need` with human participation |
| Design decision | A major architecture tradeoff exceeds existing authorization and needs user selection or confirmation | Save candidates, recommendation evidence and open decisions; block and return to `design` with human participation |

Cadra records the required human action in the Run. It continues with the next task by default. If that task sets `stop_queue_on_failure: true`, it stops the queue and marks unexecuted tasks skipped. Review the Run's `report` and supply decisions addressing the actual gaps.

<details>
<summary>Recovery commands, task revisions and interrupted Runs</summary>

**A blocked task already has a terminal result in its original Run. Supplying a decision does not automatically rerun it.** Choose recovery based on whether the task definition changes:

- **Decision only, with no definition change**: After the original Run ends, no other unfinished Run exists in the project, and the blocking cause is resolved, explicitly select the slug and create a new Run for recovery. “All ready” cannot replace the recovery scope. This example applies when selecting an existing option without changing scope, flow, dependencies, execution policy or acceptance criteria:

```text
$cadra run
项目：<同一项目绝对路径>
范围：<受阻任务的 slug>
恢复：<同一 slug>
补充：已确认采用 <need/design 交付文件绝对路径> 中的方案 A；原任务范围、流程和验收条件不变，允许按该决定继续执行。
```

- **The decision changes the task definition**: After the original Run ends, edit the original slug with `add` and describe the change, run `ready`, then select that slug in the ordinary `run` scope. Do not put the revised task in the recovery list. Cadra still checks that prior blockers are resolved and selects the starting action under revision rules. Old acceptance does not establish acceptance of changed requirements.

Recovery does not simply skip the blocked stage. Cadra checks handoffs and recovery conditions, then takes a legal next action or retries the blocked stage within the permitted flow. Subsequent execution remains unattended. See [Recovery admission](cadra/references/recovery.md) and [Definition revisions](cadra/references/revision-rules.md).

Before freezing a Run, Cadra checks the current project and task prerequisites. Later stages produce their own outputs. See [Preflight](cadra/references/preflight.md). Run writes require Python and POSIX file locks. Check [Executor ownership](cadra/references/executor.md) before recovery. Takeover requires confirmed stop evidence.

**`resume` handles confirmed execution interruptions**: it checks, continues or finalizes an unfinished Run. It does not rerun entries that already have blocked/failed results or reopen a finished Run:

```text
$cadra resume
Run：<未完成的 run-id>
```

</details>

Complete interactive `$cohestra need` or `$cohestra design` when preparation needs discussion, then use code in Cadra. To continue an existing Cohestra task, provide its original directory and explicitly confirm the binding; its legal next stage must be within the new allowed scope.

To edit a task, use `add` with its existing slug. Tasks belonging to an unfinished Run cannot be edited, even if their individual entries have ended. Changes to requirements, dependencies, flow or execution policy invalidate admission and require `ready` again; title or priority changes alone do not. The slug and Cohestra binding path stay stable; renaming or copying old records is not a recovery method.

A new task with a different goal can reference an existing Cohestra handoff without continuing the original task. Reuse the original task for the same goal. To continue it, the Cadra slug must match the original Cohestra task ID; provide the original directory and explicitly confirm the binding. The legal contract also determines the first action, not the preset alone. Report and repair damaged contracts, indexes or source records; deleting `.yuzio` and initializing again does not recover them.

Task definitions and execution records live in `.yuzio/cadra`. See [Flow](cadra/references/flow.md) and [Task and Ready Gate](cadra/references/task-rules.md) for the full rules.

Full rules: [Cadra](cadra/SKILL.md).

### Relatra

Review personal project outcomes through daily, weekly, monthly, quarterly, yearly or custom date-range reports.

```text
$relatra 周报
项目：<项目绝对路径，可明确列出多个项目>
报告目录：<报告目录绝对路径>
```

Defaults are the previous complete calendar period, Chinese and Asia/Shanghai time, with weeks running Monday through Sunday. Request “this week through now” for the current period, or specify another output language. Ask explicitly for rework, human intervention or waiting analysis when needed.

Reports pair a focused `report.md` with complete readable `details.md`. The main report highlights outcomes, important outstanding work and next steps, puts actions requiring you first, and ends with one line of time and tokens; evidence and detailed statistics stay in the details. Daily reports cover the day's progress, weekly reports group work by goals, and monthly reports cover milestones and gaps. Efficiency diagnosis uses deep mode, with trend tables kept in the details. A single project defaults to `<project>/.yuzio/relatra`; multiple projects need an explicit shared report directory. Historical reports can be corrected while preserving earlier versions.

Requires Python 3.9+ and readable local session logs and supported workflow evidence for the selected projects. Coverage is not guaranteed for cloud records, deleted logs or other machines, and an initial collection is not a complete historical backlog audit. Keep claims pending when evidence is unavailable. Missing time and tokens are not zero, and observations are not converted to fees or human work hours.

<details>
<summary>Custom periods, deep analysis and report corrections</summary>

Request custom periods, deep analysis or historical corrections directly. Send each call separately. For corrections, the skill updates the full ledger and generates a new report version rather than overwriting the old `report.md` or modifying source logs:

```text
$relatra
项目：<项目绝对路径>
周期：<起始日期 YYYY-MM-DD> 至 <结束日期 YYYY-MM-DD>，包含结束当天
要求：深度分析返工、人工介入和等待，保留证据覆盖不足的说明。

$relatra 周报
项目：<与原报告一致的项目集合>
报告目录：<原报告目录绝对路径>
更正对象：<原报告版本目录绝对路径>
更正：<需要拆分、归并或修正的目标及理由和证据>
```

For prior-period comparisons, provide an archived report with matching scope and a comparable period as the baseline. Reusing an old ledger does not automatically establish a comparison baseline. Relatra summarizes evidence without executing source tasks or changing their state. It does not schedule itself, upload logs or send reports automatically.

</details>

Full rules: [Relatra](relatra/SKILL.md).

### Vistra

Review and explore static mobile, desktop and brand visuals. Supply a screenshot, asset, source code or exact candidate, and specify what may change.

| Entry | Purpose |
|---|---|
| `review` | Inspect an existing screen or asset and provide findings and recommendations |
| `explore` | Generate or edit images to explore layouts, colors, logos and other directions |
| `compare` | Compare existing candidates and explain tradeoffs |
| `handoff` | Record the selected candidate and adoption scope, then prepare a design handoff |

```text
$vistra explore
对象：<页面截图或设计素材>
目标：探索 3 个视觉方向，突出主要操作。
约束：保留文案、功能和导航，仅调整布局、层级和配色。
```

Exploration of multiple directions defaults to 3 directions and at most one targeted revision round. You can specify another budget. Image generation and editing require host image capabilities.

With existing candidates in context, “use B” records the choice and starts handoff. Say so explicitly if you only want to record the choice. Handoffs remain drafts when key decisions or assets are missing. Vistra does not modify production code or create HTML or interactive prototypes. Static images do not establish engineering acceptance.

<details>
<summary>Review and comparison examples, configuration and artifact locations</summary>

Review an existing screen, or compare at least two readable candidates. Neither mode requires new images. These calls are independent: review recommendations do not start exploration, and comparison recommendations do not become adopted selections automatically:

```text
$vistra review
对象：<实际页面截图或素材绝对路径>
范围：信息层级、主要操作和规范一致性；只读评审，不生成替代稿。

$vistra compare
候选：<候选 A 的准确路径及版本>、<候选 B 的准确路径及版本>
目标：比较主要操作的突出程度和信息可读性；给出推荐，暂不记录采用。
```

Supply applicable project rules, brand guidance and reference sources. `.yuzio/vistra/profile.yaml` is optional reusable configuration, not a prerequisite. Source code alone supports checks of structure and strategy, not a claim that rendered visual quality passed. Local artifacts default to `.yuzio/vistra/artifacts/<task-id>/`. Formal handoff must include exact candidates, necessary images and resource mappings rather than only temporary image paths.

</details>

Full rules: [Vistra](vistra/SKILL.md).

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

By default, Perf-Opt leaves project files unchanged; approving a diagnosis or plan does not itself authorize edits. It prefers the project's existing tools, separates local and end-to-end gains, and distinguishes hypotheses, measurements and verified improvements. You can take the findings to Cohestra or Cadra, use Arch-Lens for architecture simplification, or use Perf-Opt independently.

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

Diff-Loop needs at least two independent general-purpose subagents. They can work in batches without a custom role. Each confirmed issue, including low-impact defects, requires independent verification. If an unrelated pre-existing issue blocks required checks, Diff-Loop reports the blocker and keeps the original scope. It checks for concurrent edits before applying isolated fixes and leaves the Git index and history untouched. Diff-Loop is a lightweight, zero-storage in-chat loop for one change; use Cohestra closeout or Cadra when you need persistent task records, formal stage handoffs or multi-task queues. See the [Diff-Loop instructions](diff-loop/SKILL.md).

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

### Combined usage

```mermaid
---
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 24
    padding: 8
---
flowchart TB
    N["Cohestra need / design<br/>Clarify requirements and approach"] --> V["Vistra explore / compare<br/>Create and compare candidates"]
    V --> H["Human selection<br/>Or explicitly authorized selection"]
    H --> F["Vistra handoff<br/>Selected design and assets"]
    A["Cadra<br/>add → ready → run"] --> C["Cohestra<br/>Engineering stages and acceptance"]
    F --> D["Cohestra design<br/>Confirm engineering approach"]
    D --> A
    N -->|"Existing inputs are sufficient"| A
    C -.-> R["Relatra<br/>Review existing evidence on request"]
    class N,V,H,F,D human
    class A,C automatic
    class R result
    classDef human fill:#fff1db,stroke:#bf8424,color:#603f0b
    classDef automatic fill:#e8f1ff,stroke:#547fb8,color:#193d6a
    classDef result fill:#e8f5ed,stroke:#57916c,color:#224c31
```

Use Cohestra directly for one engineering task. For multiple requirements, prepare tasks with Cadra and dispatch Cohestra in fixed groups of up to two tasks. Cadra flows contain only Cohestra engineering stages; Vistra is not a flow stage. Engineering stages may use specialist visual capabilities as needed, but this does not bypass required decisions.

For new visual directions, the recommended sequence is **Vistra explore/compare → human selection of an exact candidate → Vistra handoff → Cohestra design → Cadra add → ready → run**. The visual handoff is an engineering input; settle necessary engineering design with the user outside Cadra first. You can `add` a draft earlier, but unresolved visual directions or key assets prevent `ready`. Tasks that need no visual exploration can be prepared directly with Cadra.

Visual exploration usually needs human selection or feedback. Vistra also supports explicitly authorized selection on the user's behalf, so human selection is not mandatory for every call. Without that authorization, Cadra cannot decide the visual direction itself. Missing decisions or permissions during unattended execution must be recorded as blockers. Relatra then summarizes actual outcomes and outstanding work.

For status reporting, `cohestra report` shows project tasks, `cadra report` generates a run summary, and `relatra` produces a period report of outcomes and observed usage.

#### Complete example with human visual decisions

For a search-history feature: Cohestra clarifies requirements → Vistra explores and hands off the visual design → Cadra dispatches Cohestra for implementation and validation → Relatra reviews the outcomes.

Steps 1–3 prepare requirements and settle visual choices; step 4 records the engineering task; step 5 lets Cadra dispatch Cohestra automatically; step 6 reviews outcomes. A single `run` does not automatically settle all visual decisions. Send the calls below in the same target project, waiting for each result before proceeding. Replace paths, candidate versions, slugs and run IDs with actual returned values. This example requires Cohestra, Vistra, Cadra and Relatra; the project must be a Git working tree with image capabilities and the required validation environment available.

<details>
<summary>Complete six-step example with copyable prompts</summary>

1. Clarify requirements and resolve product decisions that affect implementation.

   ```text
   $cohestra need
   项目：<项目绝对路径>
   需求：为现有搜索页增加历史记录，最多 20 条，支持单条删除和清空，重启后仍保留。
   范围：不改搜索算法和其他页面；明确交互规则与验收条件。
   ```

2. Use the requirements handoff and existing screen to explore visual directions.

   ```text
   $vistra explore
   项目：<同一项目绝对路径>
   依据：<need 返回的需求交付文件绝对路径>
   对象：<现有搜索页截图或源码路径>
   目标：探索 3 个搜索历史区域的视觉方向。
   约束：沿用品牌、文案和导航，不增加需求以外的功能。
   ```

3. Inspect the candidates, choose one and request a formal handoff. Resolve missing key decisions or assets before proceeding.

   ```text
   $vistra handoff
   项目：<同一项目绝对路径>
   选择：<已查看并确定采用的候选及准确版本>
   要求：保存正式交接，明确采用范围、组件映射和未决项，供后续工程设计使用。
   ```

4. Complete engineering design and required decisions for the same task, then register its Cadra definition. Reuse its Cohestra slug, provide the original directory and confirm the binding; verify that code is the legal next stage. Send the two calls separately.

   ```text
   $cohestra design
   任务目录：<第 1 步的 Cohestra 任务目录绝对路径>
   输入：<need 交付>、<Vistra 正式交接>
   要求：确认工程方案、验收方法和实施授权，交付后停止。

   $cadra add
   项目：<同一项目绝对路径>
   任务：<第 1 步返回的 Cohestra 任务 slug>
   需求：沿用第 1 步已确认的搜索历史需求，按已选视觉方案实施；不改搜索算法和其他页面。
   原任务目录：<第 1 步的 Cohestra 任务目录绝对路径>
   绑定确认：确认这是同一目标，接续上述任务，沿用已有需求和授权。
   输入：<需求交付文件绝对路径>、<design 交付文件绝对路径>、<Vistra 正式交接文件绝对路径>
   验收：最多 20 条，单条删除与清空有效，重启后保留；按需求交付中的完整验收条件验证。
   流程：code
   ```

5. Send `ready` and `run` separately. Start `run` only after admission passes. Cadra invokes Cohestra implementation, independent review, fixes and validation as actual results require, then automatically generates a report after finalization. Use `resume` first if the run is interrupted.

   ```text
   $cadra ready
   任务：<add 返回的 slug>

   $cadra run
   范围：<同一 slug>
   ```

6. Review actual outcomes for the current week through now. Relatra does not automatically collect the Vistra directory. Supply its handoff reference for inspection and verify delivery through readable session or tool evidence; a path alone does not guarantee inclusion in statistics. Keep unsupported claims pending and incomplete work or outstanding acceptance visible.

   ```text
   $relatra 周报
   项目：<同一项目绝对路径>
   周期：本周截至现在
   补充证据：<Vistra 正式交接文件绝对路径>
   关注：搜索历史功能的实际交付、验收状态、遗留问题和可观测资源。
   ```

</details>

| Details | Entry |
|---|---|
| Cohestra stages, handoffs and contract | [Common flow](cohestra/references/workflow.md) |
| Cadra preparation, execution and recovery | [Common flow](cadra/references/workflow.md) |
| Relatra data calls and metrics | [Data and invocation](relatra/references/data.md) · [Metrics](relatra/references/metrics.md) |
| Vistra modes, project rules and configuration | [Modes](vistra/references/modes) · [Project adaptation](vistra/references/project-adapter.md) |
| Perf-Opt diagnosis and verification | [Perf-Opt](perf-opt/SKILL.md) |
| Arch-Lens architecture review and simplification | [Arch-Lens](arch-lens/SKILL.md) |
| Diff-Loop review criteria and issue states | [Review standard](diff-loop/references/review.md) |

## Local execution data and project documents

`.yuzio/` stores execution data local to the current workspace and is excluded by `/.yuzio/` in the root `.gitignore`. Ignored data is neither disposable nor automatically backed up. Formal conclusions and attachments that need to be shared belong in project documentation and must remain readable without local execution data.

Perf-Opt, Arch-Lens, Exp-Dive and Diff-Loop report in chat by default and need no project storage directory. Storage rules for the other packages: [Cohestra](cohestra/references/storage.md) · [Cadra](cadra/references/storage.md) · [Relatra](relatra/references/storage.md) · [Vistra](vistra/references/storage.md).

## Maintenance and checks

For the full repository test suite, we recommend Python 3.12. Run the following command from the repository root.

```sh
python3 -B -m unittest discover -s tests -p 'test_*.py'
```

See the [test guide](tests/README.md) for test layout, per-skill commands and acceptance scenarios. Checks cover package metadata, document links, resource integrity in isolated copies and offline regressions. Actual installer behavior, agent execution and visual acceptance are validated separately.

Versions and protocols are maintained in each package's `release.json`. See the [maintenance and versioning rules](AGENTS.md#版本管理) for bump criteria, compatibility and pre-commit checks. Keep both README languages in sync. Commits, pushes and release tags require explicit authorization. License: [MIT](LICENSE).
