---
name: codex-project-review
description: Review Codex project work, monthly project activity, Codex usage patterns, runtime issues, tool failures, and workflow improvement opportunities. Use when the user asks to review recent Codex projects, produce a monthly project retrospective, diagnose Codex operating problems, summarize what happened across projects, or turn project lessons into local and Notion-ready review documents.
---

# Codex Project Review

Use this skill to turn Codex work into a factual project review. The default mode is a recent-period review, usually the last 30 days, grouped by project line rather than by chat order.

This skill has three jobs:

1. Record what happened in Codex projects.
2. Diagnose project, tool, environment, and Codex operating issues.
3. Convert the review into concrete workflow improvements and next actions.

## Important Limits

Do not treat unverified memories, partial thread summaries, or inferred outcomes as facts. Always state the evidence used and the limits of coverage.

Use these evidence sources when available:

- Current conversation context.
- Codex thread history for the requested period.
- Workspace files, generated artifacts, git status, diffs, commits, and recent files.
- Existing local review entries under `.codex-project-review/`.
- Legacy entries under `.codex-video-journal/` only as optional historical evidence.

Do not copy secrets, API keys, private messages, sensitive candidate data, customer data, or private project details into review outputs. Summarize sensitive material at the process level.

Do not publish to Notion automatically. Generate Notion-ready Markdown first. Only write to Notion after the user provides a target page or database and explicitly confirms the write.

## Default Workflow

1. Determine the review scope:
   - date range, defaulting to recent 30 days when unspecified
   - single project, multiple project lines, or monthly review
   - target output: local review, Notion-ready draft, or both
2. Collect evidence:
   - list and read relevant Codex threads when tools are available
   - inspect local project folders and generated files when useful
   - record exactly which sources were reviewed
3. Group work by project line:
   - engineering delivery
   - content and knowledge base
   - automation and research pipelines
   - visual, figure, and video production
   - hiring, operations, and management workflows
   - tool setup and environment troubleshooting
4. For each project line, produce:
   - factual summary
   - key process steps
   - outputs and evidence
   - unresolved items
   - issue diagnosis
   - workflow improvements
   - next actions
5. Create local output under `.codex-project-review/`.
6. Create a Notion-ready Markdown draft under `.codex-project-review/notion-ready/` when requested or useful.

## Review Structure

For a single project, include these sections:

```markdown
# <Project Name> Codex project review

## Fact summary
## Process review
## Outputs and evidence
## Issue diagnosis
## Workflow improvements
## Next actions
```

For a monthly or recent-period review, include these sections:

```markdown
# Recent 30 days Codex project review

## Coverage and evidence
## Project-line overview
## Project-line details
## Codex runtime issues
## Workflow improvement opportunities
## Items to turn into skills, scripts, or templates
## Next-month improvement checklist
```

The helper script writes Chinese section headings by default because this workspace uses Chinese review documents. Preserve the user's language when writing final outputs.

## Diagnosis Matrix

Every substantial review should classify issues into this matrix:

| Category | Use For |
| --- | --- |
| Codex runtime issue | context loss, tool failures, thread issues, model/tool mismatch, incomplete execution |
| Tool or plugin issue | Notion, GitHub, Browser, documents, spreadsheets, presentations, or other plugin limits |
| Local environment issue | Windows paths, encoding, missing runtimes, blocked commands, file locks, browser/server state |
| Unclear requirement issue | unclear scope, missing target page, ambiguous output format, uncertain acceptance criteria |
| File or format issue | corrupted output, layout problems, wrong format, conversion issues, generated file quality |

For each issue, record the symptom, impact, fix or workaround, and whether it should become a reusable rule, script, template, or skill.

## Local Review Store

Store new review outputs in the current workspace:

```text
.codex-project-review/
  entries/
  monthly/
  notion-ready/
  index.json
```

Use the helper script when a deterministic scaffold is useful:

```bash
python "$HOME/.codex/skills/codex-project-review/scripts/project_review.py" init --workspace .
python "$HOME/.codex/skills/codex-project-review/scripts/project_review.py" capture --workspace . --title "Project name"
python "$HOME/.codex/skills/codex-project-review/scripts/project_review.py" monthly-template --workspace . --title "Recent 30 days"
python "$HOME/.codex/skills/codex-project-review/scripts/project_review.py" notion-template --workspace . --title "Project review"
```

When the skill is being used from a workspace copy, use the script path from that copy instead.

## Notion Drafts

Read `references/notion-page-template.md` when preparing a Notion-ready page.

The Notion-ready Markdown should be a review document, not a publishing or content plan. It should include:

- scope and evidence
- project facts
- outputs and files
- diagnosis matrix
- workflow improvements
- next actions

## Monthly Reviews

Read `references/monthly-thread-review.md` before producing a monthly or recent-period review. It defines the evidence log, grouping rules, issue categories, and improvement categories.

## Writing Style

Use the user's language unless asked otherwise. Be factual and concrete.

Prefer direct review language:

- what happened
- what was produced
- what failed or slowed progress
- what should be changed next time
- what should be turned into a reusable workflow

Avoid promotional framing, content hooks, and unsupported conclusions.
