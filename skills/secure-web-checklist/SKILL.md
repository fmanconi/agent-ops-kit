---
name: secure-web-checklist
description: Phase-by-phase security checklist for a website or web app that handles real data or money (supply chain, headers, server-side validation, ownership checks, file downloads, audit trail, sign-in, secrets). Use before a first public release, after a security-relevant change, or when asked to harden a project.
---

# Secure Web Checklist

Distilled from hardening a real internal web app, with all project details removed. Work phase by phase. A phase is finished only when its **Done when** check has been run and its output observed, not remembered. Report the observed output verbatim (see `verification-loop`).

> This is an engineering checklist, not legal advice and not an audit. It will not make a project "safe"; it removes the common mistakes in a verifiable order.

## Start from the real boundary

Public client configuration (API keys, project ids) is visible to anyone. The only real controls are the server and the database rules. Write down which one this project has before changing anything, and treat the interface as decoration.

## Phase 0 — Supply chain
- Package manager uses HTTPS with certificate checks on. If a network breaks it, fix the certificate path; never turn checks off.
- `npm audit --omit=dev` (or the ecosystem's equivalent). Update critical items first, within the same major version. Never `--force`. If the suggested "fix" is an older major version, do not take it. A new major version is its own task: read the release notes.
- **Done when:** the audit shows no critical advisories, and build and tests still pass.

## Phase 1 — Security headers
- On every route: `Strict-Transport-Security`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Permissions-Policy` (camera, microphone, geolocation off unless used), and a `Content-Security-Policy` with `frame-ancestors 'none'`.
- Publish the CSP as `Content-Security-Policy-Report-Only` first. Inline scripts are the usual problem: a hash does not cover scripts whose content changes per build, and a hash makes the browser ignore `'unsafe-inline'`. Choose between per-request nonces (pages become dynamic) and `'unsafe-inline'` (weaker, pages stay static), and write the choice down.
- **Done when:** `curl -I` on two different routes shows the headers, and a preview deploy shows no CSP violations in the console for login and the main flows.

## Phase 2 — Validate what is written, on the server
- Writes go through a closed list of allowed fields. Check type, range and length: an amount is a number above zero, text has a maximum length.
- URLs accepted from users must use `https://` (or a short list of known schemes).
- On creation, reject fields that belong to someone else (approval dates, status set by an admin).
- **Done when:** each rule has a test that fails against the old rules and passes against the new ones, plus one test that a complete valid input still passes.

## Phase 3 — Ownership boundaries
- Any reference from a user's record to another record (project, department, account) must be checked to belong to the same owner.
- **Done when:** a test proves "user of A cannot attach data to B", covering create, update that moves the reference, a missing target, and a wrong type.

## Phase 4 — File downloads
- A file opens only through the record that owns it: store the owner id as file metadata when uploading, compare it on download.
- Check the first bytes of the file against the allowed types; do not trust the type the browser declares. Serve user files sandboxed.
- **Done when:** a test asks for a file through a different record and gets 404.

## Phase 5 — Audit trail
- For money, permissions and access: an append-only log (who, when from the server clock, what, before, after). No edit and no delete for anyone, owner included. Require the log entry in the same transaction as the change.
- **Done when:** a test shows a change without a log entry is rejected.

## Phase 6 — Sign-in
- Require the expected sign-in provider in the rules and on the server, so a method switched on by mistake in the console does not open the app.
- A domain hint on the sign-in form is convenience only; the check is server-side.
- **Done when:** a token from another provider is rejected in a test.

## Phase 7 — Housekeeping
- Do not ship with type errors ignored (`ignoreBuildErrors` and similar). Remove obsolete scripts into a discards folder.
- Automatic dependency alerts on (`dependabot.yml`). Preview deploys protected. Cloud accounts owned by an organisation account, not a personal one. Database backups scheduled.
- **Done when:** a clean build has no ignored errors, and the alert and backup settings are seen on screen.

## Phase 8 — Secrets and the agent
- `.env` and key files are denied to the agent with `permissions.deny` rules (see `agent-setup/claude-settings.example.json`). `.gitignore` and a line in `CLAUDE.md` do not stop an agent: the first protects Git, the second is only an instruction.
- A `Read` deny rule covers the agent's file tools and the common file commands, not every way Bash can open a file. For a real boundary use the sandbox, and keep production keys outside the working folder.
- Never paste tokens into chat: session transcripts stay on disk in plaintext for 30 days by default (`cleanupPeriodDays`).
- **Done when:** `python hooks/check_secrets.py` finds nothing and the deny rules are present in the settings file.

## Report format

One line per phase: `Phase N — done / not applicable (why) / open (what is missing)`, with the command or test that proves it.
