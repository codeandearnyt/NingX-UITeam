#!/usr/bin/env python3
"""Generate compact digests for every skill in references/digests/.

Every skill in the trigger map gets a digest so a broad UI/motion prompt can
carry the non-negotiables of all skills without loading all full SKILL.md files.
Usage: python scripts/build-digests.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / "references" / "keyword-triggers.json"
OUT = ROOT / "references" / "digests"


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


def title_of(body: str, fallback: str):
    m = re.search(r"^#\s+(.+)$", body, re.M)
    return m.group(1).strip() if m else fallback


def extract_rules(body: str, limit=8):
    rules, in_code = [], False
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
        txt = re.sub(r"\s+", " ", txt)
        if len(txt) < 24 or txt.lower().startswith(("open http", "see ")):
            continue
        if txt not in rules:
            rules.append(txt[:210])
        if len(rules) >= limit:
            break
    return rules


def main():
    data = json.loads(MAP.read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    entries = data.get("skills", [])
    index = ["# All-Skills Digests", "", "Compact mandatory rules for every NingX-UITeam skill. The router full-loads matched skills and requires these digests for all remaining skills so every skill contributes without blowing context.", ""]
    for e in entries:
        name = e["name"]
        path = ROOT / e["path"]
        text = path.read_text(encoding="utf-8", errors="replace")
        fm, body = parse_frontmatter(text)
        title = title_of(body, e.get("title", name))
        desc = (fm.get("description") or "").strip()
        desc = re.split(r"(?i)\bMANDATORY\b|\bTRIGGER ON\b", desc)[0].strip()
        if len(desc) > 320:
            desc = desc[:317] + "..."
        rules = extract_rules(body)
        lines = [f"# {title}", "", f"**Skill:** `{name}` · **Layer:** {e.get('layer', 'skill')} · **Full file:** `{e['path']}`", "", f"**Focus:** {desc or title}", "", "## Non-negotiables (digest)"]
        lines += [f"- {r}" for r in rules] if rules else ["- Follow the full SKILL.md and its checklists."]
        lines += ["", "## Production contract (all skills)", "- Implement the full requested scope with real content; no TODO/lorem/placeholder or dead links.", "- Cover all applicable states, keyboard/focus, contrast, reduced motion/transparency, responsive widths 320-1440.", "- Run `python scripts/production-gate.py --target <project> --out audit-report` (or its manual checklist) before claiming done or production-ready.", ""]
        (OUT / f"{name}.md").write_text("\n".join(lines), encoding="utf-8")
        index.append(f"- [`{name}`]({name}.md) — {title}")
    (OUT / "INDEX.md").write_text("\n".join(index) + "\n", encoding="utf-8")
    print(f"Generated {len(entries)} skill digests in {OUT}")


if __name__ == "__main__":
    main()
