# Notion Project Review Template

Use this page shape when turning Codex project work into a Notion-ready review document.

```markdown
# <Project Name> Codex 项目复盘

复盘周期：
状态：Notion-ready 草稿

## 事实摘要
- 项目目标：
- 当前状态：
- 主要产物：
- 关键结论：

## 覆盖范围与证据
- 时间范围：
- Codex 线程：
- 工作区文件：
- 其他来源：
- 覆盖限制：

## 过程复盘
1. <Step>
2. <Step>
3. <Step>

## 产物与证据
| 产物 | 位置/来源 | 用途 | 是否已验证 |
| --- | --- | --- | --- |
| <Output> | <Path or source> | <Purpose> | Yes / No |

## 问题诊断
| 分类 | 现象 | 影响 | 处理/规避 | 是否需要固化 |
| --- | --- | --- | --- | --- |
| Codex 运行问题 |  |  |  |  |
| 工具/插件问题 |  |  |  |  |
| 本地环境问题 |  |  |  |  |
| 需求不清问题 |  |  |  |  |
| 文件/格式问题 |  |  |  |  |

## 工作流优化
| 优化项 | 解决的问题 | 固化方式 | 优先级 |
| --- | --- | --- | --- |
| <Improvement> | <Problem> | Skill / script / template / checklist | P0 / P1 / P2 |

## 下次行动
| 动作 | 优先级 | 触发条件 | 完成标准 |
| --- | --- | --- | --- |
| <Action> | P0 / P1 / P2 | <Trigger> | <Acceptance> |

## 隐私与发布限制
- 发布到共享 Notion 页面前，检查是否包含客户、候选人、密钥、内部文件路径或其他敏感信息。
- 本草稿不代表已写入 Notion。
```

## Suggested Notion Database Fields

If saving into a database, map to these properties when available:

| Property | Type | Value |
| --- | --- | --- |
| Name | title | Review title |
| Status | select | Draft, Reviewed, Actioned, Archived |
| Review Period | date | Review date range |
| Project Line | select | Engineering Delivery, Knowledge Base, Automation, Visual/Figure/Video, Operations, Tooling |
| Output Types | multi-select | Document, Spreadsheet, Presentation, Code, Image, HTML, Notion, Other |
| Issue Categories | multi-select | Codex Runtime, Plugin, Local Environment, Ambiguous Requirement, File Format |
| Improvement Type | multi-select | Skill, Script, Template, Checklist, Process Change |
| Evidence | text | Thread ids, local paths, or source notes |
| Privacy Level | select | Public-safe, Needs redaction, Private |
