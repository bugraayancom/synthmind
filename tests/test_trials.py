from __future__ import annotations

from synthmind import (
    CrossoverTrial,
    FactorialTrial,
    ParallelTrial,
    Simulator,
    SymptomTrajectoryEngine,
    cbt_intervention,
    ipt_intervention,
)


def _waitlist():
    return cbt_intervention(
        sessions_total=4, session_minutes=20, sessions_per_week=0.25,
        homework_minutes_per_week=0.0, expected_adherence=0.95, name="Waitlist",
    )


def test_parallel_trial_runs(small_cohort):
    trial = ParallelTrial(
        cohort=small_cohort,
        arms={"waitlist": _waitlist(), "cbt": cbt_intervention()},
        simulator=Simulator(engine=SymptomTrajectoryEngine(), seed=7),
        primary_biomarker="phq9",
    )
    result = trial.run(seed=7)
    assert result.arm_names == ["waitlist", "cbt"]
    assert "change_phq9" in result.outcomes.columns


def test_itt_pp_at_run(small_cohort):
    trial = ParallelTrial(
        cohort=small_cohort,
        arms={"waitlist": _waitlist(), "cbt": cbt_intervention()},
        simulator=Simulator(engine=SymptomTrajectoryEngine(), seed=7),
        primary_biomarker="phq9",
    )
    result = trial.run(seed=7)
    itt = result.intention_to_treat()
    pp = result.per_protocol(threshold=0.5)
    at = result.as_treated()
    assert all("diff" in d for d in (itt, pp, at))


def test_consort_diagram_keys(small_cohort):
    trial = ParallelTrial(
        cohort=small_cohort,
        arms={"waitlist": _waitlist(), "cbt": cbt_intervention()},
        simulator=Simulator(engine=SymptomTrajectoryEngine(), seed=7),
    )
    result = trial.run(seed=7)
    diagram = result.consort_diagram()
    assert set(diagram.keys()) == {"waitlist", "cbt"}
    for arm in diagram.values():
        assert "randomised" in arm
        assert "analysed_itt" in arm


def test_adherence_summary(small_cohort):
    trial = ParallelTrial(
        cohort=small_cohort,
        arms={"waitlist": _waitlist(), "cbt": cbt_intervention()},
        simulator=Simulator(engine=SymptomTrajectoryEngine(), seed=7),
    )
    result = trial.run(seed=7)
    summary = result.adherence_summary
    assert "waitlist" in summary and "cbt" in summary


def test_crossover_trial_runs(small_cohort):
    trial = CrossoverTrial(
        cohort=small_cohort, arm_a=cbt_intervention(), arm_b=ipt_intervention(),
        simulator=Simulator(engine=SymptomTrajectoryEngine(), seed=7),
        period_weeks=8,
    )
    result = trial.run(seed=7)
    assert {"AB", "BA"} == set(result.arm_names)


def test_factorial_trial_runs(small_cohort):
    trial = FactorialTrial(
        cohort=small_cohort,
        a_on=cbt_intervention(), a_off=_waitlist(),
        b_on=ipt_intervention(), b_off=_waitlist(),
        simulator=Simulator(engine=SymptomTrajectoryEngine(), seed=7),
    )
    result = trial.run(seed=7)
    assert set(result.arm_names) == {"A+B", "A_only", "B_only", "neither"}
