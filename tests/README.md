# 测试与场景清单

本目录保留现役技能的自动化测试与行为场景。退役技能的用例、旧模型与冻结报告见[历史回归清单](../retired/tests/README.md)。一次性审查与发布验证记录见 [output/](../output/)。

## 目录

```text
tests/
├── arch-lens/  # 包检查和架构审视行为场景
├── diff-review/  # Diff-Review 包检查、单智能体只读审查场景
├── diff-synthesis/  # 多份报告的归属、去重与裁决场景
├── exp-dive/   # 独立包检查和多轮讨论场景
├── perf-opt/   # 包检查和性能诊断行为场景
├── test_retired.py  # 退役目录、文档与旧版离线回归入口
└── shared/     # 通用包检查工具、版本检查、存储与路径测试和场景
```

## 自动化检查

全仓测试推荐使用 Python 3.12。Python 3.9 不支持 Cadra 使用的 `zip(strict=True)`，会导致相关测试失败。此建议仅用于仓库验证，Arch-Lens、Diff-Review、Diff-Synthesis、Exp-Dive 和 Perf-Opt 本身不依赖 Python。

确认 `python3 --version` 后，在仓库根目录执行以下命令。

```sh
python3 -B -m unittest discover -s tests -p 'test_*.py'
```

单独运行一个 skill 的测试时，指定对应目录并保留 `-t tests`，例如：

```sh
python3 -B -m unittest discover -s tests/diff-review -t tests -p 'test_*.py'
```

统一入口已包含 [退役归档](../retired/README.md)的离线回归及各技能包的元数据、链接与隔离副本资源检查。单技能命令也包含对应包检查。

各子目录的 `__init__.py` 用于递归发现和包内导入；新增测试放在对应目录并沿用 `test_*.py` 命名。

| 文件 | 检查范围 |
|---|---|
| [Arch-Lens](arch-lens/test_package.py)、[Perf-Opt](perf-opt/test_package.py) | 独立包结构、元数据与资源完整性 |
| [Diff-Review](diff-review/test_package.py) | 独立包、更名与版本历史、优先级、结论及文本卫生 |
| [Diff-Synthesis](diff-synthesis/test_package.py) | 独立包、双语入口、裁决协议及与 Diff-Review 的兼容性 |
| [Exp-Dive](exp-dive/test_package.py) | 独立包、版本历史与协议版本 |
| [退役回归](test_retired.py) | 归档隔离、双语说明及旧技能离线测试 |
| [package_checks.py](shared/package_checks.py)、[test_package_checks.py](shared/test_package_checks.py) | 通用链接与资源检查、缺失及越界回归、仓库文档链接、双语 README 导航一致性 |
| [test_local_storage.py](shared/test_local_storage.py)、[test_project_data_paths.py](shared/test_project_data_paths.py) | 临时 Git 仓库中的存储语义、维护路径 |
| [test_release_versions.py](shared/test_release_versions.py)、[release_checks.py](shared/release_checks.py) | 对照完整 Git 历史检查同号变更、新增未跟踪文件与版本回退；无历史或浅克隆时明确跳过 |

包检查只依赖 Python 标准库。共享工具留在 `tests/shared/`，不会成为已安装技能的依赖。隔离检查完整复制单个技能包（含隐藏模板文件），核对资源可达性、包内边界及逐文件内容；不等于通过安装器安装、宿主发现入口或实际技能执行。链接检查验证内联 Markdown 链接的文件/目录目标，不验证章节锚点和外部网址。

## 版本检查

[版本规则](../AGENTS.md#版本管理)由 [release_checks.py](shared/release_checks.py) 和 [回归测试](shared/test_release_versions.py) 支持，并通过各包测试纳入统一入口。检查工作区内容与当前版本首次提交的内容是否一致，覆盖未跟踪资源、已提交的同号修改及版本回退。完整 Git 历史是必要条件；无历史或浅克隆会显示跳过，发布前必须补齐历史并确认没有跳过。版本增量级别和协议语义兼容性仍需人工判断。

## 行为场景与辅助工具

- [Perf-Opt](perf-opt/scenarios.md)：诊断与实施边界、对照实验和收益归因。
- [Arch-Lens](arch-lens/scenarios.md)：架构诊断、必要复杂度、替代方案与实施边界。
- [Diff-Review](diff-review/scenarios.md)：变更范围、单智能体审查、证据、报告和只读边界。
- [Diff-Synthesis](diff-synthesis/scenarios.md) 覆盖跨版本归属、证据冲突、根因合并与综合结论。
- [Exp-Dive](exp-dive/scenarios.md) 覆盖探索、质疑、收敛、整体确认及保存边界。
- [本机资料与正式文档](shared/scenarios.md)：存储与跨技能交付边界。

真实宿主与冻结验证记录单独保存，只证明记录时的版本和环境；普通 unittest 不启动这些会话，也不把历史实测当作当前环境已经复测：

| 日期 | 记录 | 当时版本 | 内容 |
|---|---|---|---|
| 2026-12-17 | [Exp-Dive 多轮讨论记录](exp-dive/reports/2026-12-17-dialogues.json) | Exp-Dive 0.1.0 草稿 / 协议 1 | 三个独立会话共 12 轮，记录隔离输入、回答及逐轮项目变化。显式加载，未测宿主自动发现。记录中的 `SKILL.md` 摘要与提交稿不同，仅证明当时草稿的行为 |

当前验收要求以各[场景清单](#行为场景与辅助工具)为准；报告中的通过数量只对应所列版本。
