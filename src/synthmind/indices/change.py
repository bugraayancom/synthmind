"""Change indices: RCI, Jacobson-Truax, response, remission, effect sizes."""

from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass(frozen=True)
class RCIResult:
    """Output of the Jacobson-Truax procedure."""

    rci: float
    reliable_change: bool
    clinically_significant: bool
    classification: str  # "recovered" | "improved" | "unchanged" | "deteriorated"


def reliable_change_index(
    pre: float,
    post: float,
    sd_baseline: float,
    test_retest_reliability: float,
) -> float:
    """Reliable change index (Jacobson & Truax 1991).

    RCI = (post - pre) / S_diff,
    where S_diff = sqrt(2) * sd_baseline * sqrt(1 - reliability).

    Returned in the *natural* sign of (post - pre); negative values
    indicate improvement on symptom scales.
    """
    if not 0 < test_retest_reliability < 1:
        raise ValueError("test_retest_reliability must lie in (0, 1)")
    if sd_baseline <= 0:
        raise ValueError("sd_baseline must be positive")
    s_e = sd_baseline * math.sqrt(1 - test_retest_reliability)
    s_diff = math.sqrt(2) * s_e
    return float((post - pre) / s_diff)


def clinically_significant_change(
    pre: float,
    post: float,
    *,
    sd_baseline: float,
    test_retest_reliability: float,
    clinical_cutoff: float,
    direction: str = "decrease",
) -> RCIResult:
    """Jacobson-Truax classification.

    *direction* ``"decrease"`` (default) treats lower scores as
    improvement (e.g. PHQ-9, GAD-7); ``"increase"`` for outcomes such
    as quality-of-life scales.
    """
    rci = reliable_change_index(pre, post, sd_baseline, test_retest_reliability)
    if direction == "decrease":
        reliable = rci <= -1.96
        deteriorated = rci >= 1.96
        cs = post < clinical_cutoff
    elif direction == "increase":
        reliable = rci >= 1.96
        deteriorated = rci <= -1.96
        cs = post > clinical_cutoff
    else:
        raise ValueError("direction must be 'decrease' or 'increase'")

    if reliable and cs:
        classification = "recovered"
    elif reliable and not cs:
        classification = "improved"
    elif deteriorated:
        classification = "deteriorated"
    else:
        classification = "unchanged"
    return RCIResult(
        rci=rci, reliable_change=reliable, clinically_significant=cs,
        classification=classification,
    )


def response_50pct(pre: float, post: float) -> bool:
    """Treatment response = ≥50% reduction from baseline."""
    if pre <= 0:
        return False
    return (pre - post) / pre >= 0.50


def remission(post: float, cutoff: float) -> bool:
    """Remission = post-treatment score below the *cutoff*."""
    return float(post) < float(cutoff)


def cohen_d(group_a, group_b) -> float:
    """Pooled-SD Cohen's *d* effect size."""
    import numpy as np
    a = np.asarray(group_a, dtype=float)
    b = np.asarray(group_b, dtype=float)
    if a.size < 2 or b.size < 2:
        raise ValueError("each group needs at least two observations")
    pooled = math.sqrt(
        ((a.size - 1) * a.var(ddof=1) + (b.size - 1) * b.var(ddof=1))
        / (a.size + b.size - 2)
    )
    if pooled == 0:
        return 0.0
    return float((a.mean() - b.mean()) / pooled)


def hedges_g(group_a, group_b) -> float:
    """Hedges' *g* — small-sample-corrected *d*."""
    import numpy as np
    a = np.asarray(group_a, dtype=float)
    b = np.asarray(group_b, dtype=float)
    n = a.size + b.size
    correction = 1 - 3 / (4 * n - 9)
    return float(cohen_d(a, b) * correction)
