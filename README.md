# 规则与记录模板库

为新项目提供一套精简、可控的 Agent 开发规则。项目默认使用四个控制文件，并预建一个历史矩阵归档目录：

| 路径 | 用途 |
|---|---|
| `AGENTS.md` | Agent 行为规则、权限边界和开发门禁 |
| `CLAUDE.md` | 项目目标、技术约束、关键决定和文档入口 |
| `docs/progress.md` | 全项目进度矩阵、验收标准、验证证据、阻塞与候选任务 |
| `docs/dev-log.md` | 按时间记录实际完成的工作、决定和验证结果 |
| `docs/archive/progress/` | 保存阶段完成或计划调整时的完整矩阵快照 |

## 目录

- `01-global/`：跨项目通用规则，按需并入用户级 Agent 配置。
- `02-project/`：项目级 `AGENTS.md` 和 `CLAUDE.md` 模板。
- `03-records/`：进度矩阵和开发日志模板。
- `04-bootstrap/`：初始化脚本、操作说明和变量清单。
- 根目录 `CLAUDE.md` 与 `docs/`：本规则库自身的约束、进度和日志。

## 初始化项目

```bash
python 04-bootstrap/init_project.py --target D:/my-project
```

添加 `--yes` 可使用变量表中的示例值完成非交互初始化；添加 `--force` 可覆盖已存在的控制文件。脚本创建四个 Markdown 文件，并建立 `docs/archive/progress/` 目录，不安装全局配置，也不触碰用户主目录。

初始化后，在 `CLAUDE.md` 填写项目事实，在 `docs/progress.md` 建立全局任务矩阵。开发时持续维护矩阵和日志；阶段验收或计划实质调整时，将完整矩阵快照写入归档目录并在矩阵中登记。

变量说明与手工初始化步骤见 `04-bootstrap/VARIABLES.md` 和 `04-bootstrap/NEW-PROJECT.md`。