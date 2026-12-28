# FAQ

### Is this a copy of NingX-EnggTeam?
It follows the same repository format, but is the UI-focused team. Its 37 skills are the UI/UX, visual, motion, 3D and product-builder library, not the engineering skills. The engineering team's 24 UI-type skills are not reused.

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

### Skills trigger nahi ho rahe the — ab kya badla?
`skills/ningx-ui-router` always-on entry hai; `references/keyword-triggers.json` v2 mein 178 English + 162 Hinglish + 182 Hindi keywords, bundles (motion, 3D/shader, GSAP, mobile, production) aur all-skill digests hain. `hooks/keyword-trigger.py` + `scripts/route-prompt.py` same route dete hain; `scripts/test-triggers.py` regression suite hai. Installer har supported harness mein auto-router block + keyword-rich skill descriptions install karta hai.

### Production ready kaise prove hota hai?
`python scripts/production-gate.py --target <project> [--url <url>] --out audit-report` — completeness, build/tests, security scan aur UI audit (Playwright available ho toh). `audit-report.md/json` mein per-gate PASS/FAIL/NOT VERIFIED evidence. FAIL ya required NOT VERIFIED par production-ready claim allowed nahi.
