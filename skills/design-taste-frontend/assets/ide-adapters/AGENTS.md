# tasteskill: Anti-Slop Frontend Skill - Universal Agent Adapter

**Skill:** `design-taste-frontend` · **Layer:** core · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: anti-slop, design taste, template look, generic design, ai slop, landing page, portfolio design, redesign, taste, premium landing, hero section, page redesign, ui, design.

**Full skill:** `skills/design-taste-frontend/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

Anti-slop frontend skill for landing pages, portfolios, and redesigns. The agent reads the brief, infers the right design direction, and ships interfaces that do not look templated. Real design systems when applicable, audit-first on redesigns, strict pre-flight check. TRIGGER ON - anti-slop, design taste, template look, generic design, ai slop, landing page, portfolio design, redesign, taste, premium landing, hero section, page redesign, ui, design, website, web design.

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- Page kind - landing (SaaS / consumer / agency / event), portfolio (dev / designer / creative studio), redesign (preserve vs overhaul), editorial / blog.
- Reference signals - URLs they linked, screenshots they pasted, products they named, brands they're competing with.
- Audience - B2B procurement panel vs. design-conscious consumer vs. recruiter scanning a portfolio. The audience picks the aesthetic, not your taste.
- Brand assets that already exist - logo, color, type, photography. For redesigns, these are starting material, not optional input (see Section 11).
- Quiet constraints - accessibility-first audiences, public-sector, regulated industries, trust-first commerce, kids' products. These constraints OVERRIDE aesthetic preference.
- "Reading this as: B2B SaaS landing for technical buyers, with a Linear-style minimalist language, leaning toward Tailwind utilities + Geist + restrained motion."

## Install

Copy this whole skill folder into your agent's skills directory (for example `.agents/skills/design-taste-frontend/`, `.claude/skills/design-taste-frontend/`, `.cursor/skills/design-taste-frontend/`, or `.github/skills/design-taste-frontend/`), or use the root `AGENTS.md` / adapter files.

