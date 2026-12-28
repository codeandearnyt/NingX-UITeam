# Particle System

**Skill:** `particle-system` · **Layer:** motion · **Full file:** `skills/particle-system/SKILL.md`

**Focus:** This skill should be used when the user asks to "build a particle system", "make confetti/snow/smoke/sparks", "create a connected-dot/constellation network background", "add a flow-field or curl-noise particle effect", "render thousands of GPU particles with Three.js Points", or "animate emitters with forces". Cover...

## Non-negotiables (digest)
- Particle/constellation backgrounds and ambient motion.
- Celebratory bursts: confetti, sparks. Weather: snow, rain. Volumetric: smoke.
- Flow-field / curl-noise swirls and data-driven point clouds.
- Connected-dot networks (lines between nearby particles).
- Burst (confetti, sparks): spawn N particles at once at a point with randomized angle/speed within a cone, then let gravity + drag take over. No respawn — remove when dead.
- Continuous (snow, smoke): spawn a steady rate; respawn dead particles at the top/source.
- One .html: for canvas, the simulation + 2D draw loop in one inline <script>; for GPU points, importmap pins three to a CDN with the Points setup inline.
- Drive the sim from one accumulated time (sum of clamped dt, or clock.getElapsedTime() / utime for GPU). No Date.now() scattered per particle.

## Production contract (all skills)
- Implement the full requested scope with real content; no TODO/lorem/placeholder or dead links.
- Cover all applicable states, keyboard/focus, contrast, reduced motion/transparency, responsive widths 320-1440.
- Run `python scripts/production-gate.py --target <project> --out audit-report` (or its manual checklist) before claiming done or production-ready.
