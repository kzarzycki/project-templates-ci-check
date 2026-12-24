# ci-check

Before any change, read `CLAUDE.local.md` and `AGENTS.local.md` if they exist; unless `workflow.enabled: false` is set in `.agents/loop.local.yml`, load the `engineering-loop` skill.

A new software/python project.

## Conventions

- **Commits:** Conventional Commits (`feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`). Optional scope: `feat(api):`.
- **Branches:** `feat/<kebab-case>`, `fix/<kebab-case>`.
- **Before committing:** show the diff and the message. The hooks in `.pre-commit-config.yaml` lint the staged files on commit; `mise run check` runs the lints and the unit tests, `mise run check:all` every check CI runs, and `mise tasks` lists the rest.
- **Secrets:** never commit `.env`. CI fails if `.env` is tracked. Add false positives to `.gitleaks.toml`.
- **Decisions:** record architecture decisions as ADRs in `docs/adr/` (start from `docs/adr/0001-record-architecture-decisions.md`).

## Tooling (Python)

- `uv sync` — install deps · `uv add <pkg>` — add a dep
- `uv run pytest` — tests · `uv run ruff check . && uv run ruff format .` — lint + format
- CI gates **diff coverage**: 100% of changed lines, via `diff-cover` over `pytest --cov`. A `.py` file
  whose syntax tree is unchanged (a reformat) is left out (`scripts/diff_coverage.py`).
- Layout: `src/ci_check/`, tests in `tests/`. Python >= 3.14.
