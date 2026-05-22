from __future__ import annotations

import pandas as pd

from synthmind import (
    SimulationResult,
    Simulator,
    SymptomTrajectoryEngine,
    WeibullDropout,
)


def test_simulator_runs_and_returns_result(patient_with_mdd, cbt_plan):
    sim = Simulator(engine=SymptomTrajectoryEngine(), seed=7)
    result = sim.run(patient_with_mdd, cbt_plan, duration_weeks=12)
    assert isinstance(result, SimulationResult)
    assert result.timeline[0].week == 0.0
    assert result.timeline[-1].week == 12
    assert "phq9" in result.final_biomarkers


def test_phq9_decreases_under_cbt(patient_with_mdd, cbt_plan):
    sim = Simulator(engine=SymptomTrajectoryEngine(), seed=7)
    result = sim.run(patient_with_mdd, cbt_plan, duration_weeks=12)
    baseline = patient_with_mdd.biomarkers.phq9
    final = result.final_biomarkers["phq9"]
    assert final < baseline


def test_dataframe_is_long_form(patient_with_mdd, cbt_plan):
    sim = Simulator(engine=SymptomTrajectoryEngine(), seed=7)
    result = sim.run(patient_with_mdd, cbt_plan, duration_weeks=12)
    df = result.as_dataframe()
    assert isinstance(df, pd.DataFrame)
    assert {"week", "biomarker", "value", "patient_id", "intervention"} <= set(df.columns)


def test_default_sampling_is_4_weeks(patient_with_mdd, cbt_plan):
    sim = Simulator(engine=SymptomTrajectoryEngine(), seed=7)
    result = sim.run(patient_with_mdd, cbt_plan, duration_weeks=12)
    weeks = sorted({tp.week for tp in result.timeline})
    assert weeks == [0.0, 4.0, 8.0, 12.0]


def test_dropout_freezes_subsequent_state(patient_with_mdd, cbt_plan):
    sim = Simulator(
        adherence=WeibullDropout(scale_weeks=2.0),  # very early dropout
        engine=SymptomTrajectoryEngine(),
        seed=1,
    )
    result = sim.run(patient_with_mdd, cbt_plan, duration_weeks=24)
    # If they dropped out, subsequent timepoints should keep biomarkers
    # constant.
    if result.dropped_out_at_week is not None:
        post_dropout = [
            tp for tp in result.timeline if tp.cumulative_dropout
        ]
        if len(post_dropout) >= 2:
            assert post_dropout[0].biomarkers["phq9"] == post_dropout[-1].biomarkers["phq9"]


def test_primary_change_helper(patient_with_mdd, cbt_plan):
    sim = Simulator(engine=SymptomTrajectoryEngine(), seed=7)
    result = sim.run(patient_with_mdd, cbt_plan, duration_weeks=12)
    delta = result.primary_change("phq9")
    assert delta is not None
    assert delta < 0
