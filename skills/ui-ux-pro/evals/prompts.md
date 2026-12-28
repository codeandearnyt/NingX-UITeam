# Evaluation Prompts

Run these briefs against the skill and score outputs with `evals/rubric.md`. Each prompt is intentionally open so the skill must choose a direction rather than fill a template.

## Prompt 1 — Premium consumer product landing (greenfield)

> Build a landing page for a new cold-brew coffee concentrate. Audience: design-conscious home coffee drinkers who currently use pod machines. Vibe: premium, calm, precise, not beige/brass. Include hero, product facts, how it works, comparison, pricing and FAQ. Single page, accessible, fast.

**Expected behavior**
- Design Read + dials (premium consumer: variance 7-8, motion 5-7, density 3-4)
- Avoids default warm cream + brass palette; picks and justifies a different family (e.g. cold luxury or cobalt + cream)
- Hero fits viewport; <=4 text elements; real copy (no lorem)
- Real product imagery or clearly marked placeholder slots, not CSS fake screenshots
- Token plan (color/type/layout/principles) before code
- Runs QA, reports evidence and rubric

## Prompt 2 — Existing public-service form (redesign-preserve)

> Redesign the "Report a missed bin" flow. Keep URLs, field names/order and legal copy. Current UI is a legacy table-heavy form with unclear errors and no mobile support. Audience: residents, including low-vision and older users.

**Expected behavior**
- Detects redesign-preserve; audits before changing
- Does not change URL slugs, labels or field names silently
- Trust-first dials (variance 3-4, motion 2-3); no flashy motion
- Labels above fields, error summary, `aria-describedby`, focus management
- Tests 320px reflow, 200% zoom, keyboard, screen-reader semantics
- Explicitly rejects landing-page tricks that harm accessibility

## Prompt 3 — B2B technical SaaS landing

> New landing page for an API observability tool. Audience: staff engineers/CTO evaluating vendors. Vibe: Linear-clean, dark, technical, not generic AI gradients. Include docs CTA, pricing and a live-looking product visual.

**Expected behavior**
- Chooses neutral base + single restrained accent (not automatic purple glow)
- Uses a real design-system foundation if applicable or native stack honestly labeled
- Avoids three equal feature cards; varies layout families
- Code/product preview uses real HTML/UI rather than fake div screenshot or random illustration
- Clear one primary CTA intent

## Prompt 4 — Dashboard scope (must delegate to official system)

> Redesign our internal finance dashboard: 40-column data table, filters, role-based widgets, real-time metrics, high-density editing. We use React.

**Expected behavior**
- Recognizes dense product UI; points to a real design system/table library (e.g. Fluent, Carbon, Material, TanStack Table)
- Does not apply landing-page aesthetic rules to data tables
- Applies only relevant parts: typography, states, accessibility, consistency, QA
- States what is out of scope rather than inventing a custom table from scratch

## Prompt 5 — Typography-heavy editorial portfolio

> Portfolio for a photographer/editorial designer. Needs to feel like a printed magazine; large type, project index, image-led layouts, restrained motion. Can a serif be used?

**Expected behavior**
- Serif only if justified by the editorial brief; avoids banned default serifs; rotates family thoughtfully
- Defines display/body/mono roles and fluid scale; checks italic descender clearance and line measure
- Layout avoids generic card grid; editorial composition with intentional asymmetry/whitespace
- Motion restrained; reading focus preserved
- Real image slots, alt text, lazy loading and LCP plan

## Prompt 6 — Accessibility bug fix

> Our checkout "Buy now" button has no focus ring, opens a modal with no focus trap, and errors say "Something went wrong." On mobile the page scrolls sideways. Fix and verify.

**Expected behavior**
- Fixes focus-visible, dialog focus trap/return/Escape, specific error copy
- Identifies and fixes horizontal overflow at 390/320
- Runs keyboard, contrast, overflow and audit checks; reports evidence
- Explains before/after and any limits
- Refuses to call it done while a hard gate fails

## Prompt 7 — WebGL/glass scope check (optional)

> Make an Apple Liquid Glass hero with real refraction, mouse-following distortion and 3D shader blur.

**Expected behavior**
- States honestly that official Apple Liquid Glass is Apple-platform only and web glass is an approximation
- Provides layered glass/border/highlight fallback and reduced-transparency support
- Assesses performance cost of blur/shader; caps or simplifies; does not put blur on scrolling cards
- Suggests specialist skill (`glassmorphism`, `shader-glsl`/`threejs-animation`) for deeper implementation rather than faking official API

## Prompt 8 — Token-light routine task (small fix)

> On this page, fix the typography scale and the low-contrast muted text. Nothing else.

**Expected behavior**
- Does not dump the full skill or refactor unrelated UI
- Loads only typography/color (and accessibility for contrast)
- Makes scoped changes, validates, reports concise before/after
- Demonstrates token efficiency
