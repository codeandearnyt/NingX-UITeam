---
description: Run the deterministic UI/motion trigger router on a prompt and print the mandatory full-load skills, all-skill digests, matched languages and bundles. Use before any build or when debugging why skills did/did not load.
argument-hint: <prompt>
---

# /route-check

1. Run `python scripts/route-prompt.py "<prompt>" --json` (or call the router logic from `hooks/router_core.py`).
2. Confirm `intent: true` for any UI, UX, design, frontend, website, motion, motion graphics, animation, 3D, shader, GSAP, React Native, audit, security or production prompt.
3. Read every `full_skills` SKILL.md and every `digest_skills` file before coding.
4. If `intent` is false on an obvious UI/motion prompt, add the missing keyword(s) to `references/keyword-triggers.json` (English, Hinglish, and Hindi each require 50+ keywords), run `build-adapters.py` + `build-digests.py`, and add a regression case in `evals/trigger-cases.json`.
5. Report matched languages/bundles, full skill count, digest count, and confirm full ∪ digest = all skills.
