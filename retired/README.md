# Retired skills · 退役技能

Retired on 2026-12-17. These sources and tests are for historical reference. See [alternatives](../README.md#retired) for the currently supported workflows.

以下四个技能于 2026 年 12 月 17 日停止维护。请按[原用途选择替代方式](../README.zh-CN.md#retired)。归档保留了旧指令、模板和脚本，旧文档中的安装与调用示例仅供查阅。

| Skill | 归档版本与协议 | 历史场景 | 可替代的用途 | 未接替的能力 |
|---|---|---|---|---|
| [Cohestra](cohestra/SKILL.retired.md) | [release.json](cohestra/release.json) | [工程阶段与验收](tests/cohestra/scenarios.md) | [Exp-Dive](../exp-dive/SKILL.md) 讨论需求和方案，[Diff-Review](../diff-review/SKILL.md) 只读审查变更 | 持久化阶段记录、交接和验收跟踪 |
| [Cadra](cadra/SKILL.retired.md) | [release.json](cadra/release.json) | [任务编排与恢复](tests/cadra/scenarios.md) | 无直接接替者。按任务分别安排和执行 | 批量调度、检查点和 Run 恢复 |
| [Relatra](relatra/SKILL.retired.md) | [release.json](relatra/release.json) | [周期报告与账本](tests/relatra/scenarios.md) | 无直接接替者。按需汇总提交和任务记录 | 周期报告、账本复用和资源统计 |
| [Vistra](vistra/SKILL.retired.md) | [release.json](vistra/release.json) | [视觉探索与交接](tests/vistra/scenarios.md) | 无直接接替者。沿用项目设计规范和视觉工具 | 视觉探索、候选比较和设计交接流程 |

归档入口更名为 `SKILL.retired.md`，避免被识别为可安装技能。包版本按路径变更递增，协议保持原编号。Cohestra 和 Cadra 的容器忽略规则以 `.gitignore.template` 保存，避免模板把归档文件本身排除在 Git 之外。归档不迁移任务、账本或设计资料。需核对退役前的文件时，可查阅[归档前的仓库版本](https://github.com/yuzio-ai/skills/tree/a20ccb039850c8ebc2d8d47076b74355820ce146)。

## 历史验证

[离线回归与记录](tests/README.md)保留历史测试、夹具和实测报告。仓库[统一测试命令](../tests/README.md)仍会执行离线回归。历史实测结论只适用于对应版本和环境。

[Cadra 切换工具](tools/cutover_cadra_010.py)仅对应历史 0.10 环境，不用于本次归档。
