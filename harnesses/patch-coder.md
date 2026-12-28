# PATCH CODER / Agent Skills catalog

**Harness id:** `patch-coder`

PATCH CODER reads workspace `AGENTS.md` / `CLAUDE.md` files and exposes Agent Skills from `~/.agents/skills/` in its skill catalog.

## Setup

- Global: `python scripts/install-harnesses.py --harness patch-coder --scope global` installs all 37 skills (including `ningx-ui-router`) into `~/.agents/skills/` and writes the managed router block into `~/.agents/AGENTS.md`.
- Project: `python scripts/install-harnesses.py --harness patch-coder --scope project --project-dir <project>` copies all 37 skills into `<project>/.agents/skills/` and writes the router block into `<project>/AGENTS.md`.
- Per-skill adapter: `skills/<name>/assets/ide-adapters/AGENTS.md`.
- Trigger routing is deterministic: `python scripts/route-prompt.py "<prompt>" --json` prints matched languages, bundles, full-skills and all-skill digests.

## Verify

```bash
python scripts/install-harnesses.py --harness patch-coder --scope global --dry-run
```

The catalog entry `ningx-ui-router` carries broad multilingual trigger keywords so UI, motion graphics and design prompts load the router automatically; the router then requires every matched full skill and every remaining skill digest before code.
