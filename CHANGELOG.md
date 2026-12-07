# Changelog

## 0.1.2

- Python 3.10 support: `StrEnum` and `UTC` come from `simops._compat`, which backports them when the standard library lacks
  them. `requires-python` is now `>=3.10` and CI tests 3.10.

## 0.1.1

- README: setup for Claude Code, Claude Desktop/Cursor and Codex with `uvx`, and an example result figure.
- Author metadata, project URLs and keywords.
- Ruff lint step in CI (import order, unused imports, pyupgrade, bugbear); no behavior changes.

## 0.1.0

Initial public product baseline:

- Reproducible campaign planning and local execution with SQLite persistence and content-addressed artifacts.
- LHS and optional TPE tuning with multi-objective Pareto results and per-run worst-case constraints.
- Local MCP stdio server with workspace boundaries, backend allowlist, and bounded campaign budgets.
- Synthetic tutorial backend and pinned Nav2/TurtleBot3 Docker example.
- Versioned robot capability profiles, metrics catalog, reports, and backend-authoring guide.
