"""Run a CBT-vs-waitlist RCT with ITT/PP/AT analyses."""

from __future__ import annotations

import synthmind as sm


def main() -> None:
    cohort = sm.DistributionGenerator(
        primary_diagnosis="major_depressive_disorder", seed=42,
    ).sample(200)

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

    print("Arms:", result.arm_names)
    print("ITT (ANCOVA):", result.intention_to_treat())
    print("Per-protocol:", result.per_protocol(threshold=0.7))
    print("As-treated:", result.as_treated())
    print("\nCONSORT:")
    for arm, stages in result.consort_diagram().items():
        print(f"  {arm}:")
        for k, v in stages.items():
            print(f"    {k} = {v}")


if __name__ == "__main__":
    main()
