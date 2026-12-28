# Changelog

All notable changes to NingX-UITeam. Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions follow [SemVer](https://semver.org/).

**Made by Nitin Sharma.**

---

## [1.1.0] — 2026-12-28

### Added

- **Always-on auto-router** `skills/ningx-ui-router/SKILL.md` with broad multilingual triggers and mandatory routing tiers.
- **Trigger map v2** (`references/keyword-triggers.json` + `references/trigger-bundles.json`): **178 English, 162 Hinglish, 182 Hindi/Devanagari keywords** (50+ per language required and tested), bundles for motion/motion-graphics, 3D/WebGL/shader, GSAP, React Native and production/security.
- **All-skill digests** (`references/digests/*.md`): every one of the 37 skills is represented — matched skills full-load, all remaining skills contribute compact mandatory digests. UI/motion/design prompts never route empty.
- **New skills:** `ningx-ui-router`, `production-readiness`, `security-audit`, `qa-automation`, `motion-graphics` (32 → 37 skills).
- **New scripts:** `scripts/route-prompt.py` (deterministic CLI router for any harness/CI), `scripts/test-triggers.py` + `evals/trigger-cases.json` (trigger regression suite), `scripts/security-scan.py` (secrets, exposed files, dangerous patterns, dependency audit, live headers), `scripts/production-gate.py` (completeness, build/tests, security, optional UI audit → `audit-report.md/json`), `scripts/build-digests.py`.
- **New commands:** `/route-check`, `/audit-security`, `/test-all`, `/ship-production` (7 → 11 workflows).
- **New rule:** `rules/production-readiness.md` (10 → 11 always-loaded rule files); `hooks/ui-guard.py` adds `SEC-EVAL` dynamic code execution block; `hooks/router_core.py` shared routing engine.
- **Harness wiring:** installer adds `patch-coder` target (9 harness ids) and writes the auto-router + production-gate contract; every skill's `SKILL.md` description now carries trigger keywords for Agent Skills discovery; adapters regenerated.
- **CI template:** `templates/ci/production-ci.yml` (lint/typecheck/tests/build, npm audit, gitleaks, Semgrep, production gate, audit artifact upload).
- **Docs:** README/USE/docs updated with auto-router, language counts, bundles, digests, production/security gate and new commands; README animated banners and reel GIF/poster regenerated with 37-skill declarations.
- **Desktop installer 1.1.0:** recognizes all 37 skills including router/production/security/QA/motion-graphics; app tagline 37 skills; rebuild and release v1.1.0.

### Verified

- `python scripts/test-triggers.py` — 151+ checks, all languages >=50 keywords, all skills represented, English/Hinglish/Hindi prompts route correctly.
- `python scripts/verify.py` — 458+ checks (structure, skills, digests, router, guard, production-gate fixtures, installer on throwaway HOME/project).
- Production gate: hardened fixture PASS; vulnerable fixture (secret + eval + placeholder copy) FAIL.
- Desktop typecheck/build/smoke/selftest pass; CI publishes Windows/macOS/Linux installers.

---

## [1.0.0] — 2026-12-28

### Added

- Initial private release: **NingX-UITeam**, a UI/UX design team for AI coding harnesses, in the repository format of NingX-EnggTeam.
- **32 UI skills** from the UI/UX, visual, motion, 3D and product-builder library, copied without modifying local skill data:
  - Core: `ui-ux-pro`, `frontend-design`, `design-taste-frontend`, `glassmorphism`
  - Visual: `color-motion`, `kinetic-typography`, `svg-animation`, `logo-animation`, `isometric-animation`, `scroll-world`
  - Motion: `60fps-animation`, `accessible-animation`, `animation-principles`, `micro-interaction`, `motion-framer`, `motion-background`, `page-transition-animation`, `brand-motion-guidelines`, `particle-system`
  - 3D: `threejs-animation`, `shader-glsl`
  - GSAP: `gsap-core`, `gsap-frameworks`, `gsap-performance`, `gsap-plugins`, `gsap-react`, `gsap-scrolltrigger`, `gsap-timeline`, `gsap-utils`, `gsap-web`
  - Product: `web-artifacts-builder`, `vercel-react-native-skills`
- **Per-skill IDE adapters** in every skill's `assets/ide-adapters/`: `AGENTS.md`, `CLAUDE.md`, `copilot-instructions.md`, `cursor-rule.md`, `windsurfrules.md`.
- **Root harness adapters:** `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursor/rules/ningx-uiteam.mdc`, `.github/copilot-instructions.md`, `.windsurfrules`.
- **12 UI team roles** in `agents/`.
- **10 always-loaded rule files** in `rules/`: design quality, anti-slop, typography, color/material, layout/responsive, motion, accessibility, performance, frontend security and keyword triggers.
- **7 commands** in `commands/`: pick-style, build-page, audit-ui, design-tokens, fix-typography, review-diff, ship-check.
- **Hooks** in `hooks/`: `keyword-trigger.py` (prompt to skill routing), `ui-guard.py` (write-time hard gates), `session-brief.py`, `hooks.json`.
- **Keyword trigger map** `references/keyword-triggers.json` (v1.0.0) + generated Markdown, skills index and checklists.
- **Claude Code plugin and marketplace manifests** (`.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`).
- **Cross-platform installer** `scripts/install-harnesses.py`: project/global install, dry-run, uninstall for `claude-code`, `codex`, `opencode`, `cursor`, `copilot`, `windsurf`, `antigravity`, `generic`.
- **Repository verifier** `scripts/verify.py` and adapter generator `scripts/build-adapters.py`.
- **Per-harness guides** in `harnesses/`, docs in `docs/`, GitHub Actions verification workflow.
- `DESIGN-LAW.md` style directions, design laws and mixing budget; `README.md`, `USE.md`, `LICENSE`, `VERSION`, `CHANGELOG.md`.
- **Electron desktop app** `desktop/`: NingX-UITeam Installer in the same Aqua interface and animation system as the engineering team app. Four operations (Install, Update, Reinstall, Uninstall) wire all 32 UI skills and instruction blocks into detected harnesses. State lives in `~/.ningx-uiteam-desktop`. Windows installer built locally; GitHub Actions `.github/workflows/desktop.yml` builds Windows, macOS and Linux artifacts and publishes the tag release.
- **README parity**: animated SVG banners regenerated by `assets/readme/generate.mjs`; `reel-loop.gif` and `reel-poster.png` re-rendered from the same animation engine with NingX-UITeam declarations; desktop preview screenshot regenerated from the new app; README structure and animations mirror NingX-EnggTeam with UI-team declarations only.

### Verified

- `python scripts/verify.py` — skill frontmatter, adapter coverage, keyword paths, plugin manifests, docs links, hook tests and installer dry-run pass.
- Installer tested against a throwaway HOME and project dir: 32 skills copied into all 8 harness skill dirs; managed blocks written and removed cleanly on uninstall; real local data untouched.
