# Changelog

All notable changes to NingX-UITeam. Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions follow [SemVer](https://semver.org/).

**Made by Nitin Sharma.**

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

### Verified

- `python scripts/verify.py` — skill frontmatter, adapter coverage, keyword paths, plugin manifests, docs links, hook tests and installer dry-run pass.
- Installer tested against a throwaway HOME and project dir: 32 skills copied into all 8 harness skill dirs; managed blocks written and removed cleanly on uninstall; real local data untouched.
