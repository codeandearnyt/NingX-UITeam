#!/usr/bin/env python3
"""NingX-UITeam deterministic router core.

Reads references/keyword-triggers.json (v2) and routes a prompt to:
  - matched language keywords (English, Hinglish, Hindi/Devanagari)
  - matched bundles (motion, scene3d, gsap, mobile, production)
  - direct skill keyword hits
  - full_skills: baseline + matched bundles + direct skills + router
  - digest_skills: every remaining skill (all 37 represented)

No third-party dependencies. Made by Nitin Sharma.
"""
from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP_PATH = ROOT / "references" / "keyword-triggers.json"

STRIP_SUFFIXES = ("ization", "izations", "istic", "istics", "ism", "ical", "ing", "ity", "ist", "ed", "es", "al", "ic", "ly", "y", "s")
DERIVATIONS = r"(?:s|es|e|ed|ing|ism|ist|istic|istics|ic|ical|ically|ity|ities|ization|izations|ly|y)?"


def load_map() -> dict:
    return json.loads(MAP_PATH.read_text(encoding="utf-8"))


def normalize(text: str) -> str:
    text = (text or "").lower()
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


@lru_cache(maxsize=256)
def _patterns_cached(keywords_tuple):
    seen, patterns = set(), []
    for raw in keywords_tuple:
        kw = normalize(raw)
        if not kw or kw in seen:
            continue
        seen.add(kw)
        for pat in (phrase_pattern(kw), stem_pattern(kw), compact_pattern(kw)):
            if pat is not None:
                patterns.append((raw, pat))
    return tuple(patterns)


def patterns(keywords):
    return _patterns_cached(tuple(keywords or ()))


def matched(prompt: str, keywords):
    hits, seen = [], set()
    for label, pat in patterns(keywords):
        key = label.lower()
        if key in seen:
            continue
        if pat.search(prompt):
            seen.add(key)
            hits.append(label)
    return hits


def route(prompt: str) -> dict:
    data = load_map()
    text = normalize(prompt)
    empty = {
        "version": data.get("version", "2.0.0"),
        "prompt": prompt,
        "intent": False,
        "mode": "none",
        "languages": {},
        "bundles": {},
        "direct": {},
        "full_skills": [],
        "digest_skills": [],
        "skill_paths": {},
        "digest_paths": {},
        "all_skill_count": len(data.get("skills", [])),
    }
    if not text:
        return empty

    lang_hits = {}
    for lang, words in data.get("languages", {}).items():
        hits = matched(text, words)
        if hits:
            lang_hits[lang] = hits

    bundle_hits = {}
    for bid, bundle in data.get("bundles", {}).items():
        if bundle.get("auto"):
            continue
        hits = matched(text, bundle.get("keywords", []))
        if hits:
            bundle_hits[bid] = hits

    direct = {}
    for entry in data.get("skills", []):
        hits = matched(text, entry.get("keywords", []))
        if hits:
            direct[entry["name"]] = hits

    intent = bool(lang_hits or bundle_hits or direct)
    if not intent:
        return empty

    full = []
    full.extend(data.get("baseline", {}).get("skills", []))
    full.append("ningx-ui-router")
    for bid in bundle_hits:
        full.extend(data.get("bundles", {}).get(bid, {}).get("skills", []))
    full.extend(direct.keys())
    # Prompt explicitly asks for everything: full-load all skills.
    if matched(text, ["all skills", "all the skills", "sab skills", "sabki skills", "saari skills", "sab kuch", "full skills", "everything", "सभी स्किल्स", "सारी स्किल्स", "सब कुछ"]):
        full = [e["name"] for e in data.get("skills", [])]

    order = {e["name"]: i for i, e in enumerate(data.get("skills", []))}
    full = sorted(set(full), key=lambda n: order.get(n, 9999))
    all_names = [e["name"] for e in data.get("skills", [])]
    digest = [n for n in all_names if n not in full]
    skill_paths = {e["name"]: e["path"] for e in data.get("skills", []) if e["name"] in full}
    digest_paths = {n: f"references/digests/{n}.md" for n in digest}
    return {
        "version": data.get("version", "2.0.0"),
        "prompt": prompt,
        "intent": True,
        "mode": "full" if len(full) == len(all_names) else "full+digests",
        "languages": lang_hits,
        "bundles": bundle_hits,
        "direct": direct,
        "full_skills": full,
        "digest_skills": digest,
        "skill_paths": skill_paths,
        "digest_paths": digest_paths,
        "all_skill_count": len(all_names),
    }


def format_context(result: dict) -> str:
    """Human/hook-readable mandatory context block."""
    if not result.get("intent"):
        return ""
    lines = ["", "NINGX-UITEAM AUTO-ROUTER - load these before writing code:"]
    langs = ", ".join(f"{k}: {len(v)} hit(s)" for k, v in result.get("languages", {}).items())
    if langs:
        lines.append(f"  Languages matched: {langs}")
    if result.get("bundles"):
        lines.append("  Bundles: " + ", ".join(result["bundles"].keys()))
    lines.append("")
    lines.append("  MANDATORY FULL-LOAD SKILLS (read each SKILL.md):")
    for name in result["full_skills"]:
        lines.append(f"    - {name} -> {result['skill_paths'][name]}")
    lines.append("")
    lines.append(f"  ALL-SKILLS DIGEST ({len(result['digest_skills'])} remaining skills - read these digest files; every skill contributes):")
    lines.append("    - references/digests/INDEX.md")
    for name in result["digest_skills"]:
        lines.append(f"    - {name} -> references/digests/{name}.md")
    lines.append("")
    lines.append("  Production contract: implement full scope, all states, then run `python scripts/production-gate.py --target <project> --out audit-report` (or its manual checklist). No done/production-ready claim on FAIL or unverified gates.")
    lines.append("  Read AGENTS.md, DESIGN-LAW.md and rules/*.md. State Design Read + dials before non-trivial UI work.")
    lines.append("")
    return "\n".join(lines)
