# Keyword Triggers

**NingX-UITeam** · Made by Nitin Sharma

A prompt keyword is a mandatory skill load. Match case-insensitively; plurals, derivative stems and separator variations (glass-ui = glass ui = glassui, 60 fps = 60fps) count.

## Baseline

When a prompt describes web/UI work, load the baseline skills:

- `ui-ux-pro`
- `frontend-design`
- `design-taste-frontend`

Baseline keywords: website, web site, webpage, web page, landing page, web app, web application, frontend, front-end, ui, ux, ui/ux, user interface, web design, page design, component, components, dashboard, portfolio, pricing page, hero section, responsive, mobile design, design, css, tailwind, figma, theme, layout

A style/skill keyword also implies the baseline. Load all matched skills before writing code; keep the design direction focused on one structural style plus at most one surface treatment.

## Skill map

| Skill | Layer | Activate on | Path |
|---|---|---|---|
| `ui-ux-pro` | core | ui/ux, ui ux, design system, redesign, ui audit, ux audit, design audit, typography | `skills/ui-ux-pro/SKILL.md` |
| `frontend-design` | core | frontend design, art direction, visual identity, aesthetic direction, distinctive design, creative direction, design composition, page design | `skills/frontend-design/SKILL.md` |
| `design-taste-frontend` | core | anti-slop, design taste, template look, generic design, ai slop, landing page, portfolio design, redesign | `skills/design-taste-frontend/SKILL.md` |
| `glassmorphism` | core | glassmorphism, glassmorphic, glass ui, glass-ui, glass card, glass panel, glass effect, frosted glass | `skills/glassmorphism/SKILL.md` |
| `color-motion` | visual | color palette, colour palette, oklch, gradient, color grading, color interpolation, muddy gradient, gamma | `skills/color-motion/SKILL.md` |
| `kinetic-typography` | visual | kinetic typography, text reveal, split text, headline animation, character stagger, variable font weight, text on a path, animated title | `skills/kinetic-typography/SKILL.md` |
| `svg-animation` | visual | svg animation, animate svg, stroke-dashoffset, draw-on, path morph, motion path, animated icon, svg line | `skills/svg-animation/SKILL.md` |
| `logo-animation` | visual | logo animation, logo intro, logo reveal, brand reveal, app splash, stinger, bumper, brand mark animation | `skills/logo-animation/SKILL.md` |
| `isometric-animation` | visual | isometric, isometric animation, 2.5d, iso illustration, isometric scene | `skills/isometric-animation/SKILL.md` |
| `scroll-world` | visual | scroll world, scroll-scrubbed, scroll scrubbed, scroll flythrough, camera fly, scroll experience, immersive scroll | `skills/scroll-world/SKILL.md` |
| `60fps-animation` | motion | 60fps, 60 fps, 60-fps, janky animation, janky scroll, choppy animation, layout thrashing, flip animation | `skills/60fps-animation/SKILL.md` |
| `accessible-animation` | motion | prefers-reduced-motion, prefers reduced motion, reduced motion, accessible animation, motion sickness, vestibular, reduce motion, wcag 2.3.3 | `skills/accessible-animation/SKILL.md` |
| `animation-principles` | motion | animation principles, easing, ease curve, animation timing, natural motion, animation feels stiff, floaty animation, overshoot | `skills/animation-principles/SKILL.md` |
| `micro-interaction` | motion | micro-interaction, microinteraction, micro interaction, hover effect, press effect, toggle animation, like button, toast animation | `skills/micro-interaction/SKILL.md` |
| `motion-framer` | motion | motion/react, framer motion, framer-motion, animatepresence, layoutid, usemotionvalue, motion components, variants animation | `skills/motion-framer/SKILL.md` |
| `motion-background` | motion | animated background, mesh gradient, aurora background, gradient background, shader background, particle background, constellation background, animated gradient | `skills/motion-background/SKILL.md` |
| `page-transition-animation` | motion | page transition, route transition, view transitions, view transition api, page crossfade, animate route change, navigation animation | `skills/page-transition-animation/SKILL.md` |
| `brand-motion-guidelines` | motion | motion guidelines, motion system, brand motion, motion tokens, motion language, animation guidelines, motion design system, easing tokens | `skills/brand-motion-guidelines/SKILL.md` |
| `particle-system` | motion | particle system, particles, confetti, constellation, flow field, curl noise, gpu particles, particle emitter | `skills/particle-system/SKILL.md` |
| `threejs-animation` | 3d | three.js, threejs, three js, webgl scene, webgl background, 3d hero, react three fiber, r3f | `skills/threejs-animation/SKILL.md` |
| `shader-glsl` | 3d | glsl, shader background, shader hero, fragment shader, vertex shader, shadertoy, raymarch, raymarching | `skills/shader-glsl/SKILL.md` |
| `gsap-core` | gsap | gsap, gsap.to, gsap.from, gsap.fromto, gsap.set, gsap timeline, greensock | `skills/gsap-core/SKILL.md` |
| `gsap-frameworks` | gsap | gsap vue, gsap svelte, gsap react, gsap next, gsap matchmedia, gsap cleanup, usegsap | `skills/gsap-frameworks/SKILL.md` |
| `gsap-performance` | gsap | gsap performance, gsap jank, gsap scroll performance, gsap lag, gsap will-change | `skills/gsap-performance/SKILL.md` |
| `gsap-plugins` | gsap | gsap plugin, scrolltoplugin, scroll smoother, flip plugin, draggable, inertiaplugin, observer plugin, splittext | `skills/gsap-plugins/SKILL.md` |
| `gsap-react` | gsap | gsap react, usegsap, gsap usegsap, react gsap, gsap context react | `skills/gsap-react/SKILL.md` |
| `gsap-scrolltrigger` | gsap | scrolltrigger, gsap scroll, gsap scrolltrigger, scroll scrub, pin animation, pinned scroll, sticky scroll animation | `skills/gsap-scrolltrigger/SKILL.md` |
| `gsap-timeline` | gsap | gsap timeline, timeline animation, sequence animation, position parameter, gsap stagger | `skills/gsap-timeline/SKILL.md` |
| `gsap-utils` | gsap | gsap utils, gsap clamp, maprange, gsap wrap, gsap quickto, gsap random, gsap snap | `skills/gsap-utils/SKILL.md` |
| `gsap-web` | gsap | gsap web, scroll animation, scrolltrigger, lenis, smooth scroll, horizontal scroll, scroll pin, scroll scrubbing | `skills/gsap-web/SKILL.md` |
| `web-artifacts-builder` | product | web artifact, html artifact, claude artifact, multi-component artifact, artifact builder, interactive artifact | `skills/web-artifacts-builder/SKILL.md` |
| `vercel-react-native-skills` | product | react native, react-native, expo, mobile ui, native app, flatlist, react native performance, mobile interface | `skills/vercel-react-native-skills/SKILL.md` |

Full machine map: `references/keyword-triggers.json`.

The Claude Code hook `hooks/keyword-trigger.py` injects matched skill paths automatically. Every other harness follows this map from `AGENTS.md` and the root adapter files.
