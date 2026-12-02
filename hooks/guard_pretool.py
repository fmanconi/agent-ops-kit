"""Zero-dependency PreToolUse guardrail hook for coding agents.

Enforces three deterministic protections on stdin JSON payloads:
1. Read-only / protected directories (via AGENT_OPS_PROTECTED_PATHS or config).
2. Config protection: blocks edits to existing linter/formatter config files
   (allowing initial creation when the target file does not yet exist).
3. Blocks `git commit --no-verify` (including `-n` / `-c core.hooksPath=...`).

Exits with code 2 and a clear message on stderr when blocking; exits 0 otherwise.
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

PROTECTED_LINT_FILES = {
    ".eslintrc",
    ".eslintrc.js",
    ".eslintrc.cjs",
    ".eslintrc.json",
    ".eslintrc.yml",
    ".eslintrc.yaml",
    "eslint.config.js",
    "eslint.config.mjs",
    "eslint.config.cjs",
    "eslint.config.ts",
    ".prettierrc",
    ".prettierrc.js",
    ".prettierrc.json",
    ".prettierrc.yml",
    ".prettierrc.yaml",
    "ruff.toml",
    ".ruff.toml",
    ".markdownlint.json",
    ".markdownlint.yaml",
    ".markdownlintrc",
}

DEFAULT_READONLY_NAMES = ("shared-drive", "backups", "secrets")

WRITE_TOOLS = {"Edit", "Write", "MultiEdit", "NotebookEdit"}
SHELL_TOOLS = {"Bash", "PowerShell"}

NO_VERIFY_RE = re.compile(
    r"(?:^|[;&|]\s*)git\s+(?:-\S+\s+)*commit\b[^;&|\n]*(?:--no-verify\b|--no-veri\S*|\s-[a-zA-Z]*n[a-zA-Z]*(?=\s|$))",
    re.IGNORECASE,
)
HOOKSPATH_RE = re.compile(r"core\.hooksPath\s*=|GIT_CONFIG_PARAMETERS", re.IGNORECASE)
WRITE_CMD_RE = re.compile(
    r"\b(rm|ri|del|erase|rmdir|rd|mv|move|cp|copy|remove-item|move-item|set-content|out-file|tee)\b|(?<![-=<>])>",
    re.IGNORECASE,
)


def normalize_path(raw: str, cwd: str = "") -> str:
    """Return a normalized lowercase POSIX-style path for uniform matching."""
    p = raw.strip()
    if not p:
        return ""
    if not os.path.isabs(p) and cwd:
        p = os.path.join(cwd, p)
    return os.path.normpath(p).replace("\\", "/").lower()


def load_readonly_markers() -> tuple[str, ...]:
    """Read protected path segments from AGENT_OPS_PROTECTED_PATHS (comma/semicolon)."""
    env_val = os.environ.get("AGENT_OPS_PROTECTED_PATHS", "").strip()
    if not env_val:
        return DEFAULT_READONLY_NAMES
    parts = [p.strip().replace("\\", "/").lower().strip("/") for p in re.split(r"[,;]", env_val)]
    return tuple(p for p in parts if p)


def is_protected_path(norm_path: str, markers: tuple[str, ...]) -> bool:
    """Return True if any protected segment appears as a path component."""
    if not norm_path:
        return False
    segments = [s for s in norm_path.split("/") if s]
    return any(m in segments or f"/{m}/" in f"/{norm_path}/" for m in markers)


def evaluate_payload(data: dict) -> str | None:
    """Inspect a PreToolUse event dict and return a block reason or None."""
    tool = data.get("tool_name", "")
    inp = data.get("tool_input") or {}
    cwd = data.get("cwd", "")
    markers = load_readonly_markers()

    if tool in WRITE_TOOLS:
        raw_target = inp.get("file_path") or inp.get("notebook_path") or ""
        norm_target = normalize_path(raw_target, cwd)
        if is_protected_path(norm_target, markers):
            return f"BLOCKED: '{raw_target}' is inside a protected read-only path."
        name = Path(norm_target).name
        if name in PROTECTED_LINT_FILES:
            resolved = Path(raw_target if os.path.isabs(raw_target) else os.path.join(cwd or ".", raw_target))
            if resolved.exists():
                return f"BLOCKED: modifying existing lint/formatter config '{name}' is disallowed (fix code instead)."
        return None

    if tool in SHELL_TOOLS:
        cmd = inp.get("command", "") or ""
        if NO_VERIFY_RE.search(cmd) or HOOKSPATH_RE.search(cmd):
            return "BLOCKED: bypassing git hooks (--no-verify / core.hooksPath) is disallowed."
        norm_cmd = cmd.replace("\\", "/").lower()
        if WRITE_CMD_RE.search(cmd) and any(f"/{m}" in norm_cmd or f"{m}/" in norm_cmd for m in markers):
            return "BLOCKED: shell write/delete command targets a protected read-only directory."
        return None

    return None


def main() -> int:
    """Read JSON from stdin, evaluate guardrails, and return 0 or 2."""
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0
    reason = evaluate_payload(data)
    if reason:
        print(reason, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
