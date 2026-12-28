# scroll-world

**Skill:** `scroll-world` · **Layer:** visual · **Full file:** `skills/scroll-world/SKILL.md`

**Focus:** Build an immersive scroll-scrubbed "fly through the world" landing page for any industry or brand using Higgsfield. As the visitor scrolls, a pre-rendered camera flies from outside each scene into its interior, then flows on to the next scene with NO cuts — one continuous connected flight (Emons-style isometric dior...

## Non-negotiables (digest)
- Monid CLI — the default video-chain backend. Check monid --version,
- Higgsfield CLI — still required even on the Monid path: it renders the
- ffmpeg / ffprobe on $PATH (frame extraction + encoding).
- An image tool for background knockout if you want floating scenes: PIL
- (Optional) Codex CLI — if codex is on $PATH (≥ 0.125) and
- Caveats: macOS ships bash 3.2 (no declare -A); don't use associative arrays in
- Subject (ask openly, not multiple-choice) — "What should this world be about? Your
- Brand kit — offer three paths, pick one:

## Production contract (all skills)
- Implement the full requested scope with real content; no TODO/lorem/placeholder or dead links.
- Cover all applicable states, keyboard/focus, contrast, reduced motion/transparency, responsive widths 320-1440.
- Run `python scripts/production-gate.py --target <project> --out audit-report` (or its manual checklist) before claiming done or production-ready.
