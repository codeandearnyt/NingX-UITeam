# Cline / Roo Code / Qoder / any Agent Skills client

**Harness id:** `generic`

Use AGENTS.md plus a skills directory; paste SKILL.md if your tool has no skills support.

## Setup

- Copy `AGENTS.md` into the project root or system prompt.
- Copy selected folders from `skills/` into the tool's skills directory (many use `.agents/skills/`).
- Global install: `python scripts/install-harnesses.py --harness generic --scope global` copies to `~/.agents/skills/` and writes `~/.agents/AGENTS.md` block.
- Project install: `--scope project --project-dir .` copies to `.agents/skills/` and writes `AGENTS.md` block.
- Each skill also ships `assets/ide-adapters/AGENTS.md` for paste-ready instructions.

## Verify

```bash
python scripts/install-harnesses.py --harness generic --scope global --dry-run
```

The installer copies all 32 skill folders and writes a managed instruction block. Uninstall with `--uninstall`; unrelated files are never edited.
