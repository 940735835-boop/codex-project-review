# Codex Project Review Skill

Codex Project Review is a personal Codex skill for reviewing recent Codex project work, diagnosing execution problems, and turning lessons into workflow improvements.

It is positioned as a project retrospective skill, not a content or short-video material pool.

## What It Does

- Reviews Codex work by project line, defaulting to the last 30 days.
- Summarizes project facts, key process steps, decisions, outputs, and unfinished items.
- Diagnoses Codex runtime issues, tool/plugin issues, local environment issues, unclear requirements, and file/format problems.
- Identifies workflow improvements that can become repeatable skills, scripts, or templates.
- Generates local Markdown and Notion-ready Markdown drafts.
- Does not automatically publish to Notion.

## Repository Structure

```text
skills/
  codex-project-review/
    SKILL.md
    agents/
      openai.yaml
    references/
      monthly-thread-review.md
      notion-page-template.md
    scripts/
      project_review.py
```

## Install

Copy `skills/codex-project-review` into your Codex skills directory:

```text
C:\Users\<you>\.codex\skills\codex-project-review
```

Then restart or refresh Codex so the skill list reloads.

## Usage

Ask Codex in Chinese or English, for example:

```text
使用 codex-project-review 复盘最近 30 天的 Codex 项目过程，输出项目诊断和工作流优化建议。
```

The script can also generate local templates:

```powershell
python .\skills\codex-project-review\scripts\project_review.py init
python .\skills\codex-project-review\scripts\project_review.py capture --project "项目名"
python .\skills\codex-project-review\scripts\project_review.py monthly-template
```

## Output

The skill writes local review drafts under:

```text
.codex-project-review/
  entries/
  monthly/
  notion-ready/
  index.json
```

Generated review documents follow these sections:

- Facts summary
- Process review
- Outputs and evidence
- Issue diagnosis
- Workflow optimization
- Next actions

Monthly reviews are grouped by project line, such as engineering delivery, content and knowledge base, automation, image/video work, hiring and operations, and tool environment.

## Notes

- Old `.codex-video-journal/` outputs are not deleted.
- Notion-ready files are Markdown drafts only.
- Sensitive information should be summarized or redacted before sharing.
- Unverified assumptions should be labeled as assumptions, not facts.
