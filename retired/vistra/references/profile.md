# 可选项目配置

仅在项目已有或明确引用 profile，或确需建立可复用配置时读取。

位置：目标项目的 `.yuzio/vistra/profile.yaml`。只有已有入口不足且需要复用来源或默认值时建立，不作为执行门槛。示例：[project-profile.example.yaml](../assets/project-profile.example.yaml)；路径和名称均为虚构，不自动复制为有效配置。

| 字段 | 形状与含义 |
|---|---|
| `profile_version` | 整数 `2`；其他版本报告配置缺口，不按 v2 解释 |
| `project` | 稳定名称或标识 |
| `sources` | 资料角色到引用列表的映射，只读取本轮相关来源 |
| `defaults` | 可覆盖的 `locale`、`appearance`、`output_directory`、`budget`；`appearance` 是项目声明的观察外观标签（如 `light`／`dark`），合法值与默认由项目规范定义，Vistra 不内置 |

`sources` 角色可用 `canonical`、`design`、`brand`、`tokens`、`components`、`page_overlay`、`adapter`、`policies`、`assets`、`mock_data`。文件、链接或宿主暴露的 Skill 标识须解析到可读取内容后才能采用；Skill 入口与其他资料一样作为来源引用，不另建导入、作用域或条件加载配置。

v2 删除 v1 的领域、目标和导入继承，不兼容 v1 的解释方式。遇到 v1 或未知版本，保留原文件，不自动迁移或仅改版本号；先从项目规范及明确输入核实本轮相关约束，尚未核实的部分不使用默认值掩盖。仅继续不依赖该配置的工作。

具体对象、领域、用途和范围由本次任务及有效上下文确定。profile 不配置 `domains`、`targets` 或 `imports`，不做多层继承。遇到不支持的字段，保留文件并说明未采用；影响本轮约束时回到项目规范或明确输入核实，不自动迁移，不因非关键配置缺项停止全部工作。

## 默认值与路径

- 默认值逐字段按当前要求 → 调用方已确定值 → profile 默认 → Vistra 默认解析；只处理本轮相关字段。来源冲突按 [项目适配](project-adapter.md) 的资料职责解决，不用默认值覆盖项目约束。
- `budget` 保留 `variants`（正整数方向数）、`refinement_rounds`（非负整数上限）和可选 `images`（非负整数图片上限）。显式零值有效，不视为缺失；零图片预算保留文字交付，承诺的视觉部分仍未完成。无效预算报告缺口，继续不依赖该值的工作。这些值不产生外发、运行或写入授权。
- profile 的相对路径（含 `output_directory`）以目标项目根目录为基点；包内引用以实际加载文件为基点。绝对路径和链接保留明确位置，不猜跨仓库机器路径。
- `null` 为未知或未设置，空列表为未声明来源，都不证明没有约束或已获授权。只记录影响本轮的缺失、冲突和回退。

Vistra 的预算与方向默认值见 [入口](../SKILL.retired.md#共享预算与默认值)；输出目录默认值见 [存储约定](storage.md#本机产物)。

profile 不保存选择、授权布尔值、当前截图或旧运行状态；旧文件即使包含这些数据，也不能作为本轮依据。本机配置引用共享规范，不取代项目真源。建立或修改配置前读取 [存储约定](storage.md)。
