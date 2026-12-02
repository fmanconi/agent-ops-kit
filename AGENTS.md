# Agent Ops Kit — Workspace Instructions

- **If the user asked you to install/adapt `agent-ops-kit` into their own workspace:** start immediately at `agent-setup/README.md` (run Step 0 read-only discovery -> Step 1 alignment questions -> Step 2 setup -> Step 3 verification).
- **If you are editing `agent-ops-kit` itself:** read `CLAUDE.md` for layout, keep all templates/skills/hooks/docs generic (zero personal names, local drive paths, or credentials), and run `python -m unittest discover -s tests -v` + `python hooks/check_secrets.py --git` after any edit.
