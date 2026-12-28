<div align="center">

<img src="assets/readme/masthead.svg" alt="NingX-UITeam — senior UI/UX design team. Works with Claude Code, Codex, OpenCode, Cursor, Copilot, Windsurf, Antigravity and more on Windows, macOS and Linux." width="100%" />

<img src="assets/readme/typing.svg" alt="37 skills, 12 roles, one guard" width="100%" />

<br />

[![Version](https://img.shields.io/badge/version-1.1.0-2b7fd4?style=for-the-badge&labelColor=06111c)](CHANGELOG.md)
[![Roles](https://img.shields.io/badge/roles-12-5aa7e9?style=for-the-badge&labelColor=06111c)](agents)
[![Skills](https://img.shields.io/badge/skills-37-a9d8f8?style=for-the-badge&labelColor=06111c)](references/skills-index.md)
[![Platforms](https://img.shields.io/badge/win%20·%20macos%20·%20linux-1c66b8?style=for-the-badge&labelColor=06111c)](desktop)
[![License](https://img.shields.io/badge/license-no--rebranding-c02b2b?style=for-the-badge&labelColor=06111c)](LICENSE)

<br />

<img src="assets/readme/divider.svg" alt="" width="100%" />

</div>

<br />

<table>
<tr>
<td width="260" align="center" valign="middle">

<img src="assets/readme/author.svg" alt="Nitin Sharma" width="230" />

**Nitin Sharma**
<sub>Developer & maintainer</sub>

[![GitHub](https://img.shields.io/badge/@codeandearnyt-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/codeandearnyt)

</td>
<td valign="middle">

### A senior UI/UX design team for AI coding harnesses — auto-routed, production-gated

Twelve UI roles. Thirty-seven loadable skills: UI/UX, visual, motion, GSAP, 3D, motion graphics, production, security, QA and the auto-router. Eleven always-loaded rule files. Keyword triggers that load the right skill from the prompt's own words. One write-time guard that blocks the mechanical violations before they land on disk. Every skill ships five IDE adapters; the keyword-rich auto-router triggers on English, Hinglish and Hindi prompts; the cross-platform installer wires nine harness targets.

The point is not to describe good web work. **The point is to make a model produce it, and to fail the build when it doesn't.**

**[Read the manual →](USE.md)**

</td>
</tr>
</table>

<div align="center">
<img src="assets/readme/divider.svg" alt="" width="100%" />
</div>

## Watch the reel

<div align="center">

<a href="assets/readme/reel-loop.gif">
<img src="assets/readme/reel-loop.gif" alt="NingX-UITeam — the reel, playing" width="100%" />
</a>

**The reel, playing.** Install, the 37 skills, the twelve roles, the eleven rules, the auto-router, the production gate, and one command — rendered from the same animation engine as the engineering team repo.<br>
<sub>[poster](assets/readme/reel-poster.png) · [animation source](assets/readme/reel.html)</sub>

</div>

<div align="center">
<img src="assets/readme/divider.svg" alt="" width="100%" />
</div>

## Contents

| Understand | Use | Build |
|:---|:---|:---|
| [Watch the reel](#watch-the-reel)<br>[The 30-second version](#the-30-second-version)<br>[The problem this solves](#the-problem-this-solves)<br>[What is inside](#what-is-inside)<br>[The ten non-negotiables](#the-ten-non-negotiables) | [Install](#install)<br>[Desktop app](#desktop-app)<br>[Use](#use)<br>[The mixing rule](#the-mixing-rule) | [The anti-slop gate](#the-anti-slop-gate)<br>[The guard](#the-guard)<br>[The precedence order](#the-precedence-order)<br>[Works with](#works-with) |

<div align="center">
<img src="assets/readme/divider.svg" alt="" width="100%" />
</div>

## The 30-second version

Three questions, answered before any code exists.

1. **What kind of UI is this?** One structural style direction plus at most one surface treatment from `DESIGN-LAW.md`. Product-led, Editorial, Bento, Layered Dark, Glass, Kinetic, WebGL and more — each with a clear job and a failure mode.
2. **Which role owns the decision?** One of 12 UI roles. Palette and material belong to `color-material-designer`. Type roles and measure belong to `typography-lead`. Composition belongs to `layout-responsive-engineer`. No role answers outside its remit.
3. **Did it pass?** Ten hard gates, a 100-point rubric, a WCAG 2.2 AA pass, widths 320–1440, reduced motion, and a write-time guard that exits `2` on the mechanical violations.

A page that cannot answer question one does not get built. That single rule removes most of the convergence.

```bash
git clone https://github.com/codeandearnyt/NingX-UITeam
cd NingX-UITeam
claude plugin marketplace add "$PWD"
claude plugin install ningx-uiteam@ningx-ui
```

Not on Claude Code? [Paste `AGENTS.md` instead.](#works-with)

<div align="center">
<img src="assets/readme/divider.svg" alt="" width="100%" />
</div>

## The problem this solves

Given no direction, generated interfaces converge. The same dark gradient hero, the same three feature cards, the same Inter at 16px, the same `border-radius: 12px`, the same *"Elevate your workflow."*

That convergence is not a model failure. It is a **direction failure**. Nothing in the prompt said *what kind of page this is*, so the model produced the average of every page it has seen.

This repo fixes it at three layers:

| Layer | Mechanism | When it acts |
|---|---|---|
| **Rules** | `AGENTS.md` + `rules/*.md` loaded every session | Before any code is written |
| **Triggers** | Keyword map in `rules/keyword-triggers.md` + `hooks/keyword-trigger.py` on `UserPromptSubmit` | The moment the prompt lands |
| **Skills** | `skills/*/SKILL.md` loaded on demand, with per-IDE adapters | While the work is happening |
| **Guard** | `hooks/ui-guard.py` on `PreToolUse` | At the moment of the write |

Plus twelve UI roles that own specific decisions, and eleven commands that run the workflows.

Here is the same request run twice.

| | Without direction | With this repo |
|---|---|---|
| **Hero** | Dark gradient, *"Elevate your workflow"* | Product-led composition with one glass surface moment, copy naming the product |
| **Feature row** | Three identical cards: icon, heading, two lines | Composition chosen by content weight — or no row at all |
| **Type** | Inter 16px, five ad-hoc sizes | Sora + Manrope, one clamp scale, a 62ch measure |
| **Color** | One accent, hex literals inside components | Semantic tokens only, contrast measured on every pair |
| **Motion** | `transition: all .3s`, a fade on every scroll | One motivated moment, reduced-motion tiering, compositor-only |
| **"Done"** | *"Looks good to me"* | `LCP 1.2s · CLS 0.00 · INP 60ms · hard gates PASS` |

<div align="center">
<img src="assets/readme/divider.svg" alt="" width="100%" />
</div>

## What is inside

```
AGENTS.md                 the constitution — every skill and agent inherits it
DESIGN-LAW.md             style directions, laws and the mixing budget
VERSION                   1.1.0

agents/                   12 UI roles
  ui-ux-director           Design Read, dials, style direction, final verdict
  design-system-engineer   tokens, themes, primitives, variants
  typography-lead          font roles, scale, measure, fallback metrics, loading
  color-material-designer  palette, contrast, surfaces, glass/neumorphism
  layout-responsive-engineer  grid, hero, breakpoints, touch, reflow
  component-systems-engineer  inventory, state matrix, forms, dialogs, tables
  motion-designer          purpose, easing, choreography, reduced motion, FPS
  webgl-creative-engineer  Three.js, shaders, particles, canvas budgets
  accessibility-lead       WCAG 2.2 AA, keyboard, focus, zoom, screen readers
  performance-engineer     LCP, CLS, INP, images, fonts, bundles
  content-designer         labels, CTA copy, errors, trust, anti-slop copy
  qa-lead                  width ladder, states, keyboard, evidence, verdict

skills/                   37 skills — UI/UX, visual, motion, 3D, production, security, QA and router
  ningx-ui-router          ALWAYS-ON multilingual entry router (full + all-skill digests)
  ui-ux-pro                core workflow, dials, hard gates, 100-point rubric
  production-readiness     definition of done, CI, env, headers, production gate
  security-audit            secrets, deps, SAST, auth/RBAC, headers, OWASP scan
  qa-automation             test matrix, Playwright, axe, Lighthouse, audit report
  motion-graphics           motion graphics direction, storyboard, kinetic type, export
  frontend-design          distinctive art direction and typography
  design-taste-frontend    anti-slop landing pages and redesigns
  glassmorphism            glass surfaces, fallback, reduced transparency
  color-motion             OKLCH palettes, gradients, color interpolation
  kinetic-typography · svg-animation · logo-animation · isometric-animation
  scroll-world             scroll-scrubbed cinematic pages
  60fps-animation · accessible-animation · animation-principles
  micro-interaction · motion-framer · motion-background · page-transition-animation
  brand-motion-guidelines · particle-system
  threejs-animation · shader-glsl
  gsap-core · gsap-frameworks · gsap-performance · gsap-plugins · gsap-react
  gsap-scrolltrigger · gsap-timeline · gsap-utils · gsap-web
  web-artifacts-builder · vercel-react-native-skills
  Each skill ships assets/ide-adapters/ for AGENTS, CLAUDE, Copilot, Cursor, Windsurf

rules/                    11 always-loaded files
  design-quality.md        direction, sequence, state floor, evidence
  anti-slop.md             the banned patterns list
  typography.md            roles, scale, display, loading, fallback
  color-material.md        tokens, contrast, dark/light, glass, neumorphism
  layout-responsive.md     spacing, grid, hero, breakpoints, reflow
  motion.md                purpose, timing, compositor-only, reduced motion
  accessibility.md         WCAG 2.2 AA, keyboard, focus, forms, zoom
  performance.md           Core Web Vitals, images, fonts, delivery
  frontend-security.md     XSS, secrets, forms, headers, dependencies
  production-readiness.md  definition of done, CI, env, headers, production gate
  keyword-triggers.md      keyword → skill routing, mandatory load on match

hooks/
  hooks.json               PreToolUse + SessionStart + UserPromptSubmit wiring
  ui-guard.py              blocks the mechanical violations, exit 2
  session-brief.py         prints the roster, skill index and keyword summary
  keyword-trigger.py       injects matching SKILL.md paths when the prompt names a keyword

commands/                 11 workflows
  /pick-style              one recommendation with a reason and rejected alternatives
  /build-page              Design Read → tokens → build → states → numbers
  /audit-ui                prioritized findings + hard gates + rubric score
  /design-tokens           color, type, space, radius, motion tokens
  /fix-typography          roles, scale, wrapping, loading and fallbacks
  /review-diff             rules/skills review of changed UI files
  /ship-check              every hard gate, SHIP or DO-NOT-SHIP
  /route-check             multilingual router + full/digest coverage check
  /audit-security          secrets, deps, SAST, auth/RBAC, headers audit
  /test-all                full QA matrix + production-gate report
  /ship-production         completeness + build/tests + QA + security -> verdict

references/
  skills-index.md          all 37 skills by group with links
  keyword-triggers.md      keyword → skill map, examples, per-harness wiring
  keyword-triggers.json    v2 machine map: 178 EN + 162 Hinglish + 181 Hindi keywords, bundles, every skill
  trigger-bundles.json     domain bundles and baseline
  digests/                 compact mandatory digest for all 37 skills
  checklists.md            copy-paste gates for every stage

docs/                      install.md · harnesses.md · commands.md · faq.md
harnesses/                 one guide per IDE / coding agent
desktop/                   NingX-UITeam Installer — Electron app for Windows/macOS/Linux
scripts/                   install-harnesses.py · verify.py · build-adapters.py · build-digests.py · route-prompt.py · test-triggers.py · security-scan.py · production-gate.py · guard-staged.py
```

<div align="center">
<img src="assets/readme/divider.svg" alt="" width="100%" />
</div>

## The ten non-negotiables

Enforced by the guard where mechanically possible, by review where not.

1. **No hex literal in a component.** Semantic tokens only. Raw color lives in the token layer.
2. **No `outline: none`** without a visible replacement focus style.
3. **No image without `alt`.**
4. **No `transition: all`.** Name the properties.
5. **No animation without a `prefers-reduced-motion` path** in CSS and JS.
6. **No form input without an associated label.**
7. **No more than two style treatments per page** — one structural, one surface.
8. **No emoji as icons** in serious UI; no placeholder copy, no `href="#"`.
9. **No banned marketing copy** — elevate, unlock, seamless, empower, lorem ipsum, Acme, Jane Doe and the rest.
10. **No "done" without a check.** Evidence, not adjectives.

<div align="center">
<img src="assets/readme/divider.svg" alt="" width="100%" />
</div>

## Install

### Claude Code

```bash
claude plugin marketplace add codeandearnyt/NingX-UITeam
claude plugin install ningx-uiteam@ningx-ui
```

Everything loads: agents, skills, rules, commands, hooks.

### Everything else

Codex, OpenCode, Cursor, Copilot, Windsurf, Antigravity, Qoder, or any harness that accepts a system prompt — see [`docs/install.md`](docs/install.md) and [`docs/harnesses.md`](docs/harnesses.md).

The short version: paste `AGENTS.md` and `rules/keyword-triggers.md` into the system prompt, and paste the matched `skills/<name>/SKILL.md` when its keyword appears in the prompt. Or run `python scripts/install-harnesses.py --harness all --scope global` to wire every detected harness. See [`docs/install.md`](docs/install.md) and [`docs/harnesses.md`](docs/harnesses.md).

<div align="center">
<img src="assets/readme/divider.svg" alt="" width="100%" />
</div>

## Desktop app

If you would rather click than type. One Aqua window, the same on Windows, macOS, and Linux.

<div align="center">
<img src="assets/readme/desktop.png" alt="NingX-UITeam Installer — Aqua interface" width="720" />
</div>

Four buttons — **Install**, **Update**, **Reinstall**, **Uninstall**. It clones this repo into `~/.ningx-uiteam-desktop`, copies all 37 skills into every detected harness's skill directory, writes the keyword rules into its global instructions, and registers the Claude Code plugin when the CLI is present. Update pulls from GitHub on every press and re-wires every harness.

```bash
cd desktop
npm install
npm run build
npm start
```

Build the installers with `npm run dist:win`, `dist:mac`, or `dist:linux`. CI builds all three on a tag push.

**[Download the installer →](https://github.com/codeandearnyt/NingX-UITeam/releases/latest)** — `.exe`, `.dmg` (Intel + Apple Silicon), `.AppImage`, `.deb`.

<div align="center">
<img src="assets/readme/divider.svg" alt="" width="100%" />
</div>

## Keyword triggers

The prompt names the skill. Every `SKILL.md` description ends with its trigger keywords, and `rules/keyword-triggers.md` carries the keyword → path map in every session.

```
make a website for me in glassmorphism UI
  → skills/glassmorphism/SKILL.md         (matched: glassmorphism, glass ui, frosted glass)
  → baseline: ui-ux-pro, frontend-design, design-taste-frontend

build in 60fps with reduced motion
  → skills/60fps-animation/SKILL.md       (matched: 60fps, 60 fps)
  → skills/accessible-animation/SKILL.md  (matched: reduced motion)
```

Claude Code runs `hooks/keyword-trigger.py` on every prompt and injects the matched paths automatically. Every other harness reads the same map from `AGENTS.md` + `rules/keyword-triggers.md`. Full map: [`references/keyword-triggers.md`](references/keyword-triggers.md).

<div align="center">
<img src="assets/readme/divider.svg" alt="" width="100%" />
</div>

## Auto-router, languages and all-skill digests

`skills/ningx-ui-router` is the always-on entry skill. It loads on any UI, motion, motion graphics, animation, design or production prompt and routes deterministically:

```bash
python scripts/route-prompt.py "motion graphics wala hero banao" --json
```

- **178 English · 162 Hinglish · 182 Hindi/Devanagari keywords** (50+ per language, enforced by `scripts/test-triggers.py`).
- **Bundles:** UI baseline, motion/motion-graphics, 3D/WebGL/shader, GSAP, React Native, production & security.
- **Baseline full-load:** `ui-ux-pro`, `frontend-design`, `design-taste-frontend`, `accessible-animation`, `60fps-animation`, `production-readiness`, `security-audit`, `qa-automation` + router.
- **All 37 skills represented:** matched skills load full; every remaining skill's compact digest under `references/digests/` is mandatory context. Broad prompts never return empty.
- **Harness wiring:** hook/router for Claude Code; auto-router block + keyword-rich skill descriptions for Codex, OpenCode, Cursor, Copilot, Windsurf, Antigravity, PATCH CODER and generic clients via `scripts/install-harnesses.py`.

## Production and security gate

No product is called production-ready without evidence:

```bash
python scripts/production-gate.py --target <project> [--url <url>] --out audit-report
```

It runs completeness (no TODO/lorem/placeholder/dead links), build/typecheck/lint/tests, `scripts/security-scan.py` (secrets, exposed files, dangerous patterns, dependency audit, live headers) and optional Playwright UI audit, then writes `audit-report.md` + `audit-report.json`.

- Statuses: `PASS`, `FAIL`, `NOT VERIFIED`, `NOT APPLICABLE`.
- Any FAIL secret, high/critical vulnerability, broken build/test, accessibility blocker, overflow or placeholder copy = **NO-SHIP**.
- Tools unavailable -> `NOT VERIFIED`, never faked as PASS.
- New skills: `production-readiness`, `security-audit`, `qa-automation`; new commands: `/audit-security`, `/test-all`, `/ship-production`, `/route-check`; CI template: `templates/ci/production-ci.yml`.

## Use

```
/pick-style  pricing page for a dev tool, three tiers, annual toggle

  RECOMMENDATION — /pricing
  Structural: Product-led
  Surface:    subtle aurora, hero band only
  Reason:     three tiers is a small, comparable set; a calm product-led frame
              lets the comparison carry the design
  Cost:       needs genuinely sparse content — dies with filler
  Rejected:   Bento (cells would be arbitrary), Kinetic (too loud for pricing)

  Load: skills/ui-ux-pro, skills/frontend-design, skills/design-taste-frontend
```

```
/build-page  pricing page, three tiers, annual toggle

  ... Design Read, dials, tokens, states, responsive, verification ...

  PAGE: /pricing
  Style: Product-led (structural) + subtle aurora surface
  Anti-slop: PASS
  LCP 1.2s · CLS 0.00 · INP 60ms · hard gates PASS
  Widths checked: 320 / 390 / 768 / 1280 / 1440
  Keyboard: pass · Reduced motion: pass
```

```
/ship-check  pricing

  Hard gates:      PASS (0 fail)
  Rubric:          92 / 100
  Anti-slop:       PASS
  Accessibility:   PASS (keyboard + contrast + labels + zoom)
  Performance:     LCP 1.2s · CLS 0.00 · INP 60ms
  Responsive:      PASS (5 widths + 200% zoom)
  Reduced motion:  PASS

  VERDICT: SHIP
```

<div align="center">
<img src="assets/readme/divider.svg" alt="" width="100%" />
</div>

## The mixing rule

Two style treatments maximum. One structural, one surface.

| Valid | Why |
|---|---|
| `Bento` + subtle aurora hero band | Aurora as atmosphere above a modular tile grid |
| `Swiss / Minimal` + one kinetic heading | One type moment inside a restrained grid |
| `Layered Dark` + glass sticky nav | Glass nav over a dark product surface |
| `Editorial` + SVG line illustrations | Drawn diagrams inside a type-led reading layout |

| Invalid | Why |
|---|---|
| `Neumorphism` + `Glass` | Opposite light/material models |
| `Material-inspired` + `Clay` | Two competing depth systems |
| `Brutalist` + anything | Brutalism is the absence of style |
| `Swiss / Minimal` + `Bento` | Two structural systems fighting |

<div align="center">
<img src="assets/readme/divider.svg" alt="" width="100%" />
</div>

## The anti-slop gate

Ten hard gates plus a 100-point rubric. A single hard-gate failure blocks the ship.

**UX & IA 20 · Visual craft 20 · Typography 15 · Accessibility 15 · Motion 10 · Responsive 10 · Performance 5 · Content 5**

Hard gates: keyboard trap or unreachable primary action · missing focus indicator · contrast failure · horizontal overflow · broken empty/loading/error state · console error or broken asset · unhandled non-trivial motion · lorem/placeholder identity · destructive action without confirm/undo · no evidence.

The most reliable single detector:

> Are there three identical cards in a row, each with an icon, a heading, and two lines of text?

If yes: do those three things genuinely have equal importance and equal shape? If the answer is not an immediate yes, the row is a default, not a decision.

<div align="center">
<img src="assets/readme/divider.svg" alt="" width="100%" />
</div>

## The guard

`hooks/ui-guard.py` runs on every write and exits `2` on a violation. Verified against these cases:

| Input | Result |
|---|---|
| `<img src="a.png">` | blocked — A11Y-ALT |
| `<img src="a.png" alt="Product">` | allowed |
| `.x{transition:all .3s}` | blocked — PERF-01 |
| `.x{outline:none}` | blocked — A11Y-FOCUS |
| `<label for="email">Email</label><input id="email" type="email">` | allowed |
| `<input type="text" name="email">` | blocked — A11Y-LABEL |
| `<h1>Elevate your workflow</h1>` | blocked — SLOP-01 |
| `README.md` with a banned phrase plus `<img>` | allowed — docs are not checked |
| `app.js` with a hardcoded token pattern | blocked — SEC-SECRET |

An internal error in the guard returns `0`. A guard bug must never break a session.

The guard profile is controlled by `NINGX_UI_GUARD_PROFILE` (`minimal` / `standard` / `strict`) or the plugin `hook_profile` option. See [`USE.md` §9](USE.md) and [`hooks/README.md`](hooks/README.md).

<div align="center">
<img src="assets/readme/divider.svg" alt="" width="100%" />
</div>

## The precedence order

```
AGENTS.md          the constitution
DESIGN-LAW.md      style directions, laws and mixing budget
rules/             the always-loaded rules
skills/            the on-demand detail
agents/            the role definitions
```

A rule never overrides the constitution. A skill never overrides a rule. An agent never overrides a skill.

<div align="center">
<img src="assets/readme/divider.svg" alt="" width="100%" />
</div>

## Works with

<div align="center">

<img src="assets/readme/marks.svg" alt="Works with Claude Code, Codex, OpenCode, Cursor, Copilot on Windows, macOS and Linux" width="100%" />

</div>

| Harness | Constitution | Skills | Rules | Commands | Hooks |
|---|---|---|---|---|---|
| **Claude Code** | auto | auto | auto | auto | auto |
| **Codex** | auto | reference the path | reference the path | — | — |
| **OpenCode** | auto | reference the path | via `instructions` | yes | — |
| **Cursor** | `.cursor/rules` | reference the path | convert to `.mdc` | — | — |
| **Copilot** | `.github/copilot-instructions.md` | reference the path | reference the path | — | — |
| **Windsurf · Antigravity · Qoder** | auto | reference the path | reference the path | — | — |
| **Anything else** | paste | paste | paste | — | run by hand |

"Auto" means the harness reads the file from the repo root with no configuration. Per-harness setup is in [`docs/harnesses.md`](docs/harnesses.md) and [`harnesses/`](harnesses).

Three things do not transfer automatically: hooks, slash commands and subagent spawning depend on the harness. Everything else — the constitution, the 37 skills, the rules, the agents and the per-skill IDE adapters — is portable text. The installer wires eight harness ids: `claude-code`, `codex`, `opencode`, `cursor`, `copilot`, `windsurf`, `antigravity`, `generic`.

<div align="center">
<img src="assets/readme/divider.svg" alt="" width="100%" />
</div>

## What this is not

- Not a component library. It ships no npm package.
- Not a template. Every scaffold is a starting point that names its type and its tokens.
- Not a replacement for taste. It removes the defaults so the choice is visible; the choice is still yours.

<div align="center">
<img src="assets/readme/divider.svg" alt="" width="100%" />
</div>

## Contributing

The repo is opinionated on purpose, so the useful contributions are narrow:

- **A new UI skill.** Add `skills/<name>/SKILL.md` with real craft, references and a self-check. Register its keywords in `references/keyword-triggers.json`, run `python scripts/build-adapters.py`, then `python scripts/verify.py`.
- **A guard rule.** Add the check to `hooks/ui-guard.py`, a test case to `scripts/verify.py`, and a row to [`hooks/README.md`](hooks/README.md).
- **A harness adapter.** Add a row to [`docs/harnesses.md`](docs/harnesses.md), a guide in `harnesses/`, and the target in `scripts/install-harnesses.py`.
- **A correction.** Open an issue with the input, the expected result, and the actual result.

Read [`AGENTS.md`](AGENTS.md) before opening a pull request — it is the standard the review applies.

<div align="center">
<img src="assets/readme/divider.svg" alt="" width="100%" />
</div>

## License

**NingX-UITeam License v1.0 — Attribution & No-Rebranding (Private Repository Edition).**

This is a private repository for authorized collaborators. You can use, modify and build client work with the skills and agents; third-party skills remain under their original licenses inside their folders.

You cannot rebrand it, remove **"Made by Nitin Sharma"**, or publish a derivative under a different project name without written permission.

Full terms in [`LICENSE`](LICENSE).

<br />

<div align="center">

### If this saved you a redesign

A star is the only signal that tells the next person this was worth the read.

<a href="https://github.com/codeandearnyt/NingX-UITeam"><img src="https://img.shields.io/badge/star%20this%20repo-2b7fd4?style=for-the-badge&labelColor=06111c&logo=github&logoColor=white" alt="Star NingX-UITeam on GitHub" /></a>
<a href="https://github.com/codeandearnyt/NingX-UITeam/releases/latest"><img src="https://img.shields.io/badge/download-installer-5aa7e9?style=for-the-badge&labelColor=06111c" alt="Download the desktop installer" /></a>

</div>

<br />

<div align="center">

<img src="assets/readme/signoff.svg" alt="Made by Nitin Sharma" width="100%" />

<sub>Built by <a href="https://github.com/codeandearnyt">Nitin Sharma</a> · the animated banners are generated by <a href="assets/readme/generate.mjs"><code>assets/readme/generate.mjs</code></a></sub>

</div>
