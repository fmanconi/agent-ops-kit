"""Zero-dependency pre-commit / CI secret scanner.

Scans tracked files (or a target directory) for forbidden filenames (.env, private keys)
and common secret/token patterns without pulling external dependencies.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

FORBIDDEN_FILENAMES = re.compile(r"(^|/)\.env($|\.(?!example$|sample$|template$))|\.(pem|key|p12|pfx)$|credentials\.json$", re.IGNORECASE)

SECRET_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("OpenAI/Stripe key", re.compile(r"\bsk-(?:proj-|live-|test-)?[A-Za-z0-9_-]{20,}\b")),
    ("GitHub PAT", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b")),
    ("GitHub fine-grained PAT", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("Anthropic API key", re.compile(r"\bsk-ant-[A-Za-z0-9_-]{20,}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("AWS Access Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Private key block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----")),
)

SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", "site", "_preview"}


def iter_target_files(root: Path, git_only: bool = False) -> list[Path]:
    """Collect candidate files either from `git ls-files` or filesystem walk."""
    if git_only:
        res = subprocess.run(
            ["git", "-C", str(root), "ls-files"],
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode == 0:
            return [root / line for line in res.stdout.splitlines() if line.strip()]

    files: list[Path] = []
    for path in root.rglob("*"):
        if path.is_dir():
            continue
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        files.append(path)
    return files


def scan_workspace(root: Path, git_only: bool = False) -> list[str]:
    """Return a list of human-readable secret findings under `root`."""
    findings: list[str] = []
    for fpath in iter_target_files(root, git_only=git_only):
        rel = fpath.relative_to(root).as_posix()
        if FORBIDDEN_FILENAMES.search(rel):
            findings.append(f"Forbidden filename: {rel}")
            continue
        if fpath.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip", ".woff2"}:
            continue
        try:
            text = fpath.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for label, pattern in SECRET_PATTERNS:
            if pattern.search(text):
                findings.append(f"{label} matched in {rel}")
    return findings


def main() -> int:
    """CLI entry point for secret scanning."""
    parser = argparse.ArgumentParser(description="Scan workspace for secrets and forbidden files.")
    parser.add_argument("path", nargs="?", default=".", help="Workspace root directory (default: .)")
    parser.add_argument("--git", action="store_true", help="Scan only files tracked by git")
    args = parser.parse_args()

    findings = scan_workspace(Path(args.path).resolve(), git_only=args.git)
    if findings:
        for item in findings:
            print(f"[SECRET] {item}", file=sys.stderr)
        return 1
    print("Secret scan OK: 0 findings.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
