#!/usr/bin/env python3
"""NingX-UITeam session brief - SessionStart hook.

Prints the team roster, skill index and keyword map summary so the first turn
knows who exists and which skills are available. No network, no writes, exit 0.
"""
from __future__ import annotations

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TRIGGERS_PATH = os.path.join(HERE, "..", "references", "keyword-triggers.json")


def main() -> int:
    try:
        with open(TRIGGERS_PATH, "r", encoding="utf-8") as fh:
            data = json.load(fh)
    except Exception:
        data = {"skills": [], "baseline": {}}
    lines = ["", "NINGX-UITEAM - Senior UI/UX Design Team (Made by Nitin Sharma)", ""]
    lines.append("Roles: ui-ux-director, design-system-engineer, typography-lead, color-material-designer,")
    lines.append("layout-responsive-engineer, component-systems-engineer, motion-designer, webgl-creative-engineer,")
    lines.append("accessibility-lead, performance-engineer, content-designer, qa-lead.")
    lines.append("")
    base = data.get("baseline", {})
    if base:
        lines.append(f"UI baseline: {', '.join(base.get('skills', []))}")
    skills = data.get("skills", [])
    langs = data.get("languages", {})
    if langs:
        lines.append("Trigger languages: " + ", ".join(f"{k}={len(v)}" for k, v in langs.items()) + " (50+ each required)")
    lines.append(f"Skills ({len(skills)}): " + ", ".join(s.get("name", "?") for s in skills))
    lines.append("")
    lines.append("AUTO-ROUTER: load skills/ningx-ui-router/SKILL.md first. Run `python scripts/route-prompt.py \"<prompt>\" --json`; read every full_skills SKILL.md and every digest_skills file. Every skill must be represented.")
    lines.append("Before non-trivial UI work: state Design Read + dials, pick one structural + at most one surface style, follow AGENTS.md / DESIGN-LAW.md / rules/*.md.")
    lines.append("PRODUCTION GATE: `python scripts/production-gate.py --target <project> --out audit-report`. No done/production-ready claim on FAIL or NOT VERIFIED.")
    lines.append("Never claim done without checks: widths 320-1440, keyboard/focus, contrast, reduced motion, console, performance.")
    lines.append("")
    sys.stdout.write("\n".join(lines))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        sys.stderr.write(f"session-brief: {exc}\n")
        sys.exit(0)
