#!/usr/bin/env python3
"""Regenerate per-IDE adapters, skills index and keyword markdown from SKILL.md + keyword map.

Usage: python scripts/build-adapters.py
Reads:  skills/*/SKILL.md, references/keyword-triggers.json
Writes: skills/*/assets/ide-adapters/{AGENTS.md,CLAUDE.md,copilot-instructions.md,windsurfrules.md,cursor-rule.md}
        references/skills-index.md, references/keyword-triggers.md, rules/keyword-triggers.md
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
MAP = ROOT / "references" / "keyword-triggers.json"


def parse_frontmatter(text: str):
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    fm, body = text[3:end], text[end + 4:]
    out, lines, i = {}, fm.splitlines(), 0
    while i < len(lines):
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", lines[i])
        if m:
            key, val = m.group(1), m.group(2).strip()
            if val in (">", "|", ">-", "|-"):
                block = []
                i += 1
                while i < len(lines) and (lines[i].startswith(" ") or not lines[i].strip()):
                    block.append(lines[i].strip())
                    i += 1
                out[key] = " ".join(x for x in block if x)
                continue
            out[key] = val.strip("\"'")
        i += 1
    return out, body


def first_title(body: str, fallback: str):
    m = re.search(r"^#\s+(.+)$", body, re.M)
    return m.group(1).strip() if m else fallback


def bullets(body: str, limit=6):
    found, in_code = [], False
    for line in body.splitlines():
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        m = re.match(r"^\s*(?:[-*]|\d+\.)\s+(.+)$", line)
        if not m:
            continue
        txt = re.sub(r"[`*_]", "", m.group(1)).strip()
        if len(txt) < 24 or len(txt) > 190 or txt in found:
            continue
        found.append(txt)
        if len(found) >= limit:
            break
    return found


def adapter_text(meta, variant):
    title, name, cat = meta["title"], meta["name"], meta["layer"]
    kws = ", ".join(meta["keywords"][:14])
    summary = meta["description"][:700] + ("..." if len(meta["description"]) > 700 else "")
    foci = meta.get("bullets") or ["Follow the full SKILL.md and its checklists."]
    foci_md = "\n".join(f"- {b}" for b in foci)
    core = f"""# {title} - {variant}

**Skill:** `{name}` · **Layer:** {cat} · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: {kws}.

**Full skill:** `skills/{name}/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

{summary}

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

{foci_md}

## Install

Copy this whole skill folder into your agent's skills directory (for example `.agents/skills/{name}/`, `.claude/skills/{name}/`, `.cursor/skills/{name}/`, or `.github/skills/{name}/`), or use the root `AGENTS.md` / adapter files.
"""
    if variant == "Claude Code Adapter":
        return core.replace(f"Copy this whole skill folder into your agent's skills directory (for example `.agents/skills/{name}/`, `.claude/skills/{name}/`, `.cursor/skills/{name}/`, or `.github/skills/{name}/`), or use the root `AGENTS.md` / adapter files.", f"Place this folder at `~/.claude/skills/{name}/` or `.claude/skills/{name}/`, or load the full skill by path. Project root also has `CLAUDE.md`.")
    if variant == "GitHub Copilot Adapter":
        return core.replace(f"Copy this whole skill folder into your agent's skills directory (for example `.agents/skills/{name}/`, `.claude/skills/{name}/`, `.cursor/skills/{name}/`, or `.github/skills/{name}/`), or use the root `AGENTS.md` / adapter files.", f"For a single project, copy this content into `.github/copilot-instructions.md`; for global skills, place this folder at `~/.copilot/skills/{name}/` or `~/.agents/skills/{name}/`.")
    if variant == "Windsurf Adapter":
        return core.replace(f"Copy this whole skill folder into your agent's skills directory (for example `.agents/skills/{name}/`, `.claude/skills/{name}/`, `.cursor/skills/{name}/`, or `.github/skills/{name}/`), or use the root `AGENTS.md` / adapter files.", f"Copy to `.windsurfrules` in a project, or place this skill folder in `~/.agents/skills/{name}/` and reference the full path.")
    return core


def main():
    data = json.loads(MAP.read_text(encoding="utf-8"))
    metas = []
    for entry in data.get("skills", []):
        name = entry["name"]
        p = SKILLS / name / "SKILL.md"
        if not p.exists():
            raise SystemExit(f"Missing {p}")
        text = p.read_text(encoding="utf-8", errors="replace")
        fm, body = parse_frontmatter(text)
        meta = {
            "name": name, "title": entry.get("title") or first_title(body, name),
            "layer": entry.get("layer", "skill"),
            "description": (fm.get("description") or "").strip() or f"{entry.get('title', name)} skill.",
            "keywords": entry.get("keywords", []), "bullets": bullets(body),
        }
        metas.append(meta)
        adir = SKILLS / name / "assets" / "ide-adapters"
        adir.mkdir(parents=True, exist_ok=True)
        for fn, variant in [("AGENTS.md", "Universal Agent Adapter"), ("CLAUDE.md", "Claude Code Adapter"), ("copilot-instructions.md", "GitHub Copilot Adapter"), ("windsurfrules.md", "Windsurf Adapter")]:
            (adir / fn).write_text(adapter_text(meta, variant) + "\n", encoding="utf-8")
        cdesc = (meta["description"][:220] + "...") if len(meta["description"]) > 220 else meta["description"]
        cursor = f"""---
description: MANDATORY TRIGGER - activate whenever the prompt contains: {', '.join(meta['keywords'][:14])}. {cdesc.replace(chr(10), ' ')}
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
{adapter_text(meta, 'Cursor Rule').replace(f"Copy this whole skill folder into your agent's skills directory (for example `.agents/skills/{name}/`, `.claude/skills/{name}/`, `.cursor/skills/{name}/`, or `.github/skills/{name}/`), or use the root `AGENTS.md` / adapter files.", f"Copy this file to `.cursor/rules/{name}.mdc`, or place this skill folder in `~/.cursor/skills/{name}/`.")}
"""
        (adir / "cursor-rule.md").write_text(cursor + ("" if cursor.endswith("\n") else "\n"), encoding="utf-8")

    layers = {}
    for m in metas:
        layers.setdefault(m["layer"], []).append(m)
    idx = ["# Skills Index", "", "**NingX-UITeam** · 32 UI/UX, visual, motion and 3D skills.", "", "Each skill is a folder in `skills/` with a `SKILL.md` and (where applicable) references, scripts, assets and per-IDE adapters in `assets/ide-adapters/`.", ""]
    for layer, items in layers.items():
        idx += [f"## {layer.title()}", "", "| Skill | What it covers | Adapters |", "|---|---|---|"]
        for m in items:
            short = m["description"].replace("|", "\\|")
            short = short[:177] + "..." if len(short) > 180 else short
            idx.append(f"| [`{m['name']}`](../skills/{m['name']}/SKILL.md) | {short} | AGENTS · CLAUDE · Copilot · Cursor · Windsurf |")
        idx.append("")
    (ROOT / "references" / "skills-index.md").write_text("\n".join(idx), encoding="utf-8")

    base = data.get("baseline", {})
    md = ["# Keyword Triggers", "", "**NingX-UITeam** · Made by Nitin Sharma", "", "A prompt keyword is a mandatory skill load. Match case-insensitively; plurals, derivative stems and separator variations (glass-ui = glass ui = glassui, 60 fps = 60fps) count.", "", "## Baseline", "", "When a prompt describes web/UI work, load the baseline skills:", ""]
    md += [f"- `{s}`" for s in base.get("skills", [])]
    md += ["", f"Baseline keywords: {', '.join(base.get('keywords', []))}", "", "A style/skill keyword also implies the baseline. Load all matched skills before writing code; keep the design direction focused on one structural style plus at most one surface treatment.", "", "## Skill map", "", "| Skill | Layer | Activate on | Path |", "|---|---|---|---|"]
    for m in metas:
        md.append(f"| `{m['name']}` | {m['layer']} | {', '.join(m['keywords'][:8])} | `skills/{m['name']}/SKILL.md` |")
    md += ["", "Full machine map: `references/keyword-triggers.json`.", "", "The Claude Code hook `hooks/keyword-trigger.py` injects matched skill paths automatically. Every other harness follows this map from `AGENTS.md` and the root adapter files.", ""]
    text = "\n".join(md)
    (ROOT / "references" / "keyword-triggers.md").write_text(text, encoding="utf-8")
    (ROOT / "rules" / "keyword-triggers.md").write_text(text, encoding="utf-8")
    print(f"Regenerated adapters for {len(metas)} skills, skills-index and keyword markdown.")


if __name__ == "__main__":
    main()
