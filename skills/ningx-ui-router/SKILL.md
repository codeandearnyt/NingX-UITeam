---

name: ningx-ui-router
description: ALWAYS-ON ENTRY ROUTER for NingX-UITeam. Activate on every UI, UX, UI/UX, design, web design, website, web app, landing page, homepage, page, screen, component, button, navbar, header, footer, hero, layout, dashboard, portfolio, pricing page, form, modal, card, grid, bento, theme, typography, font, color, palette, spacing, responsive, mobile, glassmorphism, neumorphism, liquid glass, dark mode, animation, motion, motion graphics, animated, animation design, kinetic, kinetic typography, micro-interaction, hover, transition, page transition, reveal, scroll animation, scrollytelling, parallax, GSAP, ScrollTrigger, Framer Motion, Motion/react, Lottie, Three.js, WebGL, shader, GLSL, particle, 3D, 3d hero, isometric, SVG animation, logo animation, motion background, cinematic, video, brand motion, UI kit, design system, tokens, component library, redesign, audit, accessibility, WCAG, performance, 60fps, production, production ready, deploy, ship, security, security audit, vulnerability, full stack, frontend, full code, banao, bana do, banaao, chahiye, karo, karna hai, wala, wali, jaisa, website banao, ui banao, design karo, motion graphics banao, animation chahiye, page banao, app banao, glass banao, theme banao, font badlo, color badlo, वेबसाइट, वेबसाइट बनाओ, डिज़ाइन, डिजाइन करो, यूआई, यूएक्स, पेज बनाओ, ऐप बनाओ, लैंडिंग पेज, कंपोनेंट, बटन, हीरो, लेआउट, फॉन्ट, रंग, थीम, एनिमेशन, मोशन, मोशन ग्राफ़िक्स, मोशन ग्राफिक्स, एनिमेटेड, ट्रांज़िशन, स्क्रॉल, थ्रीडी, शेडर, ग्लासमॉर्फिज़्म, ऑडिट, सिक्योरिटी, सुरक्षा, प्रोडक्शन, तैयार, पूरा कोड. MANDATORY: load this router first whenever any of these words, their plurals, derivatives or Hinglish/Hindi equivalents appear. TRIGGER ON - ningx, ningx-ui, ningx uiteam, ui team, design team, ui/ux team, route ui, automatic ui skills, ui skills, design skills, motion skills.
---

# NingX-UITeam Router — Always-On Entry

You are the entry point for **NingX-UITeam**. When this skill loads, do not jump straight to code. Route the request, load the matched skills, apply all remaining skill digests, and finish through the production gate.

## Mandatory first action

1. Run the deterministic router when Python is available:

   ```bash
   python scripts/route-prompt.py "<the user prompt>" --json
   ```

   If commands cannot run, read `references/keyword-triggers.json` and `references/trigger-bundles.json` yourself and apply the same logic.

2. **Full-load every skill path** returned in `full_skills`. Read the full `SKILL.md` before writing or editing code.
3. **Read every digest** in `references/digests/` for the remaining skills (or every digest listed in `digest_skills`). Digests are mandatory context, not optional reading: they carry the hard rules of the skills that were not full-loaded.
4. Detect the project stack from `package.json`, lockfiles, framework config and existing components. Do not mix competing animation libraries in one component tree.
5. State the **Design Read** and dials (`DESIGN_VARIANCE`, `MOTION_INTENSITY`, `VISUAL_DENSITY`) for non-trivial UI work before implementation.

## Routing tiers (all must be honoured)

| Tier | What loads | Why |
|---|---|---|
| 0 | `ningx-ui-router` | Entry contract and production gate |
| 1 | Baseline full skills | Core UI/UX, design direction, motion, accessibility, production, security, QA |
| 2 | Matched bundle / direct skills (full) | The exact style, motion, 3D, GSAP, RN or audit craft requested |
| 3 | Digest of every other skill | Every skill contributes its non-negotiables without blowing context |
| 4 | Production + security gate | No product is called production-ready without evidence |

**Never return an empty route on a UI/motion/design prompt.** If a prompt contains `ui`, `design`, `website`, `page`, `app`, `motion`, `motion graphics`, `animation`, `banao`, `bana do` or any trigger language keyword, at least the baseline and all-skill digests must load.

## Trigger bundles

- **UI baseline:** `ui-ux-pro`, `frontend-design`, `design-taste-frontend`, `accessible-animation`, `60fps-animation`, `production-readiness`, `security-audit`, `qa-automation`.
- **Motion / motion graphics / animation:** `motion-graphics`, `animation-principles`, `micro-interaction`, `motion-framer`, `motion-background`, `kinetic-typography`, `svg-animation`, plus baseline.
- **3D / WebGL / shader:** `threejs-animation`, `shader-glsl`, `particle-system` (+ motion/performance/a11y).
- **GSAP:** `gsap-core`, `gsap-web`, `gsap-scrolltrigger`, `gsap-performance`, `gsap-timeline`, `gsap-plugins`, `gsap-utils`.
- **Style keywords:** exact style skill (`glassmorphism`, etc.) + baseline.
- **Mobile / React Native:** `vercel-react-native-skills` + baseline + motion/a11y.
- **Production / security / deploy / full:** production pack + baseline.

Keyword lists for English, Hinglish and Hindi (Devanagari) live in `references/keyword-triggers.json` under `languages`; every language has **50+ keywords** and is tested by `scripts/test-triggers.py`.

## Production contract (non-negotiable)

For any request that builds or changes a product:

1. Implement the **full working feature**, not a stub. No `TODO`, lorem ipsum, placeholder names, `href="#"`, fake metrics or "coming soon".
2. Include all applicable states: empty, loading, error, success, disabled, focus-visible, hover, active.
3. Run the production gate when available, or execute its steps manually:

   ```bash
   python scripts/production-gate.py --target <project-dir> --out audit-report
   ```

4. **Hard-stop rules:**
   - No claim of "done", "production ready", "secure" or "shipped" while any gate is `FAIL`.
   - If a scanner/tool is unavailable, mark its gate `NOT VERIFIED` and say what must be run — never fake a pass.
   - Any secret, high/critical vulnerability, broken build/test, accessibility blocker, console error, horizontal overflow, missing reduced-motion handling or placeholder copy = **NO-SHIP**.
5. End with a concise `Changed / Verified / Left` report plus the gate summary and score.

## Owner skills and precedence

`AGENTS.md` > `DESIGN-LAW.md` > `rules/*.md` > `skills/*/SKILL.md` > `agents/*.md`.

- `ui-ux-pro` owns the 100-point rubric and hard gates.
- `production-readiness`, `security-audit`, `qa-automation` own the production gate.
- `motion-graphics` owns motion-graphics direction when the prompt is about motion/graphics rather than a web component.
- `accessible-animation` and `60fps-animation` are mandatory for every motion/animated deliverable.

## If hooks are unavailable in the current harness

Still apply this entire contract: read the matched skill files and digests yourself, follow the same baseline/bundles, and run the production gate or its manual checklist. In hook-capable harnesses, `hooks/keyword-trigger.py` injects this route automatically; in all other harnesses this router skill and the installed instruction block are the automatic entry point.
