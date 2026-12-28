# Claude Code

**Harness id:** `claude-code`

Full plugin: skills, agents, commands, rules and hooks.

## Setup

- Plugin install: `claude plugin marketplace add codeandearnyt/NingX-UITeam` then `claude plugin install ningx-uiteam@ningx-ui`.
- Local plugin: `claude --plugin-dir /absolute/path/to/NingX-UITeam`.
- Global skills path: `~/.claude/skills/`; instruction file `~/.claude/CLAUDE.md`.
- Per-skill adapter: `skills/<name>/assets/ide-adapters/CLAUDE.md`.
- Hooks run from `hooks/hooks.json` (keyword routing, session brief, UI guard).

## Verify

```bash
python scripts/install-harnesses.py --harness claude-code --scope global --dry-run
```

The installer copies all 32 skill folders and writes a managed instruction block. Uninstall with `--uninstall`; unrelated files are never edited.
