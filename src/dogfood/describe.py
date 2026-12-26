"""Summary statistics built on top of :mod:`dogfood.stats`."""

from __future__ import annotations

from dogfood.stats import mean, median, percentile


def summarize(values: list[float]) -> dict[str, float]:
    """Summarize ``values`` in a single dictionary.

    The returned mapping contains ``count``, ``mean``, ``median``,
    ``minimum``, ``maximum`` and ``p90``. The statistics are delegated to the
    helpers in :mod:`dogfood.stats`, so their semantics are unchanged.
    """
    if not values:
        raise ValueError("summarize() requires at least one value")
    return {
        "count": len(values),
        "mean": mean(values),
        "median": median(values),
        "minimum": min(values),
        "maximum": max(values),
        "p90": percentile(values, 90),
    }
