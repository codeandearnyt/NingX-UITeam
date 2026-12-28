# Windsurf

**Harness id:** `windsurf`

Uses .windsurfrules / global_rules.md and ~/.agents/skills/.

## Setup

- Project rules: copy `.windsurfrules`; per-skill adapters: `skills/<name>/assets/ide-adapters/windsurfrules.md`.
- Global: `python scripts/install-harnesses.py --harness windsurf --scope global` copies skills to `~/.agents/skills/` and writes a compact block into `~/.codeium/windsurf/memories/global_rules.md`.
- Project install copies skills to `.agents/skills/` and writes `.windsurfrules` block.

## Verify

```bash
python scripts/install-harnesses.py --harness windsurf --scope global --dry-run
```

The installer copies all 32 skill folders and writes a managed instruction block. Uninstall with `--uninstall`; unrelated files are never edited.
