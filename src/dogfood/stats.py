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


def variance(values: list[float]) -> float:
    """Population variance of ``values``.

    The mean of the squared deviations from the arithmetic mean. A single value
    therefore has a variance of ``0.0``.
    """
    if not values:
        raise ValueError("variance() requires at least one value")
    average = mean(values)
    return sum((value - average) ** 2 for value in values) / len(values)


# Uses linear interpolation between neighbouring order statistics.
def percentile(values: list[float], p: float) -> float:
    """The ``p``-th percentile of ``values`` using linear interpolation.

    ``p`` is a percentage in the closed range ``[0, 100]``. The value at rank
    ``(p / 100) * (n - 1)`` is returned, interpolating linearly between the two
    neighbouring order statistics when the rank is not an integer. With this
    ("inclusive", numpy-style) definition ``percentile([1, 2, 3, 4], 50)`` is
    ``2.5``.
    """
    if not values:
        raise ValueError("percentile() requires at least one value")
    if not 0 <= p <= 100:
        raise ValueError(f"percentile() requires 0 <= p <= 100, got {p}")
    ordered = sorted(values)
    rank = (p / 100) * (len(ordered) - 1)
    lower = int(rank)
    upper = min(lower + 1, len(ordered) - 1)
    weight = rank - lower
    return ordered[lower] * (1 - weight) + ordered[upper] * weight
