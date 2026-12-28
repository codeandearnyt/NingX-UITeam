<div align="center">

<img src="assets/readme/masthead.svg" alt="NingX-UITeam - a UI/UX design team for AI coding harnesses" width="100%" />

<br />

[![Version](https://img.shields.io/badge/version-1.0.0-2b7fd4?style=for-the-badge&labelColor=06111c)](CHANGELOG.md)
[![Skills](https://img.shields.io/badge/skills-32-5aa7e9?style=for-the-badge&labelColor=06111c)](references/skills-index.md)
[![Roles](https://img.shields.io/badge/roles-12-a9d8f8?style=for-the-badge&labelColor=06111c)](agents)
[![Harnesses](https://img.shields.io/badge/ides%20%26%20agents-8%2B-1c66b8?style=for-the-badge&labelColor=06111c)](docs/harnesses.md)
[![License](https://img.shields.io/badge/license-attribution%20%26%20no--rebranding-c02b2b?style=for-the-badge&labelColor=06111c)](LICENSE)

<br />

**Made by Nitin Sharma**

</div>

<br />

## A senior UI/UX team for AI coding harnesses

NingX-UITeam packages 32 UI/UX, visual, motion, 3D and frontend craft skills for **Claude Code, Codex, OpenCode, Cursor, GitHub Copilot / VS Code, Windsurf, Antigravity / Gemini, Cline, Roo Code** and any agent that reads Markdown.

It is built in the same repository format as [NingX-EnggTeam](https://github.com/codeandearnyt/NingX-EnggTeam): a constitution, roles, rules, skills, commands, hooks, keyword triggers, a write-time guard and per-IDE adapters. The skills here are the UI team's own; the engineering team's skill content is not reused.

The point is not to describe good design. **The point is to make a model read the brief, name a direction, choose a real token system, build the full state matrix, and prove it passes the accessibility, responsive and performance checks before saying done.**

- **32 loadable skills** — core UI/UX, visual design, motion/GSAP, Three.js/GLSL and product builders
- **12 UI roles** — director, typography, color/material, layout, components, motion, WebGL, accessibility, performance, content, QA, review
- **10 always-loaded rule files** — design quality, anti-slop, type, color, layout, motion, accessibility, performance, security, keyword triggers
- **7 workflow commands** — pick style, build page, audit UI, design tokens, fix typography, review diff, ship check
- **3 hooks** — keyword-to-skill routing, session brief, write-time UI guard
- **Every skill ships 5 IDE adapters** — `AGENTS.md`, `CLAUDE.md`, `.github/copilot-instructions.md`, Cursor `.mdc`, `.windsurfrules`
- **Cross-platform Python installer** — wires all skills and the instruction block into every supported harness, project-level or global, with uninstall

## What is inside

```text
NingX-UITeam/
├── AGENTS.md                 the constitution - every skill and agent inherits it
├── DESIGN-LAW.md             style directions, laws and the mixing budget
├── CLAUDE.md                 Claude Code project adapter
├── GEMINI.md                 Gemini CLI project adapter
├── VERSION                   1.0.0
├── README.md · USE.md        overview · full manual
├── LICENSE · CHANGELOG.md
├── .claude-plugin/           Claude plugin + marketplace manifests
├── .cursor/rules/            Cursor project rule
├── .github/                  Copilot instructions + CI verification workflow
├── .windsurfrules            Windsurf project rules
├── agents/                   12 UI team roles
├── skills/                   32 UI skills, each with SKILL.md + assets/ide-adapters/
├── rules/                    10 always-loaded rule files
├── commands/                 7 UI workflows
├── hooks/                    hooks.json + keyword-trigger.py + ui-guard.py + session-brief.py
├── references/               keyword-triggers.json/md, skills-index.md, checklists.md
├── docs/                     install, harnesses, commands, faq
├── harnesses/                per-IDE/agent install notes
├── assets/                   icon, readme masthead
└── scripts/                  install-harnesses.py + verify.py + build-adapters.py
```

## Skills at a glance

| Group | Skills |
|---|---|
| **Core UI/UX** | `ui-ux-pro` · `frontend-design` · `design-taste-frontend` · `glassmorphism` |
| **Visual** | `color-motion` · `kinetic-typography` · `svg-animation` · `logo-animation` · `isometric-animation` · `scroll-world` |
| **Motion** | `60fps-animation` · `accessible-animation` · `animation-principles` · `micro-interaction` · `motion-framer` · `motion-background` · `page-transition-animation` · `brand-motion-guidelines` · `particle-system` |
| **3D / shaders** | `threejs-animation` · `shader-glsl` |
| **GSAP** | `gsap-core` · `gsap-frameworks` · `gsap-performance` · `gsap-plugins` · `gsap-react` · `gsap-scrolltrigger` · `gsap-timeline` · `gsap-utils` · `gsap-web` |
| **Product builders** | `web-artifacts-builder` · `vercel-react-native-skills` |

Full table with descriptions: [`references/skills-index.md`](references/skills-index.md).

## Works with

| Harness | Skills location | Instructions | Full guide |
|---|---|---|---|
| **Claude Code** | `~/.claude/skills/` + plugin CLI | `~/.claude/CLAUDE.md` · `CLAUDE.md` | [harnesses/claude-code.md](harnesses/claude-code.md) |
| **Codex** | `~/.agents/skills/` | `~/.codex/AGENTS.md` · `AGENTS.md` | [harnesses/codex.md](harnesses/codex.md) |
| **OpenCode** | `~/.config/opencode/skills/` | `~/.config/opencode/AGENTS.md` · `AGENTS.md` | [harnesses/opencode.md](harnesses/opencode.md) |
| **Cursor** | `~/.cursor/skills/` · `.cursor/rules/` | `.cursor/rules/ningx-uiteam.mdc` | [harnesses/cursor.md](harnesses/cursor.md) |
| **Copilot / VS Code** | `~/.copilot/skills/` + `~/.agents/skills/` | `.github/copilot-instructions.md` | [harnesses/copilot-vscode.md](harnesses/copilot-vscode.md) |
| **Windsurf** | `~/.agents/skills/` | `.windsurfrules` / `global_rules.md` | [harnesses/windsurf.md](harnesses/windsurf.md) |
| **Antigravity / Gemini** | `~/.gemini/config/skills/` + `~/.agents/skills/` | `GEMINI.md` / `.gemini/AGENTS.md` | [harnesses/antigravity-gemini.md](harnesses/antigravity-gemini.md) |
| **Cline / Roo / any Agent Skills client** | `.agents/skills/` or project skills dir | `AGENTS.md` | [harnesses/generic.md](harnesses/generic.md) |

Per-skill adapters also live inside every skill at `skills/<name>/assets/ide-adapters/`:
`AGENTS.md`, `CLAUDE.md`, `copilot-instructions.md`, `cursor-rule.md`, `windsurfrules.md`.

## Install

### Claude Code plugin

```bash
claude plugin marketplace add codeandearnyt/NingX-UITeam
claude plugin install ningx-uiteam@ningx-ui
```

Or from a local clone:

```bash
claude --plugin-dir /absolute/path/to/NingX-UITeam
```

### Wire every harness with the installer

```bash
# preview only
python scripts/install-harnesses.py --harness all --scope global --dry-run

# install globally into every detected harness
python scripts/install-harnesses.py --harness all --scope global

# or install into one project
python scripts/install-harnesses.py --harness all --scope project --project-dir /path/to/project

# remove everything the installer added
python scripts/install-harnesses.py --harness all --scope global --uninstall
```

The installer copies all 32 `skills/*/` folders into each harness skill directory and writes a managed `ningx-uiteam` instruction block. It never edits unrelated files. The repo itself is read-only during an install.

### Any harness at all

Copy `AGENTS.md` into the project root (or paste it into the system prompt). When a task matches a skill keyword, point the agent at the matching `skills/<name>/SKILL.md` or drop the skill folder into the harness's skills directory. Adapter files are provided for Cursor, Copilot, Windsurf and Claude Code.

## Use

Say what you are building in normal language; the keyword triggers route the skills:

```text
Make a premium glassmorphism landing page for iPhone 18 Pro.
```

→ loads the UI baseline (`ui-ux-pro`, `frontend-design`, `design-taste-frontend`) + `glassmorphism` + `60fps-animation` / `accessible-animation` when those words appear.

```text
Audit the responsive layout and typography on this pricing page.
```

→ loads `ui-ux-pro` + relevant typography/layout checks.

```text
Build a scroll-scrubbed hero with a shader background and reduced-motion fallback.
```

→ loads `scroll-world`, `shader-glsl`, `accessible-animation`, and the baseline.

Claude Code commands:

```text
/pick-style pricing page for a dev tool
/build-page premium product landing page with a glass nav
/audit-ui src/pages/Home.tsx
/fix-typography
/review-diff
/ship-check
```

Full manual: [`USE.md`](USE.md). Per-harness details: [`docs/harnesses.md`](docs/harnesses.md).

## Rules, hooks and the guard

- **Rules** (`rules/*.md`) are always-loaded constraints. The constitution wins over rules; rules win over skills; skills win over role defaults.
- **Keyword triggers** (`references/keyword-triggers.json`) route prompt words to skill paths. Claude Code does this automatically through `hooks/keyword-trigger.py`; every other harness follows the map from `AGENTS.md`.
- **Write-time guard** (`hooks/ui-guard.py`): blocks dangerous UI patterns before they land on disk — missing `alt`, unlabeled inputs, `outline: none` with no replacement, `transition: all`, animation without reduced-motion coverage, banned placeholder copy and hardcoded secrets. Exit `2` blocks the write; exit `0` allows it.
- **Session brief** (`hooks/session-brief.py`): prints roles, skill index and trigger summary at session start.

Run the repository verifier:

```bash
python scripts/verify.py
```

## Precedence

1. `AGENTS.md` — the constitution
2. `DESIGN-LAW.md` — style directions, laws and the mixing budget
3. `rules/` — always-loaded constraints
4. `skills/*/SKILL.md` — on-demand craft depth
5. `agents/*.md` — role ownership

A skill never overrides a rule. An agent never overrides a skill.

## Relationship to NingX-EnggTeam

NingX-UITeam follows the repository and harness-adapter format of [NingX-EnggTeam](https://github.com/codeandearnyt/NingX-EnggTeam). It is the UI-focused team: the engineering team's skills and 24 UI-type catalogue are not reused here. The 32 skills in `skills/` come from the UI/UX, visual, motion, 3D and product-builder library.

## License

Attribution & No-Rebranding License. See [`LICENSE`](LICENSE). Third-party skills retain their original licenses where included in their skill folders.

**NingX-UITeam** · Made by **Nitin Sharma** · Private repository
