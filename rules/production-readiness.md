# Production Readiness

**Made by Nitin Sharma** · Always loaded for build/change requests.

## Definition of Done

A product is production-ready only when every required gate is **PASS** with evidence:

- [ ] Full requested scope implemented — no stubs, `TODO`, `FIXME`, lorem ipsum, placeholder brands/people, fake stats or dead `href="#"`.
- [ ] Real content, pricing/trust copy accurate; concept/demo data labelled.
- [ ] Every applicable state: default, hover, focus-visible, active, disabled, loading, error, success, empty.
- [ ] Responsive 320/390/768/1280/1440, 200% zoom, reduced motion/transparency, forced colors.
- [ ] Lint, typecheck, tests and production build pass.
- [ ] UI/a11y audit passes; no console errors, broken assets or horizontal overflow.
- [ ] Security audit passes (`rules/frontend-security.md` + `security-audit` skill) with no secrets/high/critical findings.
- [ ] Performance budgets: LCP < 2.5s, INP < 200ms, CLS < 0.1 on mobile.
- [ ] Env validated; `.env.example` exists; secrets ignored and return 404/403 live.
- [ ] CI workflow, headers, cache policy, docs and rollback/known-limits documented.

## Mandatory gate

```bash
python scripts/production-gate.py --target <project> [--url <url>] --out audit-report
```

Writes `audit-report.md` / `audit-report.json`. Statuses: `PASS`, `FAIL`, `NOT VERIFIED`, `NOT APPLICABLE`.

## Hard-stop rules

- Any `FAIL` gate = **NO-SHIP**.
- Any required `NOT VERIFIED` gate = no "production ready" claim; state exactly what must still be run.
- Any secret, high/critical vulnerability, broken build/test, missing error/loading/empty state, accessibility blocker, horizontal overflow, missing reduced-motion handling or placeholder content = **NO-SHIP**.
- Final answer includes gate summary + evidence (`Changed / Verified / Left`).

## Evidence required

Commands/tool versions, report paths, screenshots at tested widths, header values, security verdict, and remaining risks. Numbers, not adjectives.
