# Contributing

Contributions are welcome! Please keep every addition lightweight, cross-platform, and dependency-free.

## Rules

1. **Zero external runtime dependencies** in `hooks/` and `scripts/` (Python standard library only).
2. **No personal data or hardcoded machine paths** anywhere in templates, skills, or docs.
3. **Verify before opening a PR:**
   ```bash
   python -m unittest discover -s tests -v
   python hooks/check_secrets.py --git
   ```
