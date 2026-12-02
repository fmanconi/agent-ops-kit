# Workspace Agent Instructions

> Keep this root map under 100 lines. Put project-specific details in each folder's `CONTEXT.md` or `README.md`.

## Before Exploring

- **Read `CONTEXT.md` or `README.md` first.** Never run recursive `ls`/`grep` across unknown directories that may contain dependencies, build caches, or large binary assets.
- **Check `STATUS.md` and `OBJECTIVES.md`** before proposing new work; state which objective a task advances.

## Boundaries & Safety

- **Read-only mounts (never write, move, or delete):** `shared-drive/`, `backups/`, `vendor/`.
- **Privacy exclusions (never open or include in prompts/commits):** `personal/`, `secrets/`, `.env`, `keys/`.
- **Tools vs. Work:** Reusable third-party binaries/weights live in `tools/` (redownloadable, not backed up). Scripts, prompts, and outputs created for a project live inside that project's folder.
- **Discarded variants:** Never delete rejected drafts or variants—move them to `_discarded/` with one line in `_discarded/DISCARDED.md` (date, item, reason, how to reproduce).

## Delivery Standard

- Before claiming a task is done, run the project's `verification-loop` (build, typecheck, lint, tests, secret scan, `git diff` review).
- Leave versioned repositories on their base branch (`main`) with a clean working tree unless explicitly working on a feature branch.
