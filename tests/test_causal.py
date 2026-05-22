from __future__ import annotations

from synthmind import (
    ATEEstimator,
    CausalDAG,
    ConfoundingExperiment,
    ParallelTrial,
    Simulator,
    SymptomTrajectoryEngine,
    cate_by_subgroup,
    cbt_intervention,
    counterfactual_run,
    ipt_intervention,
)


def test_counterfactual_returns_contrasts(patient_with_mdd):
    ite = counterfactual_run(
        patient_with_mdd, cbt_intervention(), ipt_intervention(),
        duration_weeks=12, seed=3,
    )
    assert "phq9" in ite.contrasts
    assert ite.patient_id == patient_with_mdd.patient_id


def test_ate_estimators_within_reasonable_range(small_cohort):
    trial = ParallelTrial(
        cohort=small_cohort,
        arms={"waitlist": cbt_intervention(
                sessions_total=4, session_minutes=20, sessions_per_week=0.25,
                homework_minutes_per_week=0.0, expected_adherence=0.95,
                name="Waitlist",
            ),
            "cbt": cbt_intervention()},
        simulator=Simulator(engine=SymptomTrajectoryEngine(), seed=7),
    )
    result = trial.run(seed=7)
    ate = ATEEstimator()
    naive = ate.naive(result)
    iptw = ate.iptw(result)
    g = ate.g_formula(result)
    for value in (naive, iptw, g):
        assert -25 < value < 25


def test_cate_by_subgroup_keys(small_cohort):
    trial = ParallelTrial(
        cohort=small_cohort,
        arms={"waitlist": cbt_intervention(
                sessions_total=4, session_minutes=20, sessions_per_week=0.25,
                homework_minutes_per_week=0.0, expected_adherence=0.95,
                name="Waitlist",
            ),
            "cbt": cbt_intervention()},
        simulator=Simulator(engine=SymptomTrajectoryEngine(), seed=7),
    )
    result = trial.run(seed=7)
    df = result.outcomes.copy()
    df["bucket"] = (df["baseline_phq9"] >= 14).astype(int).astype(str)
    result.outcomes = df
    cate = cate_by_subgroup(result, subgroup_column="bucket", biomarker="phq9")
    assert isinstance(cate, dict)


def test_dag_topological_order():
    dag = CausalDAG.example_psychotherapy()
    order = dag.topological_order()
    assert "treatment" in order
    assert order.index("treatment") < order.index("outcome")


def test_confounding_e_value_is_at_least_one():
    exp = ConfoundingExperiment(risk_ratio=1.5)
    assert exp.e_value() >= 1.0
    sweep = exp.sweep([1.5, 2.0, 3.0])
    assert all("residual_rr" in row for row in sweep)
