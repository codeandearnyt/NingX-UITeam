# OpenCode

**Harness id:** `opencode`

Reads AGENTS.md and instructions from opencode.jsonc; global skills in ~/.config/opencode/skills/.

## Setup

- Add `AGENTS.md`, `DESIGN-LAW.md` and key `rules/*.md` paths to `opencode.jsonc` `instructions`.
- Global installer: `python scripts/install-harnesses.py --harness opencode --scope global`.
- Project install: `--scope project --project-dir .` copies skills to `.opencode/skills/` and writes a managed `AGENTS.md` block.
- Per-skill adapter: `skills/<name>/assets/ide-adapters/AGENTS.md`.

## Verify

```bash
python scripts/install-harnesses.py --harness opencode --scope global --dry-run
```

The installer copies all 32 skill folders and writes a managed instruction block. Uninstall with `--uninstall`; unrelated files are never edited.
