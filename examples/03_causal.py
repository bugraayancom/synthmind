"""Causal-inference walkthrough: counterfactual + ATE estimators."""

from __future__ import annotations

import synthmind as sm


def main() -> None:
    cohort = sm.DistributionGenerator(
        primary_diagnosis="major_depressive_disorder", seed=42,
    ).sample(200)

    ite = sm.counterfactual_run(
        cohort[0], sm.cbt_intervention(), sm.ipt_intervention(),
        duration_weeks=12, seed=3,
    )
    print(f"Patient {ite.patient_id} ITE on PHQ-9: {ite.contrasts['phq9']:+.2f}")

    arms = {
        "waitlist": sm.cbt_intervention(
            sessions_total=4, session_minutes=20, sessions_per_week=0.25,
            homework_minutes_per_week=0.0, expected_adherence=0.95,
            name="Waitlist (sham)",
        ),
        "active": sm.cbt_intervention(),
    }
    trial = sm.ParallelTrial(
        cohort=cohort, arms=arms,
        simulator=sm.Simulator(
            adherence=sm.WeibullDropout(),
            engine=sm.SymptomTrajectoryEngine(),
        ),
        duration_weeks=12, primary_biomarker="phq9",
    )
    result = trial.run(seed=7)

    ate = sm.ATEEstimator(biomarker="phq9")
    print(f"naive  diff: {ate.naive(result):+.2f}")
    print(f"IPTW   diff: {ate.iptw(result):+.2f}")
    print(f"g-form diff: {ate.g_formula(result):+.2f}")

    df = result.outcomes.copy()
    df["bucket"] = (df["baseline_phq9"] >= 14).astype(int).astype(str)
    result.outcomes = df
    cate = sm.cate_by_subgroup(result, "bucket", biomarker="phq9")
    print("CATE by baseline PHQ-9 bucket:", cate)

    exp = sm.ConfoundingExperiment(risk_ratio=2.0)
    print(f"E-value: {exp.e_value():.2f}")


if __name__ == "__main__":
    main()
