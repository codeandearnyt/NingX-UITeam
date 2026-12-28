# Production Readiness

**Skill:** `production-readiness` · **Layer:** production · **Full file:** `skills/production-readiness/SKILL.md`

**Focus:** Production-readiness gate for every product — definition of done, full implementation, configuration, environment validation, CI pipeline, build, error handling, observability, caching, security headers, deployment, rollback and evidence report. Use on every build or change before saying production ready, shipped or...

## Non-negotiables (digest)
- [ ] Full requested scope implemented — no stubs, TODO, lorem ipsum, placeholder names, dead href="#", fake metrics or "coming soon" without a path.
- [ ] All states implemented: default, hover, focus-visible, active, disabled, loading, error, success, empty.
- [ ] Real content and accurate numbers/prices; concept/demo data labelled.
- [ ] Responsive 320–1440px, 200% zoom, reduced motion/transparency, forced colors.
- [ ] Build, typecheck, lint and tests pass.
- [ ] Security audit passes (security-audit skill) with no high/critical findings or secrets.
- [ ] Accessibility check passes (automated + manual keyboard).
- [ ] Performance budgets met.

## Production contract (all skills)
- Implement the full requested scope with real content; no TODO/lorem/placeholder or dead links.
- Cover all applicable states, keyboard/focus, contrast, reduced motion/transparency, responsive widths 320-1440.
- Run `python scripts/production-gate.py --target <project> --out audit-report` (or its manual checklist) before claiming done or production-ready.
