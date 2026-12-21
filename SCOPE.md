# Scope

Agent Ops Kit is small on purpose. Ideas are welcome and each one is judged against this bar.

## What stays open

An issue stays open if it clears both parts:

1. **An observed failure.** Something that went wrong in a real session: what you ran, what happened, what you expected. "It would be nicer if…" does not clear this.
2. **It fits the kit.** Plain Markdown and the Python standard library, no framework, no background process, no hidden model calls.

## What the kit will not do

- Become a framework, or add third-party dependencies to the hooks.
- Add a skill that can already be composed from the existing ones.
- Add a branch for a single harness or a tweak for one person's workflow. That belongs in your own `AGENTS.md` or in a fork.
- Promise that the guard hook is a sandbox. It is a safety net (see the Limits section of the README).

Questions go to GitHub Discussions or an issue labelled `question`. Format inspired by the `SCOPE.md` in [mattpocock/skills](https://github.com/mattpocock/skills).
