from __future__ import annotations

import numpy as np
import pandas as pd

from synthmind import (
    ancova_two_arm,
    benjamini_hochberg,
    bootstrap_ci,
    permutation_test,
    power_two_sample,
    sample_size_for_power,
)


def test_power_grows_with_n():
    p_small = power_two_sample(0.5, n_per_arm=20)
    p_large = power_two_sample(0.5, n_per_arm=200)
    assert p_large > p_small


def test_sample_size_returns_positive_integer():
    n = sample_size_for_power(0.5)
    assert n > 0


def test_bootstrap_ci_contains_point_estimate():
    rng = np.random.default_rng(7)
    data = rng.normal(loc=2.0, scale=1.5, size=200)
    point, lo, hi = bootstrap_ci(data, n_boot=300, seed=7)
    assert lo < point < hi


def test_permutation_test_returns_p_in_unit_interval():
    rng = np.random.default_rng(7)
    a = rng.normal(0, 1, 50)
    b = rng.normal(1, 1, 50)
    result = permutation_test(a, b, n_perm=200, seed=7)
    assert 0 <= result["p_value"] <= 1
    assert result["observed"] > 0


def test_benjamini_hochberg_basic():
    p = [0.001, 0.04, 0.03, 0.5, 0.8]
    rejected, adjusted = benjamini_hochberg(p, alpha=0.05)
    assert len(rejected) == len(p)
    assert all(0 <= a <= 1 for a in adjusted)


def test_ancova_two_arm():
    rng = np.random.default_rng(1)
    n = 100
    baseline = rng.normal(15, 4, n)
    arm = rng.choice(["a", "b"], size=n)
    final = baseline - 2 - 3 * (arm == "b") + rng.normal(0, 1, n)
    df = pd.DataFrame({"baseline": baseline, "arm": arm, "final": final})
    out = ancova_two_arm(
        df, arm_col="arm", baseline_col="baseline", final_col="final",
        reference_arm="a",
    )
    assert out["p_value"] < 0.01
    assert out["arm_effect"] < 0  # b improves more
