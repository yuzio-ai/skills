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
    G --> D["只读审查本次变更<br/>Diff-Review"]
    G --> S["汇总并核实多份审查报告<br/>Diff-Synthesis"]
    class E human
    class P,L,D,S automatic
    classDef human fill:#fff1db,stroke:#bf8424,color:#603f0b
    classDef automatic fill:#e8f1ff,stroke:#547fb8,color:#193d6a
```

| Skill | 用途 | 入口 | 版本与协议 |
|---|---|---|---|
| perf-opt | 定位性能瓶颈，隔离验证收益，获授权后实施优化 | [SKILL.md](perf-opt/SKILL.md) | [release.json](perf-opt/release.json) |
| arch-lens | 审视软件架构，定位不必要的复杂度，设计精简方案并按授权实施 | [SKILL.md](arch-lens/SKILL.md) | [release.json](arch-lens/release.json) |
| exp-dive | 通过多轮讨论探索方向、检验假设、权衡方案并共同决策 | [SKILL.md](exp-dive/SKILL.md) | [release.json](exp-dive/release.json) |
| diff-review | 由当前智能体只读审查一项变更，报告缺陷、需求遗漏和验证缺口 | [SKILL.md](diff-review/SKILL.md) | [release.json](diff-review/release.json) |
| diff-synthesis | 按根因合并多份代码审查报告，核实分歧并给出综合结论 | [SKILL.md](diff-synthesis/SKILL.md) | [release.json](diff-synthesis/release.json) |

## 安装

在目标项目根目录执行所需技能的安装命令：

```sh
npx skills add yuzio-ai/skills --skill perf-opt
npx skills add yuzio-ai/skills --skill arch-lens
npx skills add yuzio-ai/skills --skill exp-dive
npx skills add yuzio-ai/skills --skill diff-review
npx skills add yuzio-ai/skills --skill diff-synthesis
```

默认项目级安装；用户级加 `-g`，指定工具加 `-a <tool-a> <tool-b>`。本地未发布内容可使用源仓库绝对路径。也可把完整技能目录复制到宿主支持的位置，包含包内引用、模板、脚本及隐藏文件。安装不自动初始化业务项目。

安装后请核对宿主实际加载的目录及其 `release.json`，尤其是在项目和用户目录都有同名副本时。

## 调用

快速定位：[Perf-Opt](#perf-opt) · [Arch-Lens](#arch-lens) · [Exp-Dive](#exp-dive) · [Diff-Review](#diff-review) · [Diff-Synthesis](#diff-synthesis)。

安装后，在智能体对话中输入 `$技能名`，按技能说明选择适用的入口，再按需补充项目、对象、目标和约束。下文示例都是**对话输入**。`<…>` 替换为实际内容，其他宿主使用各自的技能调用方式。

Perf-Opt、Arch-Lens 和 Diff-Review 默认使用当前项目。Exp-Dive 和 Diff-Synthesis 无需指定项目即可开始。Diff-Synthesis 根据报告和用户指定的目标核实问题，证据不足时说明限制。所有技能均可在对话中交付，无需项目存储目录。提交、推送和发布需要另行授权。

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

### Diff-Review

`$diff-review` 默认检查全部未提交变更，也可指定暂存内容、提交、分支或 PR。当前智能体独立审查完整目标，检查调用链、测试和文档，不启动子智能体。以下示例分别使用。

```text
$diff-review
```

```text
$diff-review 审查当前分支相对 main 的变更。
```

```text
$diff-review 审查 PR #42，重点核对导出权限和错误处理。
```

报告先列出可定位的问题及其触发条件、影响和依据，再说明来源、版本、范围、验证和缺口。无确认项但缺少关键证据时给出 `INCONCLUSIVE`。有确认项时给出 `FAIL`。仅当覆盖和证据充分且无确认项时给出 `PASS`。详见 [Diff-Review 使用规则](diff-review/SKILL.md)。

**多工具协作**　让每个编程智能体分别审查同一基线和目标版本，提供相同需求。未提交变更需要跨工具核对时，由调用方固定并共享快照和可核实的标识。没有可核实的标识时，报告记录 HEAD、范围和实际检查的文件，不能据此认定内容相同。各自报告后停止，由调用方集中汇总和处理。技能不修改项目、不发布评论、不自动复审。

**从 Diff-Loop 升级**　安装 `diff-review`，将旧指令和自动化中的 `diff-loop` 改为新名称，移除要求子智能体交叉审查、自动修复或循环复审的规则。旧名称没有别名。新版不再生成未提交变更的自定义摘要，依赖该字段的工具需改用共享快照标识。新包不会卸载旧副本或迁移问题记录。

#### 约定交付前审查（可选）

下方规则直接使用技能名 `diff-review`，由各工具按自身支持的方式加载。请先确认工具能找到该技能，再将规则加入它在任务开始前读取的指令文件。

请按你的智能体支持的方式选择 **一个** 指令文件。

- **单个项目** — 在项目中安装 Diff-Review，将规则加入智能体从仓库根目录读取的项目指令文件。
- **所有项目** — 运行 `npx skills add yuzio-ai/skills --skill diff-review -g` 安装到用户目录，将规则加入智能体的用户级指令文件。

若智能体使用覆盖文件，请将规则加入该文件。新建会话以加载规则。例如，一项功能及配套测试、文档合并交付时只审查一次。

```markdown
## Review Before Delivery

- If a task calls for a review before delivery, preserve its baseline before editing. Once the whole change is ready, use `diff-review` once on that change.
- The current agent performs the full read-only review. Do not delegate or consult other reviews. Identify the baseline, reviewed version and scope.
- Return this agent's findings, verification gaps and verdict, then stop. Leave consolidation and remediation to the caller.
```

### Diff-Synthesis

将报告直接粘贴到对话中，引用上文或提供文件路径。可混用 Diff-Review 与其他工具的报告，无需安装 Diff-Review。以下示例分别使用。

```text
$diff-synthesis 汇总上面几份审查报告。
```

```text
$diff-synthesis 以提交 <commit> 为目标，核实 codex-review.md 和 claude-review.md 中的问题。
```

[Diff-Synthesis](diff-synthesis/SKILL.md) 按根因合并发现，保留来源，根据目标版本的证据重新定级。报告区分已确认、已排除、已解决和待验证的问题。每个目标单独裁决和统计。存在确认项时给出 `FAIL`。无确认项但版本、覆盖或关键证据不足时给出 `INCONCLUSIVE`。证据充分且无确认项时给出 `PASS`。未指定目标且无法确定共同目标时，整体为 `INCONCLUSIVE`。当前智能体独立只读汇总，只在对话中返回报告，不发起审查或整改。

<a id="retired"></a>

## 退役技能与替代方案

2026 年 12 月 17 日，以下四个技能停止维护，源码与测试统一移入[退役归档](retired/README.md)。可按原来的用途选择替代方式。现役技能不会自动接管旧流程或导入历史记录。

| 退役技能 | 现在怎么做 | 停止维护的能力 |
|---|---|---|
| [Cohestra](retired/cohestra/SKILL.retired.md) | 用 [Exp-Dive](#exp-dive) 讨论需求和方案，用 [Diff-Review](#diff-review) 只读审查变更 | 持久化阶段记录、交接和验收跟踪 |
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
