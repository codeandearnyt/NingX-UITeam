# Antigravity / Gemini

**Harness id:** `antigravity-gemini`

Uses GEMINI.md / AGENTS.md and global skill dirs.

## Setup

- Project: keep `GEMINI.md` and/or `AGENTS.md` at root; per-skill adapters: `skills/<name>/assets/ide-adapters/AGENTS.md`.
- Global: `python scripts/install-harnesses.py --harness antigravity --scope global` copies skills to `~/.gemini/config/skills/` and `~/.agents/skills/`, writes `~/.gemini/AGENTS.md` block.
- Project install copies skills to `.agents/skills/` and writes `GEMINI.md` block.

## Verify

```bash
python scripts/install-harnesses.py --harness antigravity-gemini --scope global --dry-run
```

The installer copies all 32 skill folders and writes a managed instruction block. Uninstall with `--uninstall`; unrelated files are never edited.
