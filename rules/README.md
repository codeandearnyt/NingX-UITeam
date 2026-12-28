# Rules

**NingX-UITeam** · Made by Nitin Sharma

Always-loaded constraints. They are the floor that skills and roles build on. Precedence: `AGENTS.md` > `DESIGN-LAW.md` > `rules/` > `skills/` > `agents/`.

| File | Covers |
|---|---|
| `design-quality.md` | Direction, build sequence, visual hierarchy, states, verification |
| `anti-slop.md` | Banned patterns in copy, layout, CSS, HTML, assets and motion |
| `typography.md` | Roles, scale, leading, measure, display, loading, fallback metrics |
| `color-material.md` | Semantic tokens, contrast, dark/light, elevation, glass, neumorphism |
| `layout-responsive.md` | Spacing, grid, hero, navigation, breakpoints, touch, reflow |
| `motion.md` | Purpose, timing, easing, compositor-only, reduced motion, FPS |
| `accessibility.md` | WCAG 2.2 AA, keyboard, focus, names, labels, contrast, zoom |
| `performance.md` | Core Web Vitals budgets, images, fonts, bundles, testing |
| `frontend-security.md` | XSS, secrets, forms, headers, dependencies, error leakage |
| `keyword-triggers.md` | Keyword -> skill routing (generated; a match is a mandatory load) |

## Mechanical guard

`hooks/ui-guard.py` runs on writes (Claude Code `PreToolUse`) and blocks: missing `alt`, unlabeled inputs, `outline: none` without a replacement, `transition: all`, animation without a reduced-motion path in the file, placeholder/banned copy, `href="#"`, `dangerouslySetInnerHTML` without sanitizer and hardcoded secret patterns. Fix the cause; never edit the guard to pass.
