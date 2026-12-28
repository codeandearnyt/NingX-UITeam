#!/usr/bin/env python3
"""NingX-UITeam keyword trigger - UserPromptSubmit hook.

Reads the prompt from Claude Code hook JSON (or plain stdin), matches it against
references/keyword-triggers.json and prints the exact SKILL.md paths to load.
Loose matching: case-insensitive, plurals/derivatives, optional separators
(`glass-ui` == `glass ui` == `glassui`, `60 fps` == `60fps`).
No network, no writes, exits 0 always so a hook bug never breaks a session.
"""
from __future__ import annotations

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TRIGGERS_PATH = os.path.join(HERE, "..", "references", "keyword-triggers.json")
MAX_SKILLS = 64
STRIP_SUFFIXES = (
    "ization", "izations", "istic", "istics", "ism", "ical", "ing", "ity",
    "ist", "ed", "es", "al", "ic", "ly", "y", "s",
)
DERIVATIONS = r"(?:s|es|e|ed|ing|ism|ist|istic|istics|ic|ical|ically|ity|ities|ization|izations|ly|y)?"


def load_map():
    with open(TRIGGERS_PATH, "r", encoding="utf-8") as fh:
        return json.load(fh)


def read_prompt() -> str:
    raw = sys.stdin.read()
    if not raw.strip():
        return ""
    try:
        payload = json.loads(raw)
    except ValueError:
        return raw
    if isinstance(payload, dict):
        for key in ("prompt", "user_prompt", "message", "text"):
            value = payload.get(key)
            if isinstance(value, str):
                return value
    return ""


def normalize(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[-_/]+", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def phrase_pattern(keyword: str):
    parts = [p for p in keyword.split(" ") if p]
    if not parts:
        return None
    body = r"[\s]*".join(re.escape(p) for p in parts)
    if re.match(r"[a-z0-9]", parts[0]):
        body = r"(?<![a-z0-9])" + body
    if re.search(r"[a-z0-9]$", parts[-1]):
        body = body + r"(?![a-z0-9])"
    return re.compile(body, re.IGNORECASE)


def stem_pattern(keyword: str):
    if not re.fullmatch(r"[a-z0-9]+", keyword) or len(keyword) < 4:
        return None
    stem = keyword
    for suffix in STRIP_SUFFIXES:
        if keyword.endswith(suffix) and len(keyword) - len(suffix) >= 4:
            stem = keyword[: -len(suffix)]
            break
    return re.compile(r"(?<![a-z0-9])" + re.escape(stem) + DERIVATIONS + r"(?![a-z0-9])", re.IGNORECASE)


def compact_pattern(keyword: str):
    parts = [p for p in keyword.split(" ") if p]
    if len(parts) < 2:
        return None
    return re.compile(r"(?<![a-z0-9])" + "".join(re.escape(p) for p in parts) + r"(?![a-z0-9])", re.IGNORECASE)


def build_patterns(keywords):
    seen, patterns = set(), []
    for raw in keywords:
        kw = normalize(raw)
        if not kw or kw in seen:
            continue
        seen.add(kw)
        for pat in (phrase_pattern(kw), stem_pattern(kw), compact_pattern(kw)):
            if pat is not None:
                patterns.append((raw, pat))
    return patterns


def matched(prompt: str, patterns):
    hits, seen = [], set()
    for label, pat in patterns:
        key = label.lower()
        if key in seen:
            continue
        if pat.search(prompt):
            seen.add(key)
            hits.append(label)
    return hits


def main() -> int:
    prompt = normalize(read_prompt())
    if not prompt:
        return 0
    data = load_map()

    hits = []
    for entry in data.get("skills", []):
        found = matched(prompt, build_patterns(entry.get("keywords", [])))
        if found:
            hits.append((entry, found))

    baseline = data.get("baseline", {})
    base_hits = matched(prompt, build_patterns(baseline.get("keywords", [])))
    if hits and not base_hits:
        base_hits = ["(implied by matched skill)"]
    if not hits and not base_hits:
        return 0

    shown = hits[:MAX_SKILLS]
    lines = ["", "NINGX-UITEAM KEYWORD TRIGGER - load these skills before writing code:"]
    for entry, found in shown:
        extra = "" if len(found) <= 6 else ", ..."
        lines.append(f"  - {entry['name']} ({entry.get('layer', 'skill')}) -> {entry['path']}  [matched: {', '.join(found[:6])}{extra}]")
    if len(hits) > len(shown):
        lines.append(f"  - ...and {len(hits) - len(shown)} more match(es); see references/keyword-triggers.json")
    if base_hits:
        paths = ", ".join(baseline.get("skills", []))
        lines.append(f"  - {baseline.get('label', 'UI build baseline')} -> load {paths}  [matched: {', '.join(base_hits[:6])}]")
    lines.append("  - Before non-trivial UI work: state Design Read + dials, pick at most two style treatments (one structural, one surface), and follow AGENTS.md / DESIGN-LAW.md / rules/*.md.")
    lines.append("")
    sys.stdout.write("\n".join(lines))
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # never break the session
        sys.stderr.write(f"keyword-trigger: {exc}\n")
        sys.exit(0)
