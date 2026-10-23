"""A few statistical helpers.

This module is intentionally incomplete: see README "Backlog". The failing tests
in ``tests/test_stats.py`` describe the intended behaviour.
"""

from __future__ import annotations


def mean(values: list[float]) -> float:
    """Arithmetic mean of ``values``."""
    # BUG (backlog #2): an empty list should raise ValueError with a clear message,
    # not ZeroDivisionError.
    return sum(values) / len(values)


def median(values: list[float]) -> float:
    """Median of ``values``.

    BUG (backlog #1): for an even number of values this returns the upper middle
    element instead of the average of the two middle values.
    """
    ordered = sorted(values)
    return ordered[len(ordered) // 2]


def mode(values: list[float]) -> float:
    """Most frequent value.

    Not implemented yet (backlog #3).
    """
    raise NotImplementedError("mode() is not implemented yet")
