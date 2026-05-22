"""Benjamini-Hochberg false-discovery-rate control."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np


def benjamini_hochberg(
    p_values: Sequence[float], alpha: float = 0.05
) -> tuple[list[bool], list[float]]:
    """Return ``(rejected_flags, adjusted_p_values)`` per the BH procedure."""
    p = np.asarray(list(p_values), dtype=float)
    n = p.size
    if n == 0:
        return [], []
    order = np.argsort(p)
    ranked = p[order]
    adjusted = np.empty(n, dtype=float)
    cumulative_min = 1.0
    for i in range(n - 1, -1, -1):
        rank_p = ranked[i] * n / (i + 1)
        cumulative_min = min(cumulative_min, rank_p)
        adjusted[i] = cumulative_min
    out_adjusted = np.empty(n, dtype=float)
    out_adjusted[order] = adjusted
    rejected = (out_adjusted <= alpha).tolist()
    return rejected, out_adjusted.tolist()
