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
    """Median of ``values``.

    For an even number of values, returns the average of the two middle values.
    """
    if not values:
        raise ValueError("median() requires at least one value")
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2 == 1:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


def mode(values: list[float]) -> float:
    """Most frequent value.

    Ties are broken by returning the smallest value.
    """
    if not values:
        raise ValueError("mode() requires at least one value")
    counts: dict[float, int] = {}
    for value in values:
        counts[value] = counts.get(value, 0) + 1
    return min(counts, key=lambda value: (-counts[value], value))
