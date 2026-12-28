# Codex

**Harness id:** `codex`

Reads AGENTS.md from the repo root and global Agent Skills from ~/.agents/skills/.

## Setup

- Project root: keep `AGENTS.md` in the project; reference `skills/<name>/SKILL.md` when needed.
- Global: `python scripts/install-harnesses.py --harness codex --scope global` copies 32 skills to `~/.agents/skills/` and writes `.codex/AGENTS.md` block.
- Per-skill adapter: `skills/<name>/assets/ide-adapters/AGENTS.md`.
- Flat prompt alternative: paste `AGENTS.md` and the matched skill file.

## Verify

```bash
python scripts/install-harnesses.py --harness codex --scope global --dry-run
```

The installer copies all 32 skill folders and writes a managed instruction block. Uninstall with `--uninstall`; unrelated files are never edited.
