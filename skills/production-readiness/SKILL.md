---

name: production-readiness
description: Production-readiness gate for every product — definition of done, full implementation, configuration, environment validation, CI pipeline, build, error handling, observability, caching, security headers, deployment, rollback and evidence report. Use on every build or change before saying production ready, shipped or done. TRIGGER ON - production, production ready, production-ready, ready for production, deploy, deployment, ship, launch, release, definition of done, ci pipeline, env, environment variables, rollback, observability, monitoring.
---

# Production Readiness

A product is production-ready only when every gate below is **PASS** with evidence. "It works on my machine" is not evidence.

## Definition of Done

- [ ] Full requested scope implemented — no stubs, `TODO`, lorem ipsum, placeholder names, dead `href="#"`, fake metrics or "coming soon" without a path.
- [ ] All states implemented: default, hover, focus-visible, active, disabled, loading, error, success, empty.
- [ ] Real content and accurate numbers/prices; concept/demo data labelled.
- [ ] Responsive 320–1440px, 200% zoom, reduced motion/transparency, forced colors.
- [ ] Build, typecheck, lint and tests pass.
- [ ] Security audit passes (`security-audit` skill) with no high/critical findings or secrets.
- [ ] Accessibility check passes (automated + manual keyboard).
- [ ] Performance budgets met.
- [ ] Release/deploy configuration and docs exist.

## Environment and configuration

- Validate required env vars at boot; fail fast with a clear message; never print secret values.
- Provide `.env.example`; keep `.env*`, keys, tokens, local state out of git and deploy artifacts.
- No hardcoded API URLs/keys in client bundles; route secrets through service env/proxy.
- Separate development/production config; disable debug mode and stack traces in production.
- Document setup, scripts, env, deployment and rollback in README.

## Build and CI

- Use a reproducible package manager lockfile; pin supported Node/Python versions.
- CI must run: install (frozen lock), lint, typecheck, tests, build, secret scan, dependency audit, SAST and UI gate where browser available.
- Required checks must block merge/deploy. No skipping hooks or tests to make CI green.
- Store build artifacts with immutable cache headers and content hashes; HTML revalidates.
- Provide GitHub Actions workflow templates: `templates/ci/production-ci.yml`.

## Application behavior

- Every async action has loading, error, success, empty and retry/recovery paths.
- Inputs validated on client and server; errors are specific and actionable.
- Auth: secure session/JWT, HttpOnly/Secure/SameSite cookies, expiry/logout, password reset, rate limiting.
- Authorization enforced server-side per resource; admin routes never rely on hidden UI.
- Payments/checkout: idempotency, webhook signature verification, no client-side price trust, clear demo/live states.
- Graceful degradation: offline, slow network, missing images, failed API, WebGL fallback.
- Database: parameterized queries/ORM, least privilege, migrations planned, backups.

## HTTP, caching and headers

- Content-Security-Policy, HSTS, X-Content-Type-Options: nosniff, Referrer-Policy, X-Frame-Options/frame-ancestors, Permissions-Policy, COOP/CORP where appropriate.
- CORS explicit allowlist; never wildcard with credentials.
- `Cache-Control: public, max-age=31536000, immutable` for hashed assets; short revalidation for HTML.
- Compress with Brotli/gzip; serve HTTPS/HTTP2+.
- Remove exposed `.env`, `.git`, source maps with secrets, backups, tokens, config dumps — verify 404/403 live.

## Observability and operations

- Structured logs without secrets; error tracking; uptime/health check.
- Analytics events documented and privacy-safe.
- Document rollback: previous deployment, DB migration rollback, feature flags if risky.
- Rate limiting on auth, API and sensitive mutations.
- Dependency update policy; vulnerability monitoring.

## Production gate

Preferred command:

```bash
python scripts/production-gate.py --target <project> --out audit-report
```

It runs completeness, build/test, security scan and (when Playwright/browser is available) UI audit; writes `audit-report.md` + `audit-report.json`.

Hard statuses: `PASS`, `FAIL`, `NOT VERIFIED`. Never convert `NOT VERIFIED` into `PASS` silently. Final response must list status per gate and leftover risks.

## No-ship conditions

- any `FAIL` gate, any high/critical vulnerability, any secret in code/git, missing tests for critical path, broken build, placeholder content, missing error/empty/loading states, inaccessible primary flow, or no evidence.
