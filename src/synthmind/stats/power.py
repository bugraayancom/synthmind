"""Two-sample power analysis (large-sample approximation)."""

from __future__ import annotations

import math

from scipy import stats


def power_two_sample(
    effect_size: float,
    n_per_arm: int,
    alpha: float = 0.05,
    two_sided: bool = True,
) -> float:
    """Approximate power for a two-sample *t* test."""
    if n_per_arm < 2:
        return 0.0
    se = math.sqrt(2 / n_per_arm)
    delta = effect_size / se
    if two_sided:
        crit = stats.norm.ppf(1 - alpha / 2)
        return float(stats.norm.cdf(delta - crit) + stats.norm.cdf(-delta - crit))
    crit = stats.norm.ppf(1 - alpha)
    return float(stats.norm.cdf(delta - crit))


def sample_size_for_power(
    effect_size: float,
    target_power: float = 0.80,
    alpha: float = 0.05,
    two_sided: bool = True,
) -> int:
    """Smallest n-per-arm achieving *target_power*."""
    if effect_size == 0:
        return int(1e6)
    if two_sided:
        z_alpha = stats.norm.ppf(1 - alpha / 2)
    else:
        z_alpha = stats.norm.ppf(1 - alpha)
    z_beta = stats.norm.ppf(target_power)
    n = 2 * ((z_alpha + z_beta) / abs(effect_size)) ** 2
    return int(math.ceil(n))
