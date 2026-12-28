---

name: ui-ux-pro
description: Use when the user asks for UI/UX design, a landing page, web app interface, redesign, design system, typography/font pairing, color system, component states, responsive fixes, accessibility audit, motion polish, or a UI quality review. Turns a brief into a distinctive, accessible, responsive, fast interface through audit, art direction, tokens, build and QA. TRIGGER ON - ui/ux, ui ux, design system, redesign, ui audit, ux audit, design audit, typography, font pairing, component states, ui review, ux review, design plan, design tokens, wcag, responsive design.
version: 0.1.0
---

# UI/UX Pro

Build interfaces that are distinctive, usable, accessible, responsive and fast. This is an operating system for design decisions, not a visual preset. Aesthetic choices must come from the brief, the audience and the subject matter, not from a default template.

## When to use

Use for:
- landing pages, marketing sites, portfolios, editorial pages, product pages
- web app UI, dashboards, admin screens, settings, onboarding and checkout flows
- redesigns (preserve or overhaul), UI audits and design-debt cleanup
- typography, font pairing, color, spacing, layout, component states and motion systems
- accessibility, responsive and UI-performance reviews
- glassmorphism, liquid-glass approximations, neumorphism, bento grids and premium-consumer aesthetics

Do not use as the primary skill for:
- native iOS/Android UI (use platform HIG / Material guidance)
- pure backend, infrastructure or data engineering
- video/motion-graphics production
- brand naming or deep market research

For dense product UI that matches an official system (Fluent, Material, Carbon, Polaris, GOV.UK, USWDS, Primer, Atlassian), use the official system and use this skill for visual craft, content and QA on top.

## Reference routing (load only what the task needs)

| Load this reference | When |
|---|---|
| `references/ux-architecture.md` | Flows, IA, navigation, forms, search, states, redesign audit, conversion/trust |
| `references/typography.md` | Font pairing, type scale, fallback metrics, font loading, typographic polish |
| `references/color-material.md` | Palette, semantic color, dark/light, elevation, glass/neumorphism, imagery |
| `references/layout-responsive.md` | Grid, spacing, hierarchy, hero, bento, breakpoints, mobile/touch, RTL |
| `references/components-states.md` | Component inventory, interaction states, dialogs, menus, tables, loading/empty/error |
| `references/motion.md` | Easing, durations, choreography, reduced motion, 60fps and low-end testing |
| `references/accessibility.md` | WCAG 2.2 AA, keyboard, focus, contrast, ARIA, zoom/reflow, screen readers |
| `references/content-ux-writing.md` | Voice, labels, CTA copy, errors, empty states, anti-slop copy rules |
| `references/performance-ux.md` | Core Web Vitals, image/font loading, budgets, production handoff checks |
| `references/audit-rubric.md` | Final scoring, hard gates, report template and feedback format |

Do not load every reference by default. Start with this file and the one or two references the current step needs.

## Operating principles

1. **Read the room before designing.** Infer page kind, audience, vibe, references, existing brand assets and quiet constraints. State a one-line Design Read before generating or changing code.
2. **Direction before decoration.** Pick a point of view and a compact token system before writing UI. Spend boldness in one memorable place; keep everything around it disciplined.
3. **Content is design material.** Use real product names, real numbers and specific copy. No lorem ipsum, fake brands or invented statistics.
4. **Hierarchy is structure.** Every section, label, divider, icon and animation must encode useful information. Remove decorative noise.
5. **States are the interface.** Design default, hover, focus-visible, active, disabled, loading, error, success and empty states, not only the happy path.
6. **Accessibility is a gate.** Keyboard, focus, contrast, zoom, reduced motion and semantics are not a final polish pass.
7. **Performance is UX.** Slow or janky is broken. Respect budgets for LCP, INP, CLS and low-end devices.
8. **Redesigns preserve trust.** Do not silently change URL slugs, primary nav labels, form field names/order, analytics hooks, legal copy or brand marks.
9. **Use official foundations.** If the brief maps to a real design system, install and use its official package; do not recreate its CSS by hand. One system per project.
10. **Self-critique.** Before building, ask whether the plan would be the default output for any similar prompt. If yes, revise a deliberate choice.

## Core workflow

### 0. Intake and Design Read

Collect or infer:
- page/screen kind and primary job
- audience and their context of use
- vibe words, references, constraints
- existing brand assets, tech stack and component library
- accessibility, trust, legal or performance constraints

Output one line:

> "Reading this as: `<page kind>` for `<audience>`, with a `<vibe>` language, leaning toward `<system or aesthetic>`."

If the brief is genuinely ambiguous, ask **one** focused question. Otherwise proceed.

### 1. Audit first (existing UI or redesign)

Document the current state before changing it:
- brand tokens, type stack, radii, logo treatment
- page/screen tree, primary nav, key flows and conversion paths
- content that works vs filler
- signature patterns to preserve
- patterns to retire (template chrome, broken states, AI-slop tells)
- current dial reading, SEO baseline, analytics dependencies, a11y and performance issues

Decide mode: **greenfield**, **redesign-preserve**, or **redesign-overhaul**.

### 2. Art direction (two passes)

Pass 1: write a compact token plan:
- 4-6 named base colors (hex) and their roles
- 2-3 typefaces with roles and why they fit the subject
- layout concept and alignment, with a short ASCII wireframe
- 3-5 design principles specific to this brief

Pass 2: critique the plan against the brief. Replace anything that reads like a generic default. State what changed and why before coding.

### 3. System

Define tokens before components:
- color: base, surface, text, muted, accent, state colors (success/warning/danger/info)
- type: roles, fluid scale, line-height, tracking, measure
- spacing: 4/8pt rhythm
- radius: one documented system
- elevation: tinted shadows, limited levels
- motion: duration/easing tokens
- breakpoints and container widths
- z-index scale
- focus-ring token

Use `assets/tokens.css`, `assets/type-system.css` and `assets/motion-tokens.css` as starter scaffolds, adapting them to the brief rather than pasting blindly.

### 4. Build

- Semantic HTML first; landmarks, heading order and labels.
- Build the page/screen structure and real copy before adding ornament.
- Implement the full state matrix for interactive components.
- Make responsive behavior explicit at each breakpoint.
- Add motion only where it communicates hierarchy, feedback, storytelling or state change.
- Keep heavy visual effects off scroll-critical and low-end paths.

### 5. QA

Run the smallest useful matrix:
- widths: 1440, 1280, 768, 390 (plus 320 for reflow)
- keyboard-only journey and focus visibility
- 200% zoom and 320px reflow
- `prefers-reduced-motion: reduce`
- `prefers-reduced-transparency: reduce` where glass is used
- contrast and touch targets
- all empty/loading/error/success states
- console errors, failed requests, broken images, horizontal overflow
- LCP/INP/CLS plausibility and low-end CPU test

Use `scripts/audit.mjs`, `scripts/contrast.py` and `scripts/screenshot-matrix.mjs` when Node/Playwright or Python is available.

### 6. Deliver

Report:
- what changed and why
- files changed
- token summary (color, type, spacing, motion)
- screenshots or test evidence
- rubric score and gate status (from `references/audit-rubric.md`)
- known limitations or follow-ups

Never claim "done" while a hard gate fails.

## Dials

Set these from the Design Read and keep them consistent across decisions:

| Signal | DESIGN_VARIANCE | MOTION_INTENSITY | VISUAL_DENSITY |
|---|---:|---:|---:|
| minimalist / clean / calm / Linear-style | 5-6 | 3-4 | 2-3 |
| premium consumer / Apple-like / luxury | 7-8 | 5-7 | 3-4 |
| playful / Awwwards / experimental | 9-10 | 8-10 | 3-4 |
| landing / portfolio default | 7-9 | 6-8 | 3-5 |
| trust-first / public sector / regulated | 3-4 | 2-3 | 4-5 |
| redesign-preserve | match existing | match + 1 | match existing |
| redesign-overhaul | +2 | +2 | match existing |

- `DESIGN_VARIANCE` 1 = perfect symmetry, 10 = artsy chaos.
- `MOTION_INTENSITY` 1 = static, 10 = cinematic.
- `VISUAL_DENSITY` 1 = gallery/airy, 10 = cockpit/packed.

Do not expose dials as user-facing settings unless asked. Use them to keep layout, motion and density coherent.

## Hard gates

Any one of these means the work is not ready, regardless of aesthetic score:

- keyboard trap or primary action unreachable by keyboard
- missing visible focus indicator
- contrast failure on key text or controls (WCAG AA)
- horizontal overflow at a supported viewport
- broken empty, loading or error state
- console error, unhandled exception or broken asset
- no reduced-motion handling for non-trivial motion
- lorem ipsum, placeholder identity or fake precision shipped
- destructive action without confirmation or recovery

Full scoring lives in `references/audit-rubric.md`.

## Non-negotiables by domain

### UX
- Primary action is obvious above the fold; hero fits the initial viewport.
- One primary CTA intent per page; same action keeps the same label through the flow.
- Forms use labels above inputs, inline error text below, helper text where needed.
- Empty states explain what belongs here and offer one next action.
- Errors explain what happened and how to recover; never vague "Something went wrong".
- Dialogs trap focus, close on Escape where appropriate, and return focus to the trigger.
- Redesigns preserve URL structure, nav labels, field names and legal/consent copy unless explicitly approved.

### Typography
- Max 2-3 families: display, body, optional mono. Every role has a reason.
- Body measure 45-75ch; line-height 1.5-1.65 for body, 1.0-1.15 for display.
- Prefer variable fonts, self-hosted WOFF2, subset and preloaded only when critical.
- Italic display words with descenders need extra bottom clearance.
- No random mixed-family emphasis, no single-word italic cliché, no all-caps labels everywhere.
- Include licenses when redistributing fonts.

### Color and surfaces
- Lock one accent across the page; use semantic tokens.
- Body text 4.5:1; large text and UI boundaries 3:1.
- Dark mode is designed, not inverted; one theme per page unless the brief asks otherwise.
- Glass needs layered borders/highlights plus a solid or reduced-transparency fallback.
- Do not animate blur, backdrop-filter or large box-shadows on scroll.
- Avoid default AI-purple gradients, warm beige + brass luxury palettes and generic three-equal-card layouts unless the brand explicitly calls for them.

### Layout and responsive
- Use a 4/8pt spacing rhythm and consistent container widths.
- Hero: at most 4 text elements, headline at most 2 lines desktop, subtext at most 20 words, CTA visible without scrolling.
- Navigation fits on one line desktop and stays at or below 80px tall.
- Use `min-height: 100dvh`, not `height: 100vh`, for full-height sections.
- Touch targets at least 24px, preferably 44px; no hover-only actions.
- Prefer CSS Grid over flex percentage math.
- Bento grids have exactly as many cells as content items and mixed visual rhythm.
- Vary section layout families; do not repeat the same image-plus-text row endlessly.

### Motion
- Animate `transform` and `opacity`; never animate layout properties per frame.
- Micro feedback 120-220ms, component transitions 220-400ms, hero/page moments 600-1000ms.
- Every animation has a one-sentence purpose.
- Respect `prefers-reduced-motion`: remove large motion, soften the rest to a short fade, keep essential feedback.
- Pause loops when hidden or offscreen; avoid `will-change` on many nodes.
- No scroll hijacking, no fake FPS claims, no competing animation libraries in one component tree.

### Accessibility
- Semantic landmarks, heading order, skip link, one main.
- Accessible names for every control; labels for every input.
- Visible `:focus-visible`; logical focus order; focus management on route/dialog changes.
- Alt text for informative images; `alt=""` for decorative.
- Support 200% zoom and 320px reflow without loss.
- Respect reduced motion, reduced transparency, increased contrast and forced colors.
- ARIA only when native semantics are insufficient.

### Performance
- Budgets: LCP < 2.5s, INP < 200ms, CLS < 0.1 on mobile.
- Hero image preloaded; below-fold images lazy with dimensions.
- Serve WebP/AVIF with alpha; no base64 image bloat in HTML.
- Self-host and subset fonts; preload only critical faces; use `font-display: swap` and fallback metrics.
- Defer non-critical JS; keep third-party scripts accountable.
- Test with 4x CPU throttling and a mobile viewport.

### Content
- Real names, real prices, real specifications; if concept data is used, label it clearly.
- CTA says what happens: "Save changes", "Add to bag", "Start free trial".
- Sentence case, active voice, plain verbs, no filler.
- Errors are specific and actionable; empty states invite action.
- Avoid AI-slop copy: Acme, Jane Doe, "Quietly in use at", invented social proof, decorative em-dashes, "Scroll to explore".

## Component state baseline

Every interactive component must define the states that apply to it:

| State | Requirement |
|---|---|
| Default | Clear affordance, readable label, consistent token usage |
| Hover | Pointer-only enhancement; never the only cue |
| Focus-visible | High-contrast ring, not clipped, logical order |
| Active | Tactile press feedback; no layout shift |
| Disabled | Clearly unavailable; not used to hide required info |
| Loading | Progress feedback; prevent duplicate submit; skeleton matches final shape |
| Error | Inline, specific, linked to the field/problem, explains recovery |
| Success | Confirms what changed; consistent vocabulary with action |
| Empty | Explains purpose and offers one next action |

Reference: `references/components-states.md`.

## Anti-slop guardrails

Avoid these unless the brief explicitly requires them:
- generic dark mesh hero + purple/blue glow + glass cards everywhere
- three equal feature cards as the automatic feature section
- serif display with a single italic word just to look "editorial"
- all-caps eyebrows above every section, numbered labels for non-sequences
- repeated image-left/text-right rows with no rhythm change
- tiny grey text on glass, low-contrast ghost buttons, unlabeled icon buttons
- rounded cards inside square layouts with no shape rule
- emoji as icons in serious UI; hand-drawn SVG icon paths when a library exists
- animated everything, scroll hijacking, fake counters or fake telemetry
- stock filler copy, fake companies, invented metrics, lorem ipsum
- heavy blur on scrolling content, 2MB inline images, blocking external fonts

## Output contract

When delivering work, include:
1. **Design Read** and dial values.
2. **Audit summary** (for existing UI): what is preserved, what changes, what is at risk.
3. **Token summary**: color, type, spacing, radius, motion.
4. **Files changed** and how to preview.
5. **Evidence**: screenshots/tests/a11y/perf checks run.
6. **Rubric score** and hard-gate status.
7. **Known limits / next steps**.

For feedback-only requests, prioritize findings as P0 (blocks ship), P1 (fix before polish), P2 (nice to have), with evidence and a concrete fix for each.

## Token-light operation

- This file is the always-loaded contract. References are on-demand depth.
- Load only the references needed for the current task and phase.
- Use scripts for deterministic checks instead of re-deriving contrast, overflow or missing labels by hand.
- Do not paste whole references back to the user; synthesize decisions and cite the relevant rule.
- Keep examples small and tied to the brief. Do not build a component library unless the task asks for one.
