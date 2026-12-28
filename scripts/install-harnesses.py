#!/usr/bin/env python3
"""NingX-UITeam installer for AI IDEs and coding agents.

Copies all skills from this repository into each supported harness's skill
directories and writes a managed instruction block into its global or project
instruction file. No network. No third-party dependencies.

Examples:
  python scripts/install-harnesses.py --list
  python scripts/install-harnesses.py --harness all --scope global --dry-run
  python scripts/install-harnesses.py --harness all --scope global
  python scripts/install-harnesses.py --harness cursor --scope project --project-dir .
  python scripts/install-harnesses.py --harness all --scope global --uninstall
  python scripts/install-harnesses.py --harness all --scope global --home C:/temp/home
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_SRC = ROOT / "skills"
BEGIN = "<!-- ningx-uiteam:begin (managed by NingX UI Installer) -->"
END = "<!-- ningx-uiteam:end -->"

HARNESSES = {
    "claude-code": {
        "label": "Claude Code",
        "global": {"skills": ["~/.claude/skills"], "instructions": [("~/.claude/CLAUDE.md", "block")]},
        "project": {"skills": [".claude/skills"], "instructions": [("CLAUDE.md", "block")]},
    },
    "codex": {
        "label": "Codex",
        "global": {"skills": ["~/.agents/skills"], "instructions": [("~/.codex/AGENTS.md", "block")]},
        "project": {"skills": [".agents/skills"], "instructions": [("AGENTS.md", "block")]},
    },
    "opencode": {
        "label": "OpenCode",
        "global": {"skills": ["~/.config/opencode/skills"], "instructions": [("~/.config/opencode/AGENTS.md", "block")]},
        "project": {"skills": [".opencode/skills"], "instructions": [("AGENTS.md", "block")]},
    },
    "cursor": {
        "label": "Cursor",
        "global": {"skills": ["~/.cursor/skills"], "instructions": [("~/.cursor/rules/ningx-uiteam.mdc", "mdc")]},
        "project": {"skills": [".cursor/skills"], "instructions": [(".cursor/rules/ningx-uiteam.mdc", "mdc")]},
    },
    "copilot": {
        "label": "GitHub Copilot / VS Code",
        "global": {"skills": ["~/.copilot/skills", "~/.agents/skills"], "instructions": [("~/.copilot/copilot-instructions.md", "block")]},
        "project": {"skills": [".github/skills"], "instructions": [(".github/copilot-instructions.md", "block")]},
    },
    "windsurf": {
        "label": "Windsurf",
        "global": {"skills": ["~/.agents/skills"], "instructions": [("~/.codeium/windsurf/memories/global_rules.md", "block")]},
        "project": {"skills": [".agents/skills"], "instructions": [(".windsurfrules", "block")]},
    },
    "antigravity": {
        "label": "Antigravity / Gemini",
        "global": {"skills": ["~/.gemini/config/skills", "~/.agents/skills"], "instructions": [("~/.gemini/AGENTS.md", "block")]},
        "project": {"skills": [".agents/skills"], "instructions": [("GEMINI.md", "block")]},
    },
    "generic": {
        "label": "Cline / Roo Code / generic Agent Skills client",
        "global": {"skills": ["~/.agents/skills"], "instructions": [("~/.agents/AGENTS.md", "block")]},
        "project": {"skills": [".agents/skills"], "instructions": [("AGENTS.md", "block")]},
    },
    "patch-coder": {
        "label": "PATCH CODER / Agent Skills catalog",
        "global": {"skills": ["~/.agents/skills"], "instructions": [("~/.agents/AGENTS.md", "block")]},
        "project": {"skills": [".agents/skills"], "instructions": [("AGENTS.md", "block")]},
    },
}


def skill_names():
    if not SKILLS_SRC.is_dir():
        return []
    return sorted(p.name for p in SKILLS_SRC.iterdir() if p.is_dir() and (p / "SKILL.md").is_file())


def resolve_target(base: Path, raw: str) -> Path:
    if raw.startswith("~/"):
        return base / raw[2:]
    return base / raw


def managed_block(target_skill_dirs):
    repo = ROOT.as_posix()
    skill_paths = ", ".join(d.as_posix() for d in target_skill_dirs)
    return "\n".join([
        BEGIN,
        "# NingX-UITeam - managed instruction block (Made by Nitin Sharma)",
        f"Repository: {repo}",
        f"NingX-UITeam skills installed at: {skill_paths}",
        "",
        "You are operating with NingX-UITeam, a senior UI/UX design team.",
        "AUTO-TRIGGER: load `ningx-ui-router` first on every UI/motion/design/motion-graphics/website/component prompt, or run `python scripts/route-prompt.py \"<prompt>\" --json`.",
        "Read the constitution and rules before UI work:",
        f"- {repo}/AGENTS.md",
        f"- {repo}/DESIGN-LAW.md",
        f"- {repo}/rules/*.md (design quality, anti-slop, typography, color/material, layout, motion, accessibility, performance, security)",
        f"- Keyword routing: {repo}/references/keyword-triggers.json",
        "",
        "Mandatory behavior:",
        "1. Scan the prompt keywords (English, Hinglish, Hindi/Devanagari - 50+ each). A match is a mandatory load before writing code; load the router + every full_skills path and read every remaining skill digest.",
        "2. Any UI/web keyword also loads the baseline: ui-ux-pro, frontend-design, design-taste-frontend, accessible-animation, 60fps-animation, production-readiness, security-audit, qa-automation.",
        "3. Before non-trivial UI work, state a Design Read and set DESIGN_VARIANCE / MOTION_INTENSITY / VISUAL_DENSITY. Pick one structural style + at most one surface style from DESIGN-LAW.md.",
        "4. Audit existing UI before changing it; preserve URLs, nav labels, form field names/order, analytics hooks and legal copy unless approved.",
        "5. Ten non-negotiables: tokens not hex in components; no outline:none without replacement; alt on every image; no transition:all; reduced-motion handling; labels on every input; max two style treatments; no emoji icons in serious UI; no placeholder/banned copy; no done-claim without a check.",
        "6. Production contract: implement full scope, all states, real content. Run `python scripts/production-gate.py --target <project> --out audit-report` (or its manual checklist) before saying done/production-ready. Gate FAIL or NOT VERIFIED = no ship.",
        "7. Verify: keyboard, focus, contrast, 320-1440 widths, 200% zoom, reduced motion/transparency, console, performance. Report Changed / Verified / Left.",
        END,
    ])


def strip_managed_block(text: str) -> tuple[str, bool]:
    pattern = re.compile(re.escape(BEGIN) + r".*?" + re.escape(END) + r"\n?", re.S)
    if not pattern.search(text):
        return text, False
    return pattern.sub("", text).rstrip() + "\n", True


def upsert_block(file_path: Path, kind: str, block: str, dry_run: bool):
    existing = file_path.read_text(encoding="utf-8") if file_path.exists() else ""
    pattern = re.compile(re.escape(BEGIN) + r".*?" + re.escape(END), re.S)
    if pattern.search(existing):
        new = pattern.sub(lambda _: block, existing, count=1)
    elif existing.strip():
        new = existing.rstrip() + "\n\n" + block + "\n"
    elif kind == "mdc":
        fm = '---\ndescription: NingX-UITeam - senior UI/UX design team rules for Cursor\nglobs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]\nalwaysApply: true\n---\n\n'
        new = fm + block + "\n"
    else:
        new = block + "\n"
    if not dry_run:
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text(new, encoding="utf-8")
    return new


def run(args):
    names = skill_names()
    if not names:
        raise SystemExit(f"No skills found under {SKILLS_SRC}")
    selected = []
    for raw in args.harness.split(","):
        raw = raw.strip()
        if raw == "all":
            selected = list(HARNESSES.keys())
            break
        if raw not in HARNESSES:
            raise SystemExit(f"Unknown harness '{raw}'. Use: {', '.join(['all'] + list(HARNESSES))}")
        if raw not in selected:
            selected.append(raw)
    if not selected:
        selected = list(HARNESSES.keys())

    if args.list:
        print(f"NingX-UITeam installer - {len(names)} skills, root={ROOT.as_posix()}")
        for hid, spec in HARNESSES.items():
            g, p = spec["global"], spec["project"]
            print(f"\n{hid} ({spec['label']})")
            print("  global skills:  " + ", ".join(g["skills"]))
            print("  global instr:   " + ", ".join(f"{f} [{k}]" for f, k in g["instructions"]))
            print("  project skills: " + ", ".join(p["skills"]))
            print("  project instr:  " + ", ".join(f"{f} [{k}]" for f, k in p["instructions"]))
        return 0

    home = Path(args.home).expanduser().resolve() if args.home else Path.home()
    project = Path(args.project_dir).expanduser().resolve() if args.project_dir else Path.cwd()
    if args.scope == "project" and not project.exists():
        raise SystemExit(f"Project directory does not exist: {project}")

    if not args.uninstall and not args.dry_run and not args.home and args.scope == "project" and project == Path.home():
        raise SystemExit("Refusing to install project scope into the home directory. Pass --project-dir.")

    for hid in selected:
        spec = HARNESSES[hid]
        conf = spec[args.scope]
        base = home if args.scope == "global" else project
        skill_dirs = [resolve_target(base, p) for p in conf["skills"]]
        print(f"\n{'[dry-run] ' if args.dry_run else ''}{'UNINSTALL' if args.uninstall else 'INSTALL'} {hid} ({spec['label']}) [{args.scope}]")

        if args.uninstall:
            removed_any = 0
            for sd in skill_dirs:
                for name in names:
                    target = sd / name
                    if target.exists():
                        print(f"  remove skill {target.as_posix()}")
                        removed_any += 1
                        if not args.dry_run:
                            shutil.rmtree(target)
                if sd.exists() and not args.dry_run:
                    try:
                        if not any(sd.iterdir()):
                            sd.rmdir()
                    except OSError:
                        pass
            for raw_file, kind in conf["instructions"]:
                fp = resolve_target(base, raw_file)
                if fp.exists():
                    old = fp.read_text(encoding="utf-8")
                    stripped, did = strip_managed_block(old)
                    if did:
                        print(f"  strip managed block from {fp.as_posix()}")
                        if not args.dry_run:
                            only_frontmatter = stripped.strip().startswith("---") and stripped.strip().endswith("---") and stripped.count("---") == 2
                            if not stripped.strip() or only_frontmatter:
                                fp.unlink()
                            else:
                                fp.write_text(stripped, encoding="utf-8")
                    elif fp.name in ("ningx-uiteam.mdc",):
                        # empty/stale file created by an older install
                        if not old.replace("---", "").strip() and not args.dry_run:
                            fp.unlink()
            print(f"  removed {removed_any} skill folder(s)")
            continue

        for sd in skill_dirs:
            print(f"  copy {len(names)} skills -> {sd.as_posix()}")
            if not args.dry_run:
                sd.mkdir(parents=True, exist_ok=True)
                for name in names:
                    src = SKILLS_SRC / name
                    dst = sd / name
                    shutil.copytree(src, dst, dirs_exist_ok=True, ignore=shutil.ignore_patterns(".git", "__pycache__", "node_modules"))
        block = managed_block(skill_dirs)
        for raw_file, kind in conf["instructions"]:
            fp = resolve_target(base, raw_file)
            print(f"  write managed instruction block -> {fp.as_posix()}")
            upsert_block(fp, kind, block, args.dry_run)
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description="Install NingX-UITeam skills and instruction blocks into AI IDEs / coding agents.")
    p.add_argument("--harness", default="all", help="all, one harness id, or comma-separated ids: " + ", ".join(HARNESSES))
    p.add_argument("--scope", choices=("global", "project"), default="global")
    p.add_argument("--project-dir", default=None, help="Project root for --scope project (default: cwd)")
    p.add_argument("--home", default=None, help="Override home directory (useful for tests/dry runs)")
    p.add_argument("--dry-run", action="store_true", help="Print actions without writing")
    p.add_argument("--uninstall", action="store_true", help="Remove copied skills and managed blocks")
    p.add_argument("--list", action="store_true", help="List harness ids and target paths")
    args = p.parse_args(argv)
    return run(args)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(130)
