from __future__ import annotations

import numpy as np

from synthmind import (
    ConstantAdherence,
    DecayingAdherence,
    PerceivedBurdenAdherence,
    StochasticSkipAdherence,
    WeibullDropout,
    cbt_intervention,
)


def _rng():
    return np.random.default_rng(42)


def test_constant_adherence_returns_int(patient_with_mdd):
    plan = cbt_intervention()
    n = ConstantAdherence(0.8).attended_sessions(
        rng=_rng(), weeks_elapsed=4, scheduled_sessions=4,
        intervention=plan, patient=patient_with_mdd,
    )
    assert 0 <= n <= 4


def test_decaying_adherence_decreases_over_time(patient_with_mdd):
    model = DecayingAdherence(initial_probability=0.95, decay_per_week=0.05, floor=0.4)
    p_early = model._p_at(0)
    p_late = model._p_at(50)
    assert p_early > p_late


def test_stochastic_skip_attendance_in_range(patient_with_mdd):
    model = StochasticSkipAdherence()
    n = model.attended_sessions(
        rng=_rng(), weeks_elapsed=8, scheduled_sessions=4,
        intervention=cbt_intervention(), patient=patient_with_mdd,
    )
    assert 0 <= n <= 4


def test_perceived_burden_attendance_in_range(patient_with_mdd):
    model = PerceivedBurdenAdherence()
    n = model.attended_sessions(
        rng=_rng(), weeks_elapsed=4, scheduled_sessions=4,
        intervention=cbt_intervention(), patient=patient_with_mdd,
    )
    assert 0 <= n <= 4


def test_weibull_dropout_increases_with_time(patient_with_mdd):
    model = WeibullDropout(shape=1.5, scale_weeks=10.0)
    early_dropouts = sum(
        model.has_dropped_out(
            rng=np.random.default_rng(i), weeks_elapsed=2,
            intervention=cbt_intervention(), patient=patient_with_mdd,
        )
        for i in range(200)
    )
    late_dropouts = sum(
        model.has_dropped_out(
            rng=np.random.default_rng(i), weeks_elapsed=20,
            intervention=cbt_intervention(), patient=patient_with_mdd,
        )
        for i in range(200)
    )
    assert late_dropouts > early_dropouts
