# ui-ux-pro

An umbrella UI/UX design skill for PATCH CODER / agent sessions. It turns a brief into a distinctive, accessible, responsive, fast interface through a repeatable workflow: **audit → direction → tokens → build → QA → report**.

**Location:** `~/.agents/skills/ui-ux-pro/` (this directory)

## What it covers

- UX architecture, flows, IA, navigation, forms, states, trust and conversion
- Visual craft: color, surfaces, glass/liquid-glass approximations, neumorphism, icons, imagery
- Typography: pairing, fluid scales, measure, fallback metrics, self-hosting and licensing
- Layout and responsive systems: grid, spacing, hero, bento, breakpoints, touch, RTL
- Components and every interaction state
- Motion: compositor-only animation, timing/easing tokens, reduced-motion tiering
- Accessibility: WCAG 2.2 AA checks, keyboard, focus, contrast, ARIA, zoom/reflow
- Content and UX writing
- Performance as UX and production handoff checks
- 100-point audit rubric with hard gates and report template

## Structure

```text
ui-ux-pro/
├── SKILL.md                     # always-loaded contract + reference routing
├── references/                  # on-demand depth (10 modules)
│   ├── ux-architecture.md
│   ├── typography.md
│   ├── color-material.md
│   ├── layout-responsive.md
│   ├── components-states.md
│   ├── motion.md
│   ├── accessibility.md
│   ├── content-ux-writing.md
│   ├── performance-ux.md
│   └── audit-rubric.md
├── assets/                      # starter CSS scaffolds
│   ├── tokens.css
│   ├── type-system.css
│   └── motion-tokens.css
├── scripts/                     # deterministic QA helpers
│   ├── contrast.py
│   ├── audit.mjs
│   └── screenshot-matrix.mjs
└── evals/
    ├── prompts.md
    └── rubric.md
```

## How to use

1. Invoke the skill by asking for a UI/UX design, redesign, audit or polish task.
2. The agent starts with `SKILL.md`, states a **Design Read** and dial values, then loads only the references needed for the current step.
3. For existing UI it audits first and preserves URL/nav/form/legal commitments unless explicitly told otherwise.
4. It uses a two-pass art direction (token plan → self-critique) before building.
5. It validates with QA scripts and reports evidence, rubric score and gate status.

## Starter CSS assets

The files in `assets/` are scaffolds, not a visual preset. Adapt color, type and motion values to the brief:

- `tokens.css`: dark + light semantic tokens, 4/8pt spacing, radius, elevation, containers, z-index
- `type-system.css`: font roles, fluid clamp scale, role utilities, fallback metrics example
- `motion-tokens.css`: duration/easing tokens, fade/rise utilities, reduced-motion handling

## Scripts

`contrast.py` needs only Python 3 (no dependencies):

```bash
python scripts/contrast.py "#f2f4fb" "#05070d"
python scripts/contrast.py "#f2f4fb:#05070d" --large
python scripts/contrast.py --json "#f2f4fb:#05070d"
python scripts/contrast.py        # built-in self-test
```

`audit.mjs` and `screenshot-matrix.mjs` need Playwright in the target project:

```bash
npm i -D playwright
npx playwright install chromium
node scripts/audit.mjs http://127.0.0.1:4173/ --out ui-ux-shots
node scripts/screenshot-matrix.mjs http://127.0.0.1:4173/ --out ui-ux-shots --full
```

- `audit.mjs` checks desktop, mobile and reduced-motion for console errors, failed requests, overflow, duplicate IDs, missing alt/names/labels, broken images, small touch targets and un-gated animation; exits 1 on hard failures.
- `screenshot-matrix.mjs` captures 1440/1280/768/390/320 + reduced motion and fails on overflow or console errors.
- `contrast.py` parses hex/rgb/rgba, composites alpha and reports AA/AAA ratios.

## Composition with existing skills

Use `ui-ux-pro` as the umbrella workflow. Delegate specialist depth when relevant:

- `design-taste-frontend` for anti-slop landing page rules and design system selection
- `frontend-design` for distinctive art direction and typography critique
- `glassmorphism` for deeper glass/liquid-glass implementation
- `60fps-animation` / `accessible-animation` for animation profiling and reduced-motion details
- `brand-motion-guidelines` / `color-motion` for deeper motion or color systems

Do not load all of them at once; route only what the brief needs.

## Evals

`evals/prompts.md` contains test briefs (premium landing, SaaS, redesign-preserve, dashboard routing, typography-heavy editorial, accessibility bug). `evals/rubric.md` explains how to score the skill's output for workflow fidelity, gates, design quality, evidence and token efficiency.

## Limitations

- The skill gives guidance and starter tokens; it does not install component libraries or build a full app by itself.
- `audit.mjs`/`screenshot-matrix.mjs` are automated smoke checks, not a replacement for manual screen-reader and keyboard testing.
- Lighthouse/Core Web Vitals field data requires a deployed site; scripts measure lab-style timings only.
- Design system selection is contextual: for Fluent/Material/Carbon/Polaris/GOV.UK/USWDS projects, prefer official packages and use this skill for craft/QA.
