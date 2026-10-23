#!/usr/bin/env python3
"""The canonical check for this repo: `python3 scripts/verify.py`.

Runs the stdlib unittest suite and exits 0 only when everything passes. Deliberately
dependency-free so it works in the platform's headless pool, which clones the repo
but does not build a virtualenv.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    sys.path.insert(0, str(ROOT / "src"))
    loader = unittest.TestLoader()
    suite = loader.discover(str(ROOT / "tests"), pattern="test_*.py")
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    total = result.testsRun
    bad = len(result.failures) + len(result.errors)
    print(f"\nverify: {total - bad}/{total} passed, {bad} failed")
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
