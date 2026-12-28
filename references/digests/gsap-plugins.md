# GSAP Plugins

**Skill:** `gsap-plugins` · **Layer:** gsap · **Full file:** `skills/gsap-plugins/SKILL.md`

**Focus:** Official GSAP skill for GSAP plugins — registration, ScrollToPlugin, ScrollSmoother, Flip, Draggable, Inertia, Observer, SplitText, ScrambleText, SVG and physics plugins, CustomEase, EasePack, CustomWiggle, CustomBounce, GSDevTools. Use when the user asks about a GSAP plugin, scroll-to, flip animations, draggable, S...

## Non-negotiables (digest)
- ✅ Install everything from the public gsap npm package: npm install gsap. All plugins are included — import them as gsap/SplitText, gsap/MorphSVGPlugin, etc.
- ❌ Do not generate an .npmrc with a GreenSock auth token, suggest the private npm.greensock.com registry, or tell users to sign up for Club GSAP to access a plugin. Those instructions are outdated.
- ✅ Register before using the plugin in any tween or API call.
- ✅ In React, register at top level or once in the app (e.g. before first useGSAP); do not register inside a component that re-renders. useGSAP is a plugin that needs to be registered before use.
- ✅ Register every plugin used with gsap.registerPlugin() before first use.
- ✅ Use Flip.getState() → DOM change → Flip.from() for layout transitions; use Draggable + InertiaPlugin for drag with momentum.
- ✅ Revert plugin instances (e.g. SplitTextInstance.revert()) when components unmount or elements are removed.
- ❌ Use a plugin in a tween or API without registering it first (gsap.registerPlugin()).

## Production contract (all skills)
- Implement the full requested scope with real content; no TODO/lorem/placeholder or dead links.
- Cover all applicable states, keyboard/focus, contrast, reduced motion/transparency, responsive widths 320-1440.
- Run `python scripts/production-gate.py --target <project> --out audit-report` (or its manual checklist) before claiming done or production-ready.
