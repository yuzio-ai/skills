# YUZIO Skills

[English](README.md) · **中文**

按任务选择技能。每个现役技能都可独立安装和使用。旧流程的变化见[退役技能与替代方案](#retired)。

## 现役技能

```mermaid
---
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 24
    padding: 8
---
flowchart TB
    G{"这次要做什么？"}
    G --> P["诊断与优化性能<br/>Perf-Opt"]
    G --> L["审视架构与精简设计<br/>Arch-Lens"]
    G --> E["探索想法与推敲方案<br/>Exp-Dive"]
    G --> D["审查与修复本次变更<br/>Diff-Loop"]
    class E human
    class P,L,D automatic
    classDef human fill:#fff1db,stroke:#bf8424,color:#603f0b
    classDef automatic fill:#e8f1ff,stroke:#547fb8,color:#193d6a
```

| Skill | 用途 | 入口 | 版本与协议 |
|---|---|---|---|
| perf-opt | 定位性能瓶颈，隔离验证收益，获授权后实施优化 | [SKILL.md](perf-opt/SKILL.md) | [release.json](perf-opt/release.json) |
| arch-lens | 审视软件架构，定位不必要的复杂度，设计精简方案并按授权实施 | [SKILL.md](arch-lens/SKILL.md) | [release.json](arch-lens/release.json) |
| exp-dive | 通过多轮讨论探索方向、检验假设、权衡方案并共同决策 | [SKILL.md](exp-dive/SKILL.md) | [release.json](exp-dive/release.json) |
| diff-loop | 多智能体交叉审查本次变更，修复缺陷、更新过期内容并验证复审 | [SKILL.md](diff-loop/SKILL.md) | [release.json](diff-loop/release.json) |

Diff-Loop 需要至少两名独立的通用子智能体。

## 安装

在目标项目根目录执行所需技能的安装命令：

```sh
npx skills add yuzio-ai/skills --skill perf-opt
npx skills add yuzio-ai/skills --skill arch-lens
npx skills add yuzio-ai/skills --skill exp-dive
npx skills add yuzio-ai/skills --skill diff-loop
```

默认项目级安装；用户级加 `-g`，指定工具加 `-a <tool-a> <tool-b>`。本地未发布内容可使用源仓库绝对路径。也可把完整技能目录复制到宿主支持的位置，包含包内引用、模板、脚本及隐藏文件。安装不自动初始化业务项目。

安装后请核对宿主实际加载的目录及其 `release.json`，尤其是在项目和用户目录都有同名副本时。

## 调用

快速定位：[Perf-Opt](#perf-opt) · [Arch-Lens](#arch-lens) · [Exp-Dive](#exp-dive) · [Diff-Loop](#diff-loop)。

安装后，在智能体对话中输入 `$技能名`，按技能说明选择适用的入口，再按需补充项目、对象、目标和约束。下文示例都是**对话输入**。`<…>` 替换为实际内容，其他宿主使用各自的技能调用方式。

Perf-Opt、Arch-Lens 和 Diff-Loop 默认使用当前项目。Exp-Dive 无需指定项目。四个技能默认在对话中交付，无需项目存储目录。提交、推送和发布需要另行授权。

### Perf-Opt

单独发送 `$perf-opt` 即可诊断当前项目，无需事先指出瓶颈。也可以限定场景，或明确要求实施。以下示例分别使用。

```text
$perf-opt
```

```text
$perf-opt 重点检查 App 启动和首页滚动性能。
```

```text
$perf-opt 访客体验和工程运行效率都要优化，直接实施并验证。
```

默认不修改项目，确认诊断或方案本身也不授权改代码。Perf-Opt 优先使用项目现有工具，分别报告局部和全程收益，并标明假设、实测及已验证的改善。涉及架构精简时也可使用 Arch-Lens。

详细规则：[Perf-Opt](perf-opt/SKILL.md)。

### Arch-Lens

单独发送 `$arch-lens` 即可审视当前项目，从实际需求和业务路径判断哪些复杂度值得消除、哪些设计应保留。无需先找到问题。

```text
$arch-lens
```

也可以指定范围，只要设计方案。

```text
$arch-lens 重点检查数据持久化和状态管理，给出完整的精简重构方案，先不要改代码。
```

诊断和设计默认只读。确认方案后，如需改代码，请明确要求实施。

```text
$arch-lens 实施刚才确认的精简方案，验证原有功能和受影响路径的性能。
```

Arch-Lens 按维护成本和风险比较设计，区分预期收益与实测结果。需要专门量化性能收益时可使用 Perf-Opt。详见 [Arch-Lens 使用规则](arch-lens/SKILL.md)。

### Exp-Dive

用 `$exp-dive` 一起探索想法或推敲提案。单独调用时接着当前话题讨论，也可以直接说明想做的决定。无需项目或其他技能。

在支持自动调用的宿主中，也可以直接说想一起探索哪些方向。普通知识问答、直接开发请求和仅讨论 Exp-Dive 本身的对话不在适用范围内。

```text
$exp-dive 收藏了很多文章却很少回看。一起想想原因，值得做推荐功能吗？
```

```text
$exp-dive 挑战一下刚才的方案，找出最容易出错的假设，再一起定下首版范围和验收条件。
```

方向讨论可以止于一个决定。准备开发时，Exp-Dive 会整理可实施方案，正式定案前请你整体确认。默认只在对话中交付，明确要求时才保存到 `TASK.md` 等指定资料。确认或保存方案不会启动实施。详见 [Exp-Dive 使用规则](exp-dive/SKILL.md)。

### Diff-Loop

完成一项变更后单独发送 `$diff-loop`。也可以在任务中预先指定，先保留修改前的基线，等实现完成后再审查。默认修复本次变更的问题，沿受影响的调用链检查并同步相关文档。以下示例分别使用。

```text
$diff-loop
```

```text
实现设置页搜索，完成后执行 $diff-loop。
```

```text
$diff-loop 只审查最近一次提交及受影响的调用链，不修改文件。
```

需要至少两名独立的通用子智能体，可分批执行，无需配置专用角色。所有确认的问题，包括低影响缺陷，都要经过独立复核。若无关旧问题阻碍必要验证，报告阻塞，不扩大修复范围。隔离修复回写前会核对并行改动，保持 Git 暂存区和提交历史不变。Diff-Loop 在对话中处理单次变更，不维护任务队列或持久化交接记录。详见 [Diff-Loop 使用规则](diff-loop/SKILL.md)。

#### 启用交付前自动审查（可选）

下方规则直接使用技能名 `diff-loop`，由各工具按自身支持的方式加载。请先确认工具能找到该技能，再将规则加入它在任务开始前读取的指令文件。

使用 Codex 时，请按以下两种方式之一安装技能并配置 [指令文件](https://developers.openai.com/codex/guides/agents-md/)。

- **单个项目** — 在项目中安装 Diff-Loop，将规则加入仓库根目录的 `AGENTS.md`。
- **所有项目** — 运行 `npx skills add yuzio-ai/skills --skill diff-loop -g` 安装到用户目录，将规则加入 `~/.codex/AGENTS.md`。若已设置 `CODEX_HOME`，则使用 `$CODEX_HOME/AGENTS.md`。

若所选目录已有非空的 `AGENTS.override.md`，请将规则加入该文件。新建 Codex 会话以加载规则。例如，一项功能及配套测试、文档合并交付时只启动一次审查循环，修复后可在同一循环内多轮复审。

```markdown
## Review Before Delivery

- For any task that changes a deliverable, the primary agent must load the `diff-loop` skill using the host’s supported method and follow its instructions to preserve the baseline before the first edit. After integrating all requested changes, start a single review cycle with that skill before delivery.
- Review each phase separately only if the user explicitly requests a separate delivery for each phase. Internal task breakdowns, implementation steps, parallel subtasks, conversation turns, and progress updates do not trigger separate cycles.
- Keep all changes made before delivery, including review fixes, in the same cycle. Repeat verification and review as required by the skill. Treat further changes after delivery as a new delivery.
- Report the engineering work as complete only when the final changes meet the skill’s completion criteria and receive a `PASS` verdict. If blocked, explain why. Never silently skip the review or substitute self-review for independent review.
- Discussion or analysis alone requires no review cycle. If the user asks only for a review of existing changes, use the `diff-loop` skill in read-only mode and report the actual verdict.
```

<a id="retired"></a>

## 退役技能与替代方案

2026 年 12 月 17 日，以下四个技能停止维护，源码与测试统一移入[退役归档](retired/README.md)。可按原来的用途选择替代方式。现役技能不会自动接管旧流程或导入历史记录。

| 退役技能 | 现在怎么做 | 停止维护的能力 |
|---|---|---|
| [Cohestra](retired/cohestra/SKILL.retired.md) | 用 [Exp-Dive](#exp-dive) 讨论需求和方案，用 [Diff-Loop](#diff-loop) 审查和修复变更 | 持久化阶段记录、交接和验收跟踪 |
| [Cadra](retired/cadra/SKILL.retired.md) | 无直接接替者。按任务分别安排和执行 | 批量调度、检查点和 Run 恢复 |
| [Relatra](retired/relatra/SKILL.retired.md) | 无直接接替者。可按需汇总指定的提交和任务记录 | 周期报告、账本复用和资源统计 |
| [Vistra](retired/vistra/SKILL.retired.md) | 无直接接替者。沿用项目设计规范和视觉工具 | 统一的视觉探索、候选比较和设计交接流程 |

已有安装和本机 `.yuzio/` 资料保持原样。请保留需要的历史记录，并检查仍在调用旧技能的提示词和自动化。Arch-Lens 和 Perf-Opt 分别用于架构审视和性能优化，可独立使用。

## 维护与检查

全仓测试推荐使用 Python 3.12。在仓库根目录执行以下命令。

```sh
python3 -B -m unittest discover -s tests -p 'test_*.py'
```

测试布局、单技能命令与验收场景见 [测试说明](tests/README.md)。检查覆盖包元数据、文档链接、隔离副本资源完整性及离线回归；实际安装器行为、智能体执行和视觉验收单独验证。

版本与协议在各包 `release.json` 维护，更新条件、兼容性和提交前检查见 [维护与版本规则](AGENTS.md#版本管理)。保持中英文 README 同步。提交、推送和发布标签需明确授权。许可证：[MIT](LICENSE)。
