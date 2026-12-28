---
description: Final gates: accessibility, widths, states, reduced motion, performance, console, content and secrets.
argument-hint: [scope]
---

# /ship-check

1. Confirm Design Read/direction and that matched skills were loaded.
2. Run available automated checks (`scripts/verify.py` for this repo; project audit/contrast scripts where present).
3. Manually verify keyboard flow, dialogs, focus, reduced motion, 320-1440 overflow, 200% zoom, loading/error/empty states.
4. Check content/pricing/demo disclaimers, console errors, broken assets, exposed secrets and production headers.
5. Return ship / no-ship with hard-gate status, rubric score, evidence and leftover risks.

Follow `AGENTS.md` and `DESIGN-LAW.md`. Cite the rule or skill that supports each finding or decision.
