# Install NingX-UITeam

**Made by Nitin Sharma** · Private repository

No build step. Requirements: Python 3.8+ for hooks/installer; Markdown for everything else.

## What is in the box

```text
NingX-UITeam/
  AGENTS.md              constitution
  DESIGN-LAW.md          styles, laws and mixing budget
  CLAUDE.md / GEMINI.md  root adapters
  .claude-plugin/        Claude Code plugin + marketplace
  agents/                12 UI roles
  skills/                37 skills + assets/ide-adapters/ in each
  rules/                 11 always-loaded rules
  commands/              11 workflows
  hooks/                 keyword router, session brief, UI guard
  references/            keyword map, skills index, checklists
  docs/                  install / harnesses / commands / faq
  harnesses/             per-harness guides
  scripts/               installer, verifier, adapter/digest builders, router, trigger evals, security scanner, production gate
  templates/ci/          production CI workflow template
```

## Option A — Claude Code plugin

```bash
claude plugin marketplace add codeandearnyt/NingX-UITeam
claude plugin install ningx-uiteam@ningx-ui
claude plugin list
```

Or local: `claude --plugin-dir /absolute/path/to/NingX-UITeam`.

## Option B — installer for every harness

```bash
python scripts/install-harnesses.py --list
python scripts/install-harnesses.py --harness all --scope global --dry-run
python scripts/install-harnesses.py --harness all --scope global
python scripts/install-harnesses.py --harness all --scope project --project-dir /path/to/project
python scripts/install-harnesses.py --harness all --scope global --uninstall
```

Use `--home <temp>` with a throwaway directory to test without touching real local data.

## Option C — copy

- Copy `AGENTS.md` into the project root.
- Copy all `skills/*/` folders into the harness's skills directory (common: `.agents/skills/`, `.claude/skills/`, `.cursor/skills/`, `.github/skills/`).
- Use the root adapter (`.cursor/rules/ningx-uiteam.mdc`, `.github/copilot-instructions.md`, `.windsurfrules`, `CLAUDE.md`, `GEMINI.md`) or the per-skill `assets/ide-adapters/` files.

## Verify

```bash
python scripts/verify.py
python hooks/keyword-trigger.py  # reads stdin; see hooks/README.md
```

## Requirements

- Python 3.8+ for `hooks/*.py` and `scripts/*.py`.
- Nothing else. Skills, rules, agents and adapters are plain Markdown plus assets where the individual skill needs them.
