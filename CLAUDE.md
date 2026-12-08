# CLAUDE.md

@AGENTS.md

## Claude Code

- After you commit, push to a feature branch (never the default branch) and open a PR so `ci.yml` runs the fixture self-test; report the result and do not claim it passed until CI is green.
- Read the relevant files before editing; do not guess at APIs or file layouts.
- Ask before you push to `main` (the default branch), deploy anything, delete data, or change secrets, CI or infrastructure.
- Report what you verified and what you did not; never claim a check passed without running it.
