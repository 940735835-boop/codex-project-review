#!/usr/bin/env python3
"""Create local Codex project review templates."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
from datetime import datetime
from pathlib import Path
from typing import Any


REVIEW_DIR = ".codex-project-review"
LEGACY_DIR = ".codex-video-journal"
ISSUE_CATEGORIES = [
    "Codex 运行问题",
    "工具/插件问题",
    "本地环境问题",
    "需求不清问题",
    "文件/格式问题",
]


def now_stamp() -> str:
    return datetime.now().strftime("%Y%m%d-%H%M%S")


def slugify(value: str) -> str:
    keep = []
    for char in value.lower():
        if char.isalnum():
            keep.append(char)
        elif char in (" ", "-", "_"):
            keep.append("-")
    slug = "".join(keep).strip("-")
    while "--" in slug:
        slug = slug.replace("--", "-")
    return slug[:60] or "review"


def run(command: list[str], cwd: Path) -> str | None:
    try:
        result = subprocess.run(command, cwd=str(cwd), capture_output=True, text=True, timeout=10)
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return None
    if result.returncode != 0:
        return None
    return result.stdout.strip()


def recent_files(workspace: Path, limit: int = 20) -> list[str]:
    ignored = {
        ".git",
        REVIEW_DIR,
        LEGACY_DIR,
        ".codex_tmp_youtube",
        ".codex_tmp_codex_marketing_skills",
        "node_modules",
    }
    files: list[tuple[float, Path]] = []
    for root, dirs, names in os.walk(workspace):
        root_path = Path(root)
        dirs[:] = [name for name in dirs if name not in ignored]
        for name in names:
            path = root_path / name
            try:
                stat = path.stat()
            except OSError:
                continue
            files.append((stat.st_mtime, path))
    files.sort(reverse=True)
    return [str(path.relative_to(workspace)) for _, path in files[:limit]]


def empty_index() -> dict[str, Any]:
    return {"entries": [], "monthly": [], "notion_ready": []}


def ensure_review_store(workspace: Path) -> Path:
    review = workspace / REVIEW_DIR
    (review / "entries").mkdir(parents=True, exist_ok=True)
    (review / "monthly").mkdir(parents=True, exist_ok=True)
    (review / "notion-ready").mkdir(parents=True, exist_ok=True)
    index = review / "index.json"
    if not index.exists():
        index.write_text(json.dumps(empty_index(), indent=2, ensure_ascii=False), encoding="utf-8")
    return review


def load_index(review: Path) -> dict[str, Any]:
    index = review / "index.json"
    try:
        data = json.loads(index.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        data = empty_index()
    for key, value in empty_index().items():
        data.setdefault(key, value)
    return data


def save_index(review: Path, data: dict[str, Any]) -> None:
    index = review / "index.json"
    try:
        current = json.loads(index.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        current = empty_index()

    merged = empty_index()
    for key in merged:
        seen: set[str] = set()
        for record in current.get(key, []) + data.get(key, []):
            marker = str(record.get("path") or record.get("title") or record)
            if marker in seen:
                continue
            seen.add(marker)
            merged[key].append(record)

    index.write_text(json.dumps(merged, indent=2, ensure_ascii=False), encoding="utf-8")


def bullet_lines(values: list[str] | None, fallback: str) -> str:
    if not values:
        return f"- {fallback}"
    return "\n".join(f"- {value}" for value in values)


def issue_rows() -> str:
    rows = [
        "| 分类 | 现象 | 影响 | 处理/规避 | 是否需要固化 |",
        "| --- | --- | --- | --- | --- |",
    ]
    for category in ISSUE_CATEGORIES:
        rows.append(f"| {category} |  |  |  |  |")
    return "\n".join(rows)


def workspace_signals(workspace: Path) -> str:
    git_status = run(["git", "status", "--short"], workspace)
    git_branch = run(["git", "branch", "--show-current"], workspace)
    files = recent_files(workspace)
    branch = git_branch or "unknown"
    status_block = git_status if git_status else "No git status available or no changes detected."
    file_lines = "\n".join(f"- `{path}`" for path in files) if files else "- No recent files detected."
    return f"""### Git Branch
`{branch}`

### Git Status
```text
{status_block}
```

### Recent Files
{file_lines}
"""


def project_review_body(
    title: str,
    workspace: Path,
    period: str,
    project_line: str,
    notes: list[str] | None,
    evidence: list[str] | None,
) -> str:
    created = datetime.now().isoformat(timespec="seconds")
    return f"""# {title} Codex 项目复盘

创建时间：{created}
复盘周期：{period}
工作区：current project root
项目线：{project_line}
复盘状态：Draft

## 事实摘要
- 项目目标：
- 当前状态：
- 主要产物：
- 关键结论：

## 过程复盘
1. 
2. 
3. 

## 产物与证据

### 已确认的证据
{bullet_lines(evidence, "Add thread ids, workspace files, generated outputs, or user-provided notes.")}

### 工作区信号
{workspace_signals(workspace)}

## 问题诊断
{issue_rows()}

## 工作流优化
| 优化项 | 原因 | 固化方式 | 优先级 |
| --- | --- | --- | --- |
|  |  | Skill / script / template / checklist |  |

## 下次行动
| 动作 | 优先级 | 负责人/触发条件 | 验收标准 |
| --- | --- | --- | --- |
|  |  |  |  |

## 备注
{bullet_lines(notes, "Add review notes here.")}
"""


def notion_review_body(title: str, period: str) -> str:
    return f"""# {title} Codex 项目复盘

复盘周期：{period}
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
1. 
2. 
3. 

## 产物与证据
| 产物 | 位置/来源 | 用途 | 是否已验证 |
| --- | --- | --- | --- |
|  |  |  |  |

## 问题诊断
{issue_rows()}

## 工作流优化
| 优化项 | 解决的问题 | 固化方式 | 优先级 |
| --- | --- | --- | --- |
|  |  | Skill / script / template / checklist |  |

## 下次行动
| 动作 | 优先级 | 触发条件 | 完成标准 |
| --- | --- | --- | --- |
|  |  |  |  |

## 隐私与发布限制
- 发布到共享 Notion 页面前，检查是否包含客户、候选人、密钥、内部文件路径或其他敏感信息。
- 本草稿不代表已写入 Notion。
"""


def monthly_review_body(title: str, period: str) -> str:
    created = datetime.now().isoformat(timespec="seconds")
    return f"""# {title}

复盘周期：{period}
创建时间：{created}
状态：Draft

## 覆盖范围与证据
- Codex 线程范围：
- 已详细读取的线程：
- 已检查的工作区：
- 已确认的本地产物：
- 未覆盖或不确定的信息：
- 隐私处理：

## 项目线总览
| 项目线 | 项目数 | 代表项目 | 主要产物 | 主要问题 | 优化机会 |
| --- | --- | --- | --- | --- | --- |
| 工程交付 |  |  |  |  |  |
| 内容和知识库 |  |  |  |  |  |
| 自动化和研究管线 |  |  |  |  |  |
| 视觉、图件和视频制作 |  |  |  |  |  |
| 招聘、运营和管理工作流 |  |  |  |  |  |
| 工具设置和环境排障 |  |  |  |  |  |

## 项目线详解

### 1. 工程交付
事实记录：
- 

问题诊断：
- 

优化建议：
- 

### 2. 内容和知识库
事实记录：
- 

问题诊断：
- 

优化建议：
- 

### 3. 自动化和研究管线
事实记录：
- 

问题诊断：
- 

优化建议：
- 

### 4. 视觉、图件和视频制作
事实记录：
- 

问题诊断：
- 

优化建议：
- 

### 5. 招聘、运营和管理工作流
事实记录：
- 

问题诊断：
- 

优化建议：
- 

### 6. 工具设置和环境排障
事实记录：
- 

问题诊断：
- 

优化建议：
- 

## Codex 运行问题
{issue_rows()}

## 工作流优化机会
| 机会 | 适用项目线 | 解决的问题 | 固化方式 | 优先级 |
| --- | --- | --- | --- | --- |
|  |  |  | Skill / script / template / checklist |  |

## 建议固化为 Skill/脚本/模板的事项
| 名称 | 类型 | 触发场景 | 输入 | 输出 | 优先级 |
| --- | --- | --- | --- | --- | --- |
|  | Skill / script / template |  |  |  |  |

## 下月改进清单
| 动作 | 优先级 | 触发条件 | 完成标准 |
| --- | --- | --- | --- |
|  |  |  |  |
"""


def command_init(args: argparse.Namespace) -> None:
    workspace = Path(args.workspace).resolve()
    review = ensure_review_store(workspace)
    print(json.dumps({"review_store": str(review), "status": "ready"}, indent=2, ensure_ascii=False))


def command_capture(args: argparse.Namespace) -> None:
    workspace = Path(args.workspace).resolve()
    review = ensure_review_store(workspace)
    title = args.title or "Codex Project"
    period = args.period or "Current session"
    project_line = args.project_line or "Unclassified"
    filename = f"{now_stamp()}-{slugify(title)}-review.md"
    path = review / "entries" / filename
    path.write_text(
        project_review_body(title, workspace, period, project_line, args.note, args.evidence),
        encoding="utf-8",
    )

    index = load_index(review)
    index["entries"].append(
        {
            "title": title,
            "path": str(path.relative_to(workspace)),
            "period": period,
            "project_line": project_line,
            "created": datetime.now().isoformat(timespec="seconds"),
            "status": "draft",
        }
    )
    save_index(review, index)
    print(json.dumps({"entry": str(path), "status": "created"}, indent=2, ensure_ascii=False))


def command_notion_template(args: argparse.Namespace) -> None:
    workspace = Path(args.workspace).resolve()
    review = ensure_review_store(workspace)
    title = args.title or "Codex Project Review"
    period = args.period or "Current session"
    filename = f"{now_stamp()}-{slugify(title)}-notion.md"
    path = review / "notion-ready" / filename
    path.write_text(notion_review_body(title, period), encoding="utf-8")

    index = load_index(review)
    index["notion_ready"].append(
        {
            "title": title,
            "path": str(path.relative_to(workspace)),
            "period": period,
            "created": datetime.now().isoformat(timespec="seconds"),
            "status": "draft",
        }
    )
    save_index(review, index)
    print(json.dumps({"notion_ready": str(path), "status": "created"}, indent=2, ensure_ascii=False))


def command_monthly_template(args: argparse.Namespace) -> None:
    workspace = Path(args.workspace).resolve()
    review = ensure_review_store(workspace)
    title = args.title or "最近30天 Codex 项目复盘"
    period = args.period or "Recent 30 days"
    filename = f"{now_stamp()}-{slugify(title)}-monthly-review.md"
    path = review / "monthly" / filename
    path.write_text(monthly_review_body(title, period), encoding="utf-8")

    index = load_index(review)
    index["monthly"].append(
        {
            "title": title,
            "path": str(path.relative_to(workspace)),
            "period": period,
            "created": datetime.now().isoformat(timespec="seconds"),
            "status": "draft",
        }
    )
    save_index(review, index)
    print(json.dumps({"monthly": str(path), "status": "created"}, indent=2, ensure_ascii=False))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Codex project review helper")
    sub = parser.add_subparsers(dest="command", required=True)

    init = sub.add_parser("init", help="Create the local review folders")
    init.add_argument("--workspace", default=".")
    init.set_defaults(func=command_init)

    capture = sub.add_parser("capture", help="Create a single-project review template")
    capture.add_argument("--workspace", default=".")
    capture.add_argument("--title")
    capture.add_argument("--period")
    capture.add_argument("--project-line")
    capture.add_argument("--note", action="append")
    capture.add_argument("--evidence", action="append")
    capture.set_defaults(func=command_capture)

    notion = sub.add_parser("notion-template", help="Create a Notion-ready project review draft")
    notion.add_argument("--workspace", default=".")
    notion.add_argument("--title")
    notion.add_argument("--period")
    notion.set_defaults(func=command_notion_template)

    monthly = sub.add_parser("monthly-template", help="Create a monthly project review template")
    monthly.add_argument("--workspace", default=".")
    monthly.add_argument("--title")
    monthly.add_argument("--period")
    monthly.set_defaults(func=command_monthly_template)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
