---
name: diagnosing-bugs
description: Evidence-driven debugging loop for hard bugs, flaky behavior, and performance regressions. Use when something breaks, throws, fails intermittently, or runs slow.
---

# Diagnosing Bugs

Follow these phases in order; skip a phase only when explicitly justified.

1. **Reproduce reliably:** Capture the exact command, inputs, environment, and observed failure before reading unrelated code.
2. **Isolate the boundary:** Narrow the failure to a specific layer, module, or commit (`git bisect` / targeted logging / timing) instead of guessing causes.
3. **Write a failing test (RED):** Encode the bug in a minimal automated test and verify it fails for the exact reported reason.
4. **Apply the smallest complete fix (GREEN):** Fix root cause, not symptoms; preserve existing validation and error boundaries.
5. **Verify & check regressions:** Run the new test plus the full relevant suite (`verification-loop`), and record dead ends if multiple hypotheses failed so they are never retried.
