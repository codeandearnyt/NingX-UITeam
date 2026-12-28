# Cursor

**Harness id:** `cursor`

Uses .cursor/rules/*.mdc and .cursor/skills/.

## Setup

- Project rule: copy `.cursor/rules/ningx-uiteam.mdc` into the project; per-skill rules are in `skills/<name>/assets/ide-adapters/cursor-rule.md` (save as `<name>.mdc`).
- Global: `python scripts/install-harnesses.py --harness cursor --scope global` copies skills to `~/.cursor/skills/` and writes `~/.cursor/rules/ningx-uiteam.mdc`.
- Project install: `--scope project --project-dir .` copies skills to `.cursor/skills/`.
- Also keep `AGENTS.md` at root; newer Cursor builds read it.

## Verify

```bash
python scripts/install-harnesses.py --harness cursor --scope global --dry-run
```

The installer copies all 32 skill folders and writes a managed instruction block. Uninstall with `--uninstall`; unrelated files are never edited.
