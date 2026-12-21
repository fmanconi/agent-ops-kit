"""Deterministic zero-AI workspace status generator (STATUS.md).

Scans a root directory for git repositories and reports branch, dirty file counts,
last commit date, and directories missing a CONTEXT.md / CLAUDE.md / AGENTS.md card.
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

SKIP_DIRS = {".git", ".venv", "node_modules", "__pycache__", "site", "_discarded"}
CARD_NAMES = ("CONTEXT.md", "CONTESTO.md", "CLAUDE.md", "AGENTS.md")


@dataclass(frozen=True)
class RepoStatus:
    """Snapshot of a single git repository."""

    rel_path: str
    branch: str
    dirty_count: int
    last_date: str
    last_subject: str


def run_git(repo: Path, *args: str) -> str:
    """Run a git command safely and return stripped stdout."""
    res = subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    return res.stdout.strip() if res.returncode == 0 else ""


def find_git_repos(root: Path, max_depth: int = 3) -> list[Path]:
    """Walk up to `max_depth` levels to locate git repositories without entering venvs."""
    repos: list[Path] = []
    root = root.resolve()
    for current, dirs, _ in os.walk(root):
        cur_path = Path(current)
        depth = len(cur_path.relative_to(root).parts)
        if ".git" in dirs:
            repos.append(cur_path)
            dirs[:] = []
            continue
        if depth >= max_depth:
            dirs[:] = []
            continue
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not d.startswith("."))
    return sorted(repos)


def inspect_repo(repo: Path, root: Path) -> RepoStatus:
    """Collect branch, dirty count, and last commit metadata for one repository."""
    repo, root = repo.resolve(), root.resolve()  # tolerate short (8.3) Windows paths
    rel = "." if repo == root else repo.relative_to(root).as_posix()
    branch = run_git(repo, "branch", "--show-current") or "DETACHED"
    dirty_lines = [ln for ln in run_git(repo, "status", "--porcelain").splitlines() if ln.strip()]
    log_line = run_git(repo, "log", "-1", "--format=%cs\t%s")
    last_date, _, last_subject = log_line.partition("\t")
    return RepoStatus(
        rel_path=rel,
        branch=branch,
        dirty_count=len(dirty_lines),
        last_date=last_date or "-",
        last_subject=(last_subject[:65] + "...") if len(last_subject) > 65 else (last_subject or "-"),
    )


def find_missing_cards(root: Path) -> list[str]:
    """Return top-level non-hidden subdirectories lacking an agent context card."""
    missing: list[str] = []
    for child in sorted(root.iterdir()):
        if not child.is_dir() or child.name in SKIP_DIRS or child.name.startswith("."):
            continue
        if not any((child / name).exists() for name in CARD_NAMES):
            missing.append(child.name)
    return missing


def render_status_md(root: Path, repos: list[RepoStatus], missing_cards: list[str]) -> str:
    """Render deterministic Markdown status report."""
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    lines = [
        "# Workspace Status",
        "",
        f"> Generated automatically by `hooks/sync_stato.py` on {now}. Do not edit by hand.",
        "",
        f"**{len(repos)} repositories** scanned under `{root.name}`.",
        "",
        "| Repository | Last commit | Branch | Tree | Message |",
        "|---|---|---|---|---|",
    ]
    for r in repos:
        tree = "clean" if r.dirty_count == 0 else f"**{r.dirty_count} dirty**"
        lines.append(f"| `{r.rel_path}` | {r.last_date} | `{r.branch}` | {tree} | {r.last_subject} |")

    if missing_cards:
        lines.extend(["", "## Folders missing a context card (`CONTEXT.md` / `CLAUDE.md` / `AGENTS.md`)", ""])
        lines.extend(f"- `{name}/`" for name in missing_cards)

    alerts = [f"Repo `{r.rel_path}` is on non-base branch `{r.branch}`" for r in repos if r.branch not in ("main", "master")]
    if alerts:
        lines.extend(["", "## Truth Checks", ""])
        lines.extend(f"- {a}" for a in alerts)

    lines.append("")
    return "\n".join(lines)


def main() -> int:
    """Generate STATUS.md for the given workspace root."""
    parser = argparse.ArgumentParser(description="Generate deterministic STATUS.md for a workspace.")
    parser.add_argument("path", nargs="?", default=".", help="Workspace root directory")
    parser.add_argument("--out", default="STATUS.md", help="Output Markdown path (or '-' for stdout)")
    args = parser.parse_args()

    root = Path(args.path).resolve()
    repos = [inspect_repo(r, root) for r in find_git_repos(root)]
    missing = find_missing_cards(root)
    report = render_status_md(root, repos, missing)

    if args.out == "-":
        print(report)
    else:
        out_path = Path(args.out) if Path(args.out).is_absolute() else root / args.out
        out_path.write_text(report, encoding="utf-8")
        print(f"Wrote {out_path} ({len(repos)} repos)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
