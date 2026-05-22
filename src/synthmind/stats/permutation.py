"""Two-sample permutation test for means."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np


def permutation_test(
    a: Sequence[float],
    b: Sequence[float],
    n_perm: int = 5_000,
    seed: int = 42,
    two_sided: bool = True,
) -> dict:
    """Compute a permutation p-value for the difference of means."""
    rng = np.random.default_rng(seed)
    arr_a = np.asarray(list(a), dtype=float)
    arr_b = np.asarray(list(b), dtype=float)
    if arr_a.size < 2 or arr_b.size < 2:
        raise ValueError("each group needs at least two observations")
    observed = float(arr_b.mean() - arr_a.mean())
    pooled = np.concatenate([arr_a, arr_b])
    n_a = arr_a.size
    extreme = 0
    for _ in range(n_perm):
        rng.shuffle(pooled)
        diff = float(pooled[n_a:].mean() - pooled[:n_a].mean())
        if two_sided:
            if abs(diff) >= abs(observed):
                extreme += 1
        else:
            if diff >= observed:
                extreme += 1
    p = (extreme + 1) / (n_perm + 1)
    return {"observed": observed, "p_value": float(p), "n_perm": int(n_perm)}
