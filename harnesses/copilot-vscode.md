# GitHub Copilot / VS Code

**Harness id:** `copilot-vscode`

Uses .github/copilot-instructions.md, .github/skills/ and ~/.copilot/skills/.

## Setup

- Project instructions: `.github/copilot-instructions.md`; per-skill adapters: `skills/<name>/assets/ide-adapters/copilot-instructions.md`.
- Global: `python scripts/install-harnesses.py --harness copilot --scope global` copies skills to `~/.copilot/skills/` and `~/.agents/skills/`, writes `~/.copilot/copilot-instructions.md` block.
- Project install copies skills to `.github/skills/` and writes `.github/copilot-instructions.md` block.

## Verify

```bash
python scripts/install-harnesses.py --harness copilot-vscode --scope global --dry-run
```

The installer copies all 32 skill folders and writes a managed instruction block. Uninstall with `--uninstall`; unrelated files are never edited.
