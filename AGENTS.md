# AGENTS.md — dogfood target

- Single check: `python3 scripts/verify.py` (must exit 0).
- Stdlib only. No new dependencies, no network.
- Do not modify `scripts/verify.py`, `.github/`, or delete/weaken tests.
- Keep changes scoped to the task; one concern per PR.
- Report what changed and paste the verify output in the PR body.
