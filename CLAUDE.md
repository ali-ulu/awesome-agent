@AGENTS.md

## Claude Code Notes

Claude Code should treat `AGENTS.md` as the canonical repository instruction file.

Claude-specific additions:

- Keep responses concise but include the required Completion Report when claiming work is complete.
- Use plan mode for multi-file changes, protocol changes, schema changes, or guard/engine changes.
- Remember that `CLAUDE.md` instructions guide behavior, but enforcement must come from tests, guards, hooks, and validation scripts.
- When editing code, run the relevant validation commands from `AGENTS.md` before final response.
