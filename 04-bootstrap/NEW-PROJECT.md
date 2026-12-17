# 新项目初始化

初始化后保留四个控制文件，并建立历史进度矩阵归档目录：

| 模板 | 生成路径 | 职责 |
|---|---|---|
| `02-project/agents.md.template` | `<PROJECT>/AGENTS.md` | Agent 行为、权限边界和开发门禁 |
| `02-project/CLAUDE.md.template` | `<PROJECT>/CLAUDE.md` | 项目目标、技术约束、关键决定和文档入口 |
| `03-records/01-进度追踪.template.md` | `<PROJECT>/docs/progress.md` | 全项目任务矩阵、验收、证据、阻塞和候选项 |
| `03-records/02-开发日志.template.md` | `<PROJECT>/docs/dev-log.md` | 实际工作、决定和验证结果 |
| 初始化器创建 | `<PROJECT>/docs/archive/progress/` | 历史进度矩阵快照 |

交互式初始化：

```bash
python 04-bootstrap/init_project.py --target D:/my-project
```

非交互初始化：

```bash
python 04-bootstrap/init_project.py --target D:/my-project --yes
```

已有文件默认跳过；`--force` 覆盖已存在的四个控制文件。初始化器不会安装全局配置或触碰用户主目录。

## 开始开发

1. 在 `CLAUDE.md` 填写项目目标、技术约束、边界和有效决定。
2. 在进度矩阵登记阶段、模块与任务，并写清任务范围、依赖、验收条件和验证方式。
3. 未明确的需求先放入矩阵候选区；确认当前任务与验收后再实施。
4. 完成工作后更新矩阵状态和验证证据，并在开发日志记录实际过程。
5. 阶段验收或整体计划实质调整时，把完整矩阵复制到 `docs/archive/progress/进度矩阵-YYYY-MM-DD.md`，并在当前矩阵登记快照与原因。

全局规则按需从 `01-global/` 并入用户级配置。变量定义见 `04-bootstrap/VARIABLES.md`。