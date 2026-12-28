# Web Artifacts Builder

**Skill:** `web-artifacts-builder` · **Layer:** product · **Full file:** `skills/web-artifacts-builder/SKILL.md`

**Focus:** Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies (React, Tailwind CSS, shadcn/ui). Use for complex artifacts requiring state management, routing, or shadcn/ui components - not for simple single-file HTML/JSX artifacts.

## Non-negotiables (digest)
- Initialize the frontend repo using scripts/init-artifact.sh
- Develop your artifact by editing the generated code
- Bundle all code into a single HTML file using scripts/bundle-artifact.sh
- Display artifact to user
- (Optional) Test the artifact
- ✅ React + TypeScript (via Vite)
- ✅ Tailwind CSS 3.4.1 with shadcn/ui theming system
- ✅ Path aliases (@/) configured

## Production contract (all skills)
- Implement the full requested scope with real content; no TODO/lorem/placeholder or dead links.
- Cover all applicable states, keyboard/focus, contrast, reduced motion/transparency, responsive widths 320-1440.
- Run `python scripts/production-gate.py --target <project> --out audit-report` (or its manual checklist) before claiming done or production-ready.
