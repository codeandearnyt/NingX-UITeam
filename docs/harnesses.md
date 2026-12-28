# Harness Support

**NingX-UITeam** supports every harness via the universal Agent Skills format (`skills/<name>/SKILL.md`) plus adapters. `scripts/install-harnesses.py` wires skills and instruction blocks for you.

## Support matrix

| Harness | Harness id | Project skills | Global skills | Instructions |
|---|---|---|---|---|
| Claude Code | `claude-code` | `.claude/skills/` | `~/.claude/skills/` | `CLAUDE.md`, `~/.claude/CLAUDE.md`, plugin |
| Codex | `codex` | `.agents/skills/` | `~/.agents/skills/` | `AGENTS.md`, `~/.codex/AGENTS.md` |
| OpenCode | `opencode` | `.opencode/skills/` | `~/.config/opencode/skills/` | `AGENTS.md`, `~/.config/opencode/AGENTS.md` |
| Cursor | `cursor` | `.cursor/skills/` | `~/.cursor/skills/` | `.cursor/rules/ningx-uiteam.mdc` |
| Copilot / VS Code | `copilot` | `.github/skills/` | `~/.copilot/skills/`, `~/.agents/skills/` | `.github/copilot-instructions.md` |
| Windsurf | `windsurf` | `.agents/skills/` | `~/.agents/skills/` | `.windsurfrules`, global `global_rules.md` |
| Antigravity / Gemini | `antigravity` | `.agents/skills/` | `~/.gemini/config/skills/`, `~/.agents/skills/` | `GEMINI.md`, `~/.gemini/AGENTS.md` |
| Cline / Roo / generic | `generic` | `.agents/skills/` | `~/.agents/skills/` | `AGENTS.md` |
| PATCH CODER / Skills catalog | `patch-coder` | `.agents/skills/` | `~/.agents/skills/` | `AGENTS.md` |

## Universal fallback

Any agent that reads Markdown can use NingX-UITeam:

1. Put `AGENTS.md` in the system prompt or project root.
2. When a prompt matches a keyword in `references/keyword-triggers.json`, paste or reference `skills/<name>/SKILL.md`.
3. Use `skills/<name>/assets/ide-adapters/AGENTS.md` if you need a compact adapter.

## What does not transfer automatically

- Hooks (`hooks/*.py`) fire automatically only where the harness supports equivalent hooks (Claude Code). Elsewhere, run `hooks/ui-guard.py` from a pre-commit hook or manually.
- Slash commands work in Claude Code / compatible command-aware harnesses. Elsewhere, follow the matching file in `commands/` by hand.
- Subagent spawning varies by harness. Roles in `agents/` are portable instructions regardless.

## Per-harness guides

- [Claude Code](../harnesses/claude-code.md)
- [Codex](../harnesses/codex.md)
- [OpenCode](../harnesses/opencode.md)
- [Cursor](../harnesses/cursor.md)
- [Copilot / VS Code](../harnesses/copilot-vscode.md)
- [Windsurf](../harnesses/windsurf.md)
- [Antigravity / Gemini](../harnesses/antigravity-gemini.md)
- [Generic](../harnesses/generic.md)
