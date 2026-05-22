from __future__ import annotations

import pytest

from synthmind import (
    clinically_significant_change,
    cohen_d,
    hedges_g,
    reliable_change_index,
    remission,
    response_50pct,
)


def test_rci_negative_when_post_lower():
    rci = reliable_change_index(20, 8, sd_baseline=4, test_retest_reliability=0.85)
    assert rci < -1.96


def test_response_50pct_true_for_halving():
    assert response_50pct(20, 9) is True
    assert response_50pct(20, 12) is False


def test_remission_is_strict_inequality():
    assert remission(4, cutoff=5)
    assert not remission(5, cutoff=5)


def test_clinically_significant_change_classifications():
    cs = clinically_significant_change(
        20, 4, sd_baseline=4, test_retest_reliability=0.85, clinical_cutoff=10,
    )
    assert cs.classification == "recovered"
    cs2 = clinically_significant_change(
        20, 14, sd_baseline=4, test_retest_reliability=0.85, clinical_cutoff=10,
    )
    assert cs2.classification == "improved"


def test_cohen_d_sign_and_magnitude():
    a = [10, 11, 9, 10]
    b = [14, 15, 13, 14]
    d = cohen_d(a, b)
    assert d < 0
    g = hedges_g(a, b)
    assert g < 0


def test_invalid_reliability_raises():
    with pytest.raises(ValueError):
        reliable_change_index(10, 5, sd_baseline=2, test_retest_reliability=0)
