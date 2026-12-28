# FAQ

### Is this a copy of NingX-EnggTeam?
It follows the same repository format, but is the UI-focused team. Its 32 skills are the UI/UX, visual, motion, 3D and product-builder library, not the engineering skills. The engineering team's 24 UI-type skills are not reused.

### Where do skills come from?
From the local skill library (read-only), copied into `skills/` with per-IDE adapters generated in `assets/ide-adapters/`. Original skill files and licenses are preserved.

### Does this install anything into my local data automatically?
No. The repository is inert until you run the installer or copy/plugin-install it. Use `--dry-run` and `--home <temp>` to preview installer behavior.

### Do I need Node or a build step?
No. Python 3.8+ is optional for the hooks, installer and verifier. Skills are plain Agent Skills Markdown/folders.

### Are hooks automatic in every harness?
Only where the harness supports equivalent hooks (Claude Code with `hooks/hooks.json`). Everywhere else, follow `AGENTS.md` / `rules/keyword-triggers.md` or run `hooks/ui-guard.py` from a pre-commit hook. See `docs/harnesses.md`.

### Can I add a skill?
Create `skills/<name>/SKILL.md`, add keywords to `references/keyword-triggers.json`, run `python scripts/build-adapters.py`, then `python scripts/verify.py`.

### How do I uninstall?
`python scripts/install-harnesses.py --harness all --scope global --uninstall` (or `--scope project --project-dir ...`). It removes copied NingX-UITeam skill folders and managed blocks only.

### License?
Attribution & No-Rebranding, private repository. Third-party skills remain under their original licenses where present.
