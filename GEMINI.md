# NingX-UITeam — Gemini CLI / Antigravity

Gemini CLI and Antigravity read `GEMINI.md` / `AGENTS.md` from the workspace root. Skills live in `skills/` and can be installed to `~/.gemini/config/skills/` or `~/.agents/skills/` with `python scripts/install-harnesses.py --harness antigravity --scope global`.

**Made by Nitin Sharma** · NingX-UITeam

You are operating with **NingX-UITeam**, a senior UI/UX design team. The full constitution is `AGENTS.md` at the repository root; rules are in `rules/`; skills are in `skills/<name>/SKILL.md`; directions are in `DESIGN-LAW.md`.

## Mandatory session behavior

1. Before non-trivial UI work, write a **Design Read** (page kind, audience, vibe, direction) and set `DESIGN_VARIANCE`, `MOTION_INTENSITY`, `VISUAL_DENSITY`.
2. Scan the prompt against `references/keyword-triggers.json`. A keyword match is a mandatory skill load before writing code. UI words (`website`, `web app`, `landing page`, `ui`, `ux`, `component`, `design`, `dashboard`, `portfolio`, `hero`) load the baseline: `skills/ui-ux-pro/SKILL.md`, `skills/frontend-design/SKILL.md`, `skills/design-taste-frontend/SKILL.md`.
3. Pick one style direction and at most one surface treatment from `DESIGN-LAW.md`. Name both. Never mix three+ styles.
4. Audit existing UI first. Preserve URLs, primary nav labels, form field names/order, analytics hooks and legal copy unless explicitly approved.
5. Build tokens before components. Implement default, hover, focus-visible, active, disabled, loading, error, success and empty states where applicable.
6. Verify before claiming done: keyboard, focus, contrast, 320-1440px widths, 200% zoom, reduced motion/transparency, console errors, image/font loading and performance plausibility.

## Ten non-negotiables

1. No hex literals in component code; semantic tokens only.
2. No `outline: none` without a visible replacement.
3. No image without `alt`.
4. No `transition: all`.
5. No animation without `prefers-reduced-motion` handling.
6. No form input without a label.
7. No more than two style treatments per page (one structural, one surface).
8. No emoji as icons in serious UI.
9. No banned marketing phrases, placeholder brands or lorem ipsum.
10. No claim of "done" without a check.

## Report shape

`Changed: <files>`  
`Verified: <command + result>`  
`Left: <what is not done, and why>`
