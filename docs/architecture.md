# 5-Layer Architecture

`agent-ops-kit` separates concerns into five thin layers so every tool reads the same truth without context bloat.

| Layer | Purpose | Format / Size Target |
|---|---|---|
| **5 · Living State & Memory** | Zero-AI `STATUS.md`, sanitized daily logs, human-approved improvement queue | Deterministic Python scripts (`hooks/sync_stato.py`) |
| **4 · Deterministic Guardrails** | Enforce read-only mounts, lint config protection, `--no-verify` & secret blocks | `PreToolUse` / pre-commit hooks (`hooks/guard_pretool.py`) |
| **3 · Modular Capabilities** | Task-specific workflows loaded progressively on demand | `skills/<name>/SKILL.md` (`agentskills.io`) |
| **2 · Workspace Map & Context** | Universal rules + 20-line per-folder cards read before exploring | `AGENTS.md` (`<100 lines`), thin `CLAUDE.md`/`GEMINI.md`, `CONTEXT.md` |
| **1 · Identity & Direction** | Static stack/preferences + active goals with `"Done when"` criteria | `PROFILE.md`, `OBJECTIVES.md` (`<80 lines`) |

## Brain vs. Arm Orchestration

For multi-model or multi-agent setups, split work across two complementary roles:

- **Brain (Research & Architecture):** Reads long specs/PDFs (>100 pages via dedicated long-context tools), designs boundaries, runs isolated spikes, and outputs a verifiable `HANDOFF.md`.
- **Arm (Coding & Verification):** Receives a surgical brief (exact file paths, constraints, test command—never the full chat transcript) to keep prompt-cache hit rates high, implements `RED -> GREEN`, and runs `verification-loop`.
