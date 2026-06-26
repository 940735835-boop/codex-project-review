# Codex 月度复盘规范

Use this structure when reviewing recent Codex work across many threads.

## Evidence Log

List what was actually inspected:

- Review period.
- Codex thread list range.
- Thread IDs read in detail.
- Workspace folders checked.
- Local generated files checked.
- Notion pages or databases checked, only if the user requested Notion lookup.
- Known gaps and limits.

Never present a project outcome as confirmed unless it came from a thread, local file, user note, or explicitly inspected external source.

## Grouping Rules

Group by project line, not by chat order:

1. Engineering delivery: reports, spreadsheets, charts, presentations, data processing.
2. Content and knowledge base: Notion organization, writing systems, knowledge capture.
3. Automation and research pipelines: scheduled research, radar systems, data collection.
4. Visual, figure, and video production: images, diagrams, Remotion, visual outputs.
5. Hiring, operations, and management workflows: interview kits, internal process work.
6. Tool setup and environment troubleshooting: Codex updates, local runtimes, file conversion, browser/server state.

If a thread belongs to multiple groups, put it where the final deliverable belongs and mention the secondary value in notes.

## Issue Categories

Use these categories in the diagnosis matrix:

| Category | Meaning |
| --- | --- |
| Codex 运行问题 | context loss, failed tool calls, incomplete execution, thread/tool mismatch |
| 工具/插件问题 | connector limits, plugin errors, permission gaps, API constraints |
| 本地环境问题 | Windows paths, encoding, missing runtimes, file locks, local server state |
| 需求不清问题 | missing target page, unclear scope, unclear acceptance criteria |
| 文件/格式问题 | bad layout, conversion errors, corrupted files, unreadable output |

## Improvement Categories

Classify workflow improvements by how they should be fixed:

| Improvement Type | Use When |
| --- | --- |
| Skill | A repeatable multi-step Codex workflow needs durable instructions |
| Script | A deterministic file or data operation keeps being rewritten |
| Template | A document, spreadsheet, slide, or review format should be reused |
| Checklist | The fix is mainly a sequence of checks before or after work |
| Process Change | The user or agent should change how work is scoped, confirmed, or reviewed |

## Monthly Review Shape

```markdown
# 最近30天 Codex 项目复盘

## 覆盖范围与证据
- Period:
- Threads read:
- Workspaces checked:
- Local outputs checked:
- Limits:

## 项目线总览
| 项目线 | 项目数 | 代表项目 | 主要产物 | 主要问题 | 优化机会 |
| --- | --- | --- | --- | --- | --- |

## 项目线详解

### <Project Line>
事实记录：
-

问题诊断：
-

优化建议：
-

## Codex 运行问题
| 分类 | 现象 | 影响 | 处理/规避 | 是否需要固化 |
| --- | --- | --- | --- | --- |

## 工作流优化机会
| 机会 | 适用项目线 | 解决的问题 | 固化方式 | 优先级 |
| --- | --- | --- | --- | --- |

## 建议固化为 Skill/脚本/模板的事项
| 名称 | 类型 | 触发场景 | 输入 | 输出 | 优先级 |
| --- | --- | --- | --- | --- | --- |

## 下月改进清单
| 动作 | 优先级 | 触发条件 | 完成标准 |
| --- | --- | --- | --- |
```
