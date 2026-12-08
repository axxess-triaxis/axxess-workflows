# AGENTS.md

Guidance for AI coding agents (Claude Code, Codex, Copilot, Cursor and others) working in this repository.

## Purpose

Reusable GitHub Actions workflows for the AXXESS Suite. They are public because public repositories can only call reusable workflows from public repositories. Nothing here holds a secret; callers pass their own.

## Repository map

- `.github/workflows/python-ci.yml`: pytest with hash-pinned requirements and `PYTHONPATH=src`
- `.github/workflows/next-ci.yml`: Next.js CI (pnpm, Playwright)
- `.github/workflows/render-deploy.yml`: Render deploy
- `.github/workflows/repowatch.yml`: RepoWatch audit
- `.github/workflows/ci.yml`: self-test that calls each workflow against `tests/fixtures/`
- `tests/fixtures/`: small Python and Next.js apps used by the self-test

## Commands

```bash
# There is no local runner: open a PR and let ci.yml exercise every workflow against tests/fixtures/
```

## CI

`ci.yml` runs each reusable workflow against the fixtures on pull requests.

## Rules

- Callers pin a tag (for example `@v1.0.0`); never move or delete a published tag. Breaking input changes need a new major tag.
- Never add secrets or secret defaults; callers pass their own.
- Pin third-party actions to full commit SHAs.
- When you add an input, add it to the fixture self-test.
- Never commit secrets, tokens or `.env` files; document new variables by name only.
- Keep changes small and focused; match the style of the surrounding code.

## Further reading

- `README.md`: the workflow table and each workflow's inputs
