"""Bootstrap templates and shared skills into a target workspace safely.

Supports a zero-config `--demo` mode (creates an isolated sandbox demo under a temp
or specified directory) and non-destructive installation (`never overwrites` existing files).
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

KIT_ROOT = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = KIT_ROOT / "templates"
SKILLS_DIR = KIT_ROOT / "skills"
HOOKS_DIR = KIT_ROOT / "hooks"


def copy_if_missing(src: Path, dst: Path, dry_run: bool = False) -> str:
    """Copy `src` to `dst` only if `dst` does not already exist."""
    if dst.exists():
        return f"skip (exists): {dst}"
    if not dry_run:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    return f"created: {dst}"


def link_or_copy_skill(skill_src: Path, skill_dst: Path, mode: str, dry_run: bool = False) -> str:
    """Install a single skill folder via symlink (when requested) or directory copy."""
    if skill_dst.exists() or skill_dst.is_symlink():
        return f"skip skill (exists): {skill_dst}"
    if dry_run:
        return f"would install skill ({mode}): {skill_dst}"
    skill_dst.parent.mkdir(parents=True, exist_ok=True)
    if mode == "symlink":
        try:
            skill_dst.symlink_to(skill_src, target_is_directory=True)
            return f"linked skill: {skill_dst} -> {skill_src}"
        except OSError:
            pass
    shutil.copytree(skill_src, skill_dst)
    return f"copied skill: {skill_dst}"


def install_kit(
    target: Path,
    harnesses: list[str],
    mode: str = "copy",
    include_hooks: bool = True,
    dry_run: bool = False,
) -> list[str]:
    """Install root templates, skills for chosen harnesses, and optional hooks."""
    actions: list[str] = []
    for tpl_name in ("AGENTS.md", "OBJECTIVES.md", "PROFILE.md", "ROADMAP.md"):
        src = TEMPLATES_DIR / tpl_name
        if src.exists():
            actions.append(copy_if_missing(src, target / tpl_name, dry_run=dry_run))

    discarded_src = TEMPLATES_DIR / "_discarded" / "DISCARDED.md"
    if discarded_src.exists():
        actions.append(copy_if_missing(discarded_src, target / "_discarded" / "DISCARDED.md", dry_run=dry_run))

    harness_map = {
        "claude": target / ".claude" / "skills",
        "codex": target / ".codex" / "skills",
        "gemini": target / ".gemini" / "skills",
        "agents": target / ".agents" / "skills",
    }
    for h in harnesses:
        skills_dst_root = harness_map[h]
        for skill_dir in sorted(SKILLS_DIR.iterdir()):
            if skill_dir.is_dir() and (skill_dir / "SKILL.md").exists():
                actions.append(link_or_copy_skill(skill_dir, skills_dst_root / skill_dir.name, mode=mode, dry_run=dry_run))

    if include_hooks:
        for hook_file in sorted(HOOKS_DIR.glob("*.py")):
            actions.append(copy_if_missing(hook_file, target / "hooks" / hook_file.name, dry_run=dry_run))
    return actions


def main() -> int:
    """CLI entry point for bootstrapping a workspace or running a demo."""
    parser = argparse.ArgumentParser(description="Bootstrap agent-ops-kit into a workspace.")
    parser.add_argument("--target", default=".", help="Target workspace directory (default: .)")
    parser.add_argument(
        "--harnesses",
        nargs="+",
        choices=["claude", "codex", "gemini", "agents"],
        default=["agents", "claude", "codex"],
        help="Agent skill directories to populate",
    )
    parser.add_argument("--mode", choices=["copy", "symlink"], default="copy", help="Skill installation mode")
    parser.add_argument("--demo", action="store_true", help="Create a self-contained demo workspace in ./demo-workspace")
    parser.add_argument("--dry-run", action="store_true", help="Preview actions without writing files")
    args = parser.parse_args()

    target = Path(args.target).resolve()
    if args.demo:
        target = (Path(args.target).resolve() / "demo-workspace") if args.target == "." else Path(args.target).resolve()

    actions = install_kit(target, harnesses=args.harnesses, mode=args.mode, dry_run=args.dry_run)
    for line in actions:
        print(line)
    print(f"Done: {len(actions)} items checked under {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
