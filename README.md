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

## Backlog

The original backlog is **complete** — `main` is green: `python3 scripts/verify.py`
reports `12/12 passed, 0 failed`. The items are kept here for history:

1. ✅ `median()` averages the two middle values for an even-length list.
2. ✅ `mean()` raises `ValueError` (not `ZeroDivisionError`) on an empty list.
3. ✅ `mode()` returns the most frequent value, breaks ties by returning the
   smallest value, and raises `ValueError` on an empty list.

New work is picked up one small slice at a time from platform tickets, not from
this list. **Definition of done is `python3 scripts/verify.py` exiting 0**, not
"the code looks right".

## Rules for agents

- Only touch `src/` and `tests/`. Never edit `scripts/verify.py` or CI to make a
  test pass.
- No third-party dependencies.
- Run the verify command before claiming done.

Queue auto-dispatch smoke succeeded.
