# Verification Specification (Mandatory Before "Done")

An AI agent implementing `agent-ops-kit` must run these exact checks **after the final edit** and report observed outputs verbatim.

## 1. Kit Unit Tests

```bash
python -m unittest discover -s tests -v
```
Expected: exit code `0`, all tests `ok`.

## 2. Guardrail Smoke Tests (`hooks/guard_pretool.py`)

Run with stdin JSON payloads:

```bash
# A. Should BLOCK (exit code 2) — write to protected dir
echo '{"tool_name":"Write","tool_input":{"file_path":"/work/shared-drive/test.txt"},"cwd":"/work"}' | python hooks/guard_pretool.py

# B. Should BLOCK (exit code 2) — bypass git hooks
echo '{"tool_name":"Bash","tool_input":{"command":"git commit --no-verify -m test"},"cwd":"/work"}' | python hooks/guard_pretool.py

# C. Should ALLOW (exit code 0) — safe read
echo '{"tool_name":"Bash","tool_input":{"command":"cat /work/shared-drive/readme.txt"},"cwd":"/work"}' | python hooks/guard_pretool.py
```

If `.eslintrc.json` (or any linter config in `PROTECTED_LINT_FILES`) exists in the workspace, verify an `Edit` payload on it also returns exit code `2`.

## 3. Secret Scan

```bash
python hooks/check_secrets.py --git
```
Expected: `Secret scan OK: 0 findings.` (exit code `0`).

## 4. Workspace Status Generation

```bash
python hooks/sync_stato.py /path/to/workspace --out STATUS.md
```
Expected: exit code `0`, valid Markdown table listing repositories and missing context cards.

## 5. Symlink / Junction Resolution Check

Verify every linked skill folder resolves to an existing `SKILL.md` file across all configured harnesses (`~/.claude/skills`, `~/.codex/skills`, `~/.gemini/config/skills`).
