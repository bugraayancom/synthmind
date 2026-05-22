"""Bootstrap confidence intervals."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Callable

import numpy as np


def bootstrap_ci(
    data: Sequence[float],
    statistic: Callable[[np.ndarray], float] = np.mean,
    n_boot: int = 2_000,
    alpha: float = 0.05,
    seed: int = 42,
) -> tuple[float, float, float]:
    """Percentile bootstrap CI.

    Returns ``(point_estimate, lower, upper)``.
    """
    rng = np.random.default_rng(seed)
    arr = np.asarray(list(data), dtype=float)
    if arr.size == 0:
        raise ValueError("data must be non-empty")
    boot = np.empty(n_boot, dtype=float)
    for i in range(n_boot):
        sample = rng.choice(arr, size=arr.size, replace=True)
        boot[i] = float(statistic(sample))
    lower = float(np.quantile(boot, alpha / 2))
    upper = float(np.quantile(boot, 1 - alpha / 2))
    return float(statistic(arr)), lower, upper
