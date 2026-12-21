# agent-platform-dogfood

A deliberately small, **stdlib-only** target repo used to dogfood the
[agent-platform](../../) flywheel: *ticket → plan → build → verify → PR*.

It is not a product. It exists so the platform can be tested against a real repo
with real git, real PRs and a real test command — without risking a project that
matters.

## Why stdlib only

The platform's headless pool clones a repo into a worktree but does **not** build a
virtualenv. Verification therefore has to run with no third-party installs:

```bash
python3 scripts/verify.py     # the one command that defines "done"
```

It exits `0` when everything passes and `1` otherwise. CI runs exactly this.

## Layout

```
src/dogfood/stats.py     # the "product": a few statistical helpers
tests/test_stats.py      # stdlib unittest suite; CI + local verify both run it
scripts/verify.py        # unittest discovery + a summary; the canonical check
```

## Backlog (what the platform should pick up)

The suite is deliberately red on `main`. Each failing test is a real, small task:

1. `median()` returns the wrong value for an even-length list (should average the
   two middle values).
2. `mean()` raises `ZeroDivisionError` on an empty list; it should raise
   `ValueError` with a clear message.
3. `mode()` is not implemented; it should return the most frequent value and raise
   `ValueError` on an empty list (ties: return the smallest value).

Work these one at a time. **Definition of done is `python3 scripts/verify.py`
exiting 0**, not "the code looks right".

## Rules for agents

- Only touch `src/` and `tests/`. Never edit `scripts/verify.py` or CI to make a
  test pass.
- No third-party dependencies.
- Run the verify command before claiming done.

## Loop 1 fixer smoke

On the `fixture/red-backlog` baseline this branch keeps the stats backlog
intentionally red for the Loop 1 check->fixer smoke; `scripts/verify.py` is
expected to fail until the fixer completes the backlog.
