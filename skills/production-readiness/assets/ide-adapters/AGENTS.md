# Production Readiness - Universal Agent Adapter

**Skill:** `production-readiness` · **Layer:** production · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: production, production ready, production-ready, ready for production, deploy, deployment, ship, launch, release, definition of done, ci pipeline, env, environment variables, rollback.

**Full skill:** `skills/production-readiness/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

Production-readiness gate for every product — definition of done, full implementation, configuration, environment validation, CI pipeline, build, error handling, observability, caching, security headers, deployment, rollback and evidence report. Use on every build or change before saying production ready, shipped or done. TRIGGER ON - production, production ready, production-ready, ready for production, deploy, deployment, ship, launch, release, definition of done, ci pipeline, env, environment variables, rollback, observability, monitoring.

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- [ ] Full requested scope implemented — no stubs, TODO, lorem ipsum, placeholder names, dead href="#", fake metrics or "coming soon" without a path.
- [ ] All states implemented: default, hover, focus-visible, active, disabled, loading, error, success, empty.
- [ ] Real content and accurate numbers/prices; concept/demo data labelled.
- [ ] Responsive 320–1440px, 200% zoom, reduced motion/transparency, forced colors.
- [ ] Build, typecheck, lint and tests pass.
- [ ] Security audit passes (security-audit skill) with no high/critical findings or secrets.

## Install

Copy this whole skill folder into your agent's skills directory (for example `.agents/skills/production-readiness/`, `.claude/skills/production-readiness/`, `.cursor/skills/production-readiness/`, or `.github/skills/production-readiness/`), or use the root `AGENTS.md` / adapter files.

