from __future__ import annotations

import pytest

from synthmind import (
    CohortSpec,
    CohortSpecGenerator,
    CopulaGenerator,
    DistributionGenerator,
    MarkovGenerator,
    Patient,
    RandomGenerator,
)


@pytest.mark.parametrize("factory", [
    lambda: RandomGenerator(seed=1),
    lambda: DistributionGenerator(seed=1),
    lambda: CopulaGenerator(seed=1),
    lambda: MarkovGenerator(seed=1),
])
def test_generator_returns_n_patients(factory):
    gen = factory()
    cohort = gen.sample(15)
    assert len(cohort) == 15
    assert all(isinstance(p, Patient) for p in cohort)


def test_cohort_spec_filters_age():
    spec = CohortSpec(n=10, age_range=(25, 45))
    gen = CohortSpecGenerator(spec=spec, seed=42)
    cohort = gen.sample()
    for p in cohort:
        assert 25 <= p.age <= 45


def test_distribution_seed_reproducible():
    gen1 = DistributionGenerator(seed=42)
    gen2 = DistributionGenerator(seed=42)
    a = gen1.sample(5)
    b = gen2.sample(5)
    assert [p.biomarkers.phq9 for p in a] == [p.biomarkers.phq9 for p in b]


def test_copula_correlations_present():
    import numpy as np
    gen = CopulaGenerator(seed=42)
    cohort = gen.sample(500)
    phq = np.array([p.biomarkers.phq9 for p in cohort])
    gad = np.array([p.biomarkers.gad7 for p in cohort])
    corr = float(np.corrcoef(phq, gad)[0, 1])
    assert corr > 0.5  # approx. preserves the 0.78 in the spec
