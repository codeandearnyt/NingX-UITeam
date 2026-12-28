# Frontend Security

**Made by Nitin Sharma** · Always loaded for UI/frontend work.

## Secrets
- Never place API keys, tokens, private keys or service credentials in client code, markup, inline HTML, source maps or git.
- Route secrets through server env/proxy. Provide `.env.example`; keep `.env*`, keys and tokens ignored by git and deploy.
- Audit git history/staged diffs before shipping.

## XSS and safe rendering
- Escape dynamic HTML; prefer textContent/DOM APIs or safe templating.
- Never pass untrusted data to `innerHTML`/`dangerouslySetInnerHTML`; if unavoidable, sanitize with a maintained library (e.g. DOMPurify).
- Sanitize/validate URLs (block `javascript:`, `data:text/html`); validate/sanitize localStorage reads before rendering.
- Avoid eval, new Function, string setTimeout with user input.
- Set a Content-Security-Policy; avoid `unsafe-eval`; document unavoidable `unsafe-inline` for inline SPA styles/scripts.

## Forms and APIs
- Validate client for UX, server for security. Never trust client checks.
- Secure auth: verified sessions/JWT, HttpOnly/Secure/SameSite cookies, expiry, logout, CSRF protection where cookie-based.
- Enforce server-side authorization/RBAC for every resource and admin route; never rely on hidden UI links.
- Rate-limit auth, API and sensitive mutation endpoints.
- CORS: explicit allowed origins; never wildcard with credentials.
- Safe error messages; no stack traces/internal IDs to users; log server-side.

## Headers and platform
- HSTS, X-Content-Type-Options: nosniff, Referrer-Policy, X-Frame-Options/frame-ancestors, Permissions-Policy, COOP/CORP where appropriate.
- Disable debug/verbose errors in production. Keep `.env`, `.git`, backups, configs, source maps private (return 404/403).
- Audit/update vulnerable dependencies; pin/limit third-party scripts.

## Checks
- [ ] No secrets/keys in client bundle or git.
- [ ] All dynamic rendering escaped/sanitized; localStorage validated.
- [ ] Auth/session flags; server-side authorization on resources.
- [ ] CORS explicit; rate limits on sensitive endpoints.
- [ ] Security headers verified live; secrets files 404/403.
- [ ] Dependency audit run; unused packages removed.
