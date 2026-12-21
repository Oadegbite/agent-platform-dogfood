"""A few statistical helpers.

This module is intentionally incomplete: see README "Backlog". The failing tests
in ``tests/test_stats.py`` describe the intended behaviour.
"""

from __future__ import annotations


def mean(values: list[float]) -> float:
    """Arithmetic mean of ``values``."""
    if not values:
        raise ValueError("mean() requires at least one value")
    return sum(values) / len(values)


def median(values: list[float]) -> float:
    """Median of ``values``."""
    ordered = sorted(values)
    n = len(ordered)
    if n % 2:
        return ordered[n // 2]
    return (ordered[n // 2 - 1] + ordered[n // 2]) / 2


def mode(values: list[float]) -> float:
    """Most frequent value; ties return the smallest value."""
    if not values:
        raise ValueError("mode() requires at least one value")
    counts: dict[float, int] = {}
    for value in values:
        counts[value] = counts.get(value, 0) + 1
    highest = max(counts.values())
    return min(value for value, count in counts.items() if count == highest)
