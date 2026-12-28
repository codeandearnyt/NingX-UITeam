# How to Use NingX-UITeam

**NingX-UITeam** — Senior UI/UX Design Team
**Made by Nitin Sharma** · Private repository

A complete manual. Read top to bottom the first time; afterward jump to the section you need.

---

## Contents

1. [What this does](#1-what-this-does)
2. [Install — Claude Code](#2-install--claude-code)
3. [Install — every harness with one command](#3-install--every-harness-with-one-command)
4. [Install — each IDE / coding agent](#4-install--each-ide--coding-agent)
5. [First build, step by step](#5-first-build-step-by-step)
6. [The 37 skills](#6-the-37-skills)
7. [The eleven commands](#7-the-seven-commands)
8. [The twelve roles](#8-the-twelve-roles)
9. [The rules and the guard](#9-the-rules-and-the-guard)
10. [Worked examples](#10-worked-examples)
11. [Verify and troubleshoot](#11-verify-and-troubleshoot)
12. [Customising for your team](#12-customising-for-your-team)

---

## 1. What this does

AI interfaces converge on the same average: a dark gradient hero, three equal cards, Inter 16px, `border-radius: 12px`, vague copy. That is a **direction failure**, not a model failure. Nothing told the agent what kind of page this is, who it is for, which type roles to use, or how to prove it works.

NingX-UITeam fixes it in layers:

| Layer | What it is | When it acts |
|---|---|---|
| **Rules** (`rules/*.md`, `AGENTS.md`) | Always-loaded quality, type, color, layout, motion, accessibility, performance, security constraints | Before code exists |
| **Keyword triggers** (`references/keyword-triggers.json` + `hooks/keyword-trigger.py`) | Prompt words route to exact skills | The moment the prompt lands |
| **Skills** (`skills/*/SKILL.md`) | On-demand craft depth, checklists, references, assets and per-IDE adapters | While the work happens |
| **Guard** (`hooks/ui-guard.py`) | Blocks missing alt, unlabeled inputs, `transition: all`, `outline: none`, reduced-motion gaps, banned copy, secrets | At file write |
| **Roles + commands** (`agents/`, `commands/`) | Own decisions and run repeatable workflows | Throughout the task |

**Mandatory trigger rule:** if the prompt contains a keyword from the map, load that skill before the first line of code. UI words (`website`, `ui`, `ux`, `landing page`, `component`, `design`) load the baseline: `ui-ux-pro`, `frontend-design`, `design-taste-frontend`.


### Auto-router and production gate (v1.1)

- **Router skill:** `skills/ningx-ui-router/SKILL.md` — always-on entry; loads on English, Hinglish and Hindi UI/motion/motion-graphics/animation/design prompts.
- **Router CLI:** `python scripts/route-prompt.py "<prompt>" --json` → matched languages/bundles, `full_skills`, `digest_skills` (full + digest = all 37 skills).
- **Keyword coverage:** 178 English, 162 Hinglish, 182 Hindi/Devanagari (50+ per language, tested by `scripts/test-triggers.py`).
- **Baseline full-load:** `ui-ux-pro`, `frontend-design`, `design-taste-frontend`, `accessible-animation`, `60fps-animation`, `production-readiness`, `security-audit`, `qa-automation`.
- **All-skill digests:** every remaining skill has `references/digests/<name>.md`; the router requires reading them so all skills contribute without full context blow-up.
- **Production gate:** run `python scripts/production-gate.py --target <project> [--url <url>] --out audit-report`; `PASS` required before any done/production-ready claim. `FAIL` or required `NOT VERIFIED` = no ship.

---

## 2. Install — Claude Code

Claude Code gets full plugin support: skills, agents, rules, commands and hooks.

```bash
claude plugin marketplace add codeandearnyt/NingX-UITeam
claude plugin install ningx-uiteam@ningx-ui
claude plugin list
```

Local development without installing:

```bash
git clone https://github.com/codeandearnyt/NingX-UITeam
claude --plugin-dir /absolute/path/to/NingX-UITeam
```

Try:

```text
/pick-style pricing page for a developer tool, three tiers, annual toggle
```

If you get a style recommendation with a reason and matched skills, it is wired.

Update:

```bash
claude plugin update ningx-uiteam@ningx-ui
```

---

## 3. Install — every harness with one command

The Python installer copies all 37 skill folders and writes a managed instruction block into every target harness. It never modifies unrelated files. Use `--dry-run` first; use `--home` / `--project-dir` with a throwaway path for testing.

```bash
python scripts/install-harnesses.py --harness all --scope global --dry-run
python scripts/install-harnesses.py --harness all --scope global
```

Project-level install into one repo:

```bash
python scripts/install-harnesses.py --harness all --scope project --project-dir /path/to/project
```

One harness only:

```bash
python scripts/install-harnesses.py --harness cursor --scope project --project-dir .
python scripts/install-harnesses.py --list
```

Remove everything the installer added:

```bash
python scripts/install-harnesses.py --harness all --scope global --uninstall
```

Managed blocks are bounded by:

```html
<!-- ningx-uiteam:begin (managed by NingX UI Installer) -->
...
<!-- ningx-uiteam:end -->
```

Supported harness ids: `claude-code`, `codex`, `opencode`, `cursor`, `copilot`, `windsurf`, `antigravity`, `generic`.

---

## 4. Install — each IDE / coding agent

Details and paths for each are in `harnesses/`. Short version:

- **Claude Code** — plugin, or `~/.claude/skills/` + `CLAUDE.md`; skill adapters in each skill's `assets/ide-adapters/CLAUDE.md`.
- **Codex** — `AGENTS.md` at repo root automatically; global skills `~/.agents/skills/`; installer writes `~/.codex/AGENTS.md`.
- **OpenCode** — `AGENTS.md` + `opencode.jsonc` instructions; global skills `~/.config/opencode/skills/`.
- **Cursor** — `.cursor/rules/ningx-uiteam.mdc` and/or per-skill `assets/ide-adapters/cursor-rule.md`; skills `~/.cursor/skills/`.
- **Copilot / VS Code** — `.github/copilot-instructions.md` or per-skill `copilot-instructions.md`; skills `~/.copilot/skills/` + `~/.agents/skills/`.
- **Windsurf** — `.windsurfrules` or `~/.codeium/windsurf/memories/global_rules.md`; skills `~/.agents/skills/`.
- **Antigravity / Gemini** — `GEMINI.md` and/or `~/.gemini/AGENTS.md`; skills `~/.gemini/config/skills/` + `~/.agents/skills/`.
- **Cline / Roo Code / Qoder / anything else** — `AGENTS.md` + `.agents/skills/`; paste the SKILL.md or reference its path.

Full matrix: [`docs/harnesses.md`](docs/harnesses.md).

---

## 5. First build, step by step

1. **Read the room.** State:
   > Reading this as: premium consumer product page for design-led buyers, with a confident calm language, leaning toward Product-led + one glass surface moment.
   
   Set `DESIGN_VARIANCE`, `MOTION_INTENSITY`, `VISUAL_DENSITY`.

2. **Audit if existing.** Tokens, IA, content, signature interactions, analytics hooks, SEO, a11y. Decide greenfield / preserve / overhaul.

3. **Name the direction.** Pick one structural style and at most one surface style from `DESIGN-LAW.md`. Write the direction block (palette, type, layout, motion, rejected alternatives).

4. **Load matched skills.** Example: "glassmorphism landing page with 60fps scroll and reduced motion" loads `ui-ux-pro`, `frontend-design`, `design-taste-frontend`, `glassmorphism`, `60fps-animation`, `accessible-animation`.

5. **Build tokens → structure → states → responsive → motion.**
   - Hero fits the initial viewport; CTA visible.
   - Build full state matrix for controls.
   - Include real copy and trust info.

6. **Verify.** Keyboard journey, focus, 320-1440 widths, 200% zoom, reduced motion/transparency, contrast, console, LCP/CLS/INP plausibility. Run relevant scripts if available.

7. **Report.** `Changed / Verified / Left` plus rubric score and evidence. Never claim done while a hard gate fails.

---

## 6. The 37 skills

Full index with descriptions: [`references/skills-index.md`](references/skills-index.md).

- **Router & core:** `ningx-ui-router`, `ui-ux-pro`, `frontend-design`, `design-taste-frontend`, `glassmorphism`
- **Production & quality:** `production-readiness`, `security-audit`, `qa-automation`
- **Motion graphics:** `motion-graphics`
- **Visual:** `color-motion`, `kinetic-typography`, `svg-animation`, `logo-animation`, `isometric-animation`, `scroll-world`
- **Motion:** `60fps-animation`, `accessible-animation`, `animation-principles`, `micro-interaction`, `motion-framer`, `motion-background`, `page-transition-animation`, `brand-motion-guidelines`, `particle-system`
- **3D / shaders:** `threejs-animation`, `shader-glsl`
- **GSAP:** `gsap-core`, `gsap-frameworks`, `gsap-performance`, `gsap-plugins`, `gsap-react`, `gsap-scrolltrigger`, `gsap-timeline`, `gsap-utils`, `gsap-web`
- **Product builders:** `web-artifacts-builder`, `vercel-react-native-skills`

Each skill folder includes:
- `SKILL.md` — main Agent Skills file
- references/assets/scripts where the skill ships them
- `assets/ide-adapters/` — `AGENTS.md`, `CLAUDE.md`, `copilot-instructions.md`, `cursor-rule.md`, `windsurfrules.md`

---

## 7. The eleven commands

| Command | What it does |
|---|---|
| `/pick-style <brief>` | Recommends one structural style + optional surface treatment from DESIGN-LAW, with reason and matched skills |
| `/build-page <brief>` | Runs Design Read → plan → tokens → build → verify |
| `/audit-ui <file/route/URL>` | Read-only UI audit with prioritized P0/P1/P2 findings and hard gates |
| `/design-tokens <brief>` | Produces semantic color/type/space/radius/motion tokens |
| `/fix-typography [target]` | Audits and fixes font roles, scale, measure, wrapping, loading and fallbacks |
| `/review-diff [scope]` | Reviews changed UI code against rules and skills; reports problems only |
| `/ship-check [scope]` | Final gates: a11y, widths, states, reduced motion, performance, console, content |

---

## 8. The twelve roles

`ui-ux-director` · `design-system-engineer` · `typography-lead` · `color-material-designer` · `layout-responsive-engineer` · `component-systems-engineer` · `motion-designer` · `webgl-creative-engineer` · `accessibility-lead` · `performance-engineer` · `content-designer` · `qa-lead`

Each file in `agents/` defines mandate, operating rules and handoff. Roles own lanes; one owner per file. Nothing ships without QA and (for UI) accessibility review.

---

## 9. The rules and the guard

Rules in `rules/`: `design-quality.md`, `anti-slop.md`, `typography.md`, `color-material.md`, `layout-responsive.md`, `motion.md`, `accessibility.md`, `performance.md`, `frontend-security.md`, `production-readiness.md`, `keyword-triggers.md`.

Hooks in `hooks/`:
- `keyword-trigger.py` + `router_core.py` — Claude Code `UserPromptSubmit`: routes multilingual prompts via bundles to full skills + all-skill digests. Test: `python scripts/route-prompt.py "motion graphics wala hero banao" --json`
- `ui-guard.py` — Claude Code `PreToolUse` and standalone pre-commit guard. Test: `echo '{"tool_input":{"file_path":"a.html","content":"<img src=x>"}}' | python hooks/ui-guard.py` → exit 2.
- `session-brief.py` — `SessionStart`: prints roster + skill index.

Run guard on staged files from any harness:

```bash
python scripts/guard-staged.py   # or call hooks/ui-guard.py with tool_input JSON yourself
```

---

## 10. Worked examples

**Glass product landing page**

Prompt: "Create a premium Apple-like landing page for a new phone with glassmorphism panels, 60fps scroll reveals and reduced motion."

Loads: baseline + `glassmorphism` + `60fps-animation` + `accessible-animation`.
Direction: Product-led (structural) + glass sticky nav/hero surface only; solid fallback; no blur on scrolling cards.

**Scientific/editorial article**

Prompt: "Design an editorial article layout with kinetic typography and a restrained kinetic scroll."

Loads: baseline + `kinetic-typography` + `scroll-world` + `60fps-animation`.

**Scrubbed 3D launch page**

Prompt: "Build a scroll-scrubbed hero with a shader background and accessible fallback."

Loads: baseline + `scroll-world` + `shader-glsl` + `threejs-animation` + `accessible-animation`.

**Accessibility fix**

Prompt: "Fix keyboard focus in our modal, contrast of muted text, and the layout overflow on mobile."

Loads: baseline; uses a11y checklist; fixes cause in tokens/primitives; verifies with keyboard and widths.

---

## 11. Verify and troubleshoot

```bash
python scripts/verify.py          # includes trigger evals, router, guard, production-gate fixtures, installer
python scripts/test-triggers.py   # 50+ keyword/language + route coverage checks
python scripts/route-prompt.py "ek UI banao" --json
python scripts/production-gate.py --target <project> --out audit-report
```

- **Skills not loading?** Check `references/keyword-triggers.json` has the keyword, or point the agent at the SKILL.md path directly. In Claude Code, run `/hooks` or verify plugin install.
- **Hook blocks a write?** Read the printed violation; fix the source. Do not edit the hook to bypass.
- **Installer copied skills to wrong place?** Run `--list` and `--dry-run`; use `--home`/`--project-dir` to preview. Uninstall removes only managed blocks and copied NingX-UITeam skill directories.
- **A third-party skill missing license?** Check its folder; third-party skills remain under original licenses where provided.

---

## 12. Customising for your team

- Add a skill: create `skills/<name>/SKILL.md`, add keywords to `references/keyword-triggers.json` (bundle + language coverage), run `python scripts/build-adapters.py` and `python scripts/build-digests.py`, add a case to `evals/trigger-cases.json`, then verify.
- Add a trigger keyword: edit `references/keyword-triggers.json` under `languages`/`bundles`/skill `keywords`, regenerate, and run `scripts/test-triggers.py`.
- Add a harness: update `scripts/install-harnesses.py`, add `harnesses/<id>.md`, verify with throwaway HOME/project.
- Add a role: `agents/<role>.md` with frontmatter `name`, `description`, `model`, `tools`; add to `AGENTS.md` and `hooks/session-brief.py`.
- Change a rule: edit `rules/*.md`; keep `AGENTS.md` precedence intact.
- Add a harness: update `scripts/install-harnesses.py` `HARNESSES` and create `harnesses/<id>.md`; add root adapter if needed.
- Re-run `python scripts/verify.py` before pushing.

**Made by Nitin Sharma** · NingX-UITeam · private repository
