# Hooks

**Made by Nitin Sharma** · Python 3.8+, standard library only, no network, no writes.

| Script | Event | Behavior |
|---|---|---|
| `keyword-trigger.py` | `UserPromptSubmit` | Reads prompt, matches `references/keyword-triggers.json`, prints matched `SKILL.md` paths and baseline |
| `session-brief.py` | `SessionStart` | Prints roles, skill count/index and reminder |
| `ui-guard.py` | `PreToolUse` / pre-commit | Blocks source writes that violate hard UI rules; exit 2 |

## Test

```bash
# Prompt routing (safe, read-only)
echo '{"prompt":"glassmorphism landing page with 60fps and reduced motion"}' | python hooks/keyword-trigger.py
echo '{"prompt":"shader background scroll-scrubbed hero"}' | python hooks/keyword-trigger.py

# Session brief
python hooks/session-brief.py

# Guard: missing alt -> blocked (exit 2)
echo '{"tool_input":{"file_path":"page.html","content":"<img src=\"a.png\">"}}' | python hooks/ui-guard.py; echo "exit=$?"

# Valid image -> allowed (exit 0)
echo '{"tool_input":{"file_path":"page.html","content":"<img src=\"a.png\" alt=\"Product\">"}}' | python hooks/ui-guard.py; echo "exit=$?"
```

Profiles: `NINGX_UI_GUARD_PROFILE=minimal|standard|strict` (or Claude plugin option `hook_profile`). Standard is default.

The guard checks only source files with code extensions, so documentation edits are not blocked for mentioning a banned phrase. If it blocks a write, fix the source; never edit the guard to bypass.

All hook scripts are read-only and always exit 0 except `ui-guard.py`, which returns 2 on violations.


## v1.1 router

`keyword-trigger.py` delegates to `hooks/router_core.py` and `references/keyword-triggers.json` v2: 178 English + 162 Hinglish + 182 Hindi/Devanagari keywords, bundle routing, mandatory baseline full-load and an all-skill digest list so every one of the 37 skills is represented. `python scripts/route-prompt.py "<prompt>" --json` gives the same route from any harness/CI.
