"""End-to-end quickstart: build a cohort, run CBT, evaluate the change."""

from __future__ import annotations

import synthmind as sm


def main() -> None:
    cohort = sm.DistributionGenerator(
        primary_diagnosis="major_depressive_disorder", seed=42,
    ).sample(20)
    print(f"Generated {len(cohort)} synthetic patients.")
    print("First patient:", cohort[0].summary())

    sim = sm.Simulator(
        adherence=sm.WeibullDropout(),
        engine=sm.SymptomTrajectoryEngine(),
        seed=7,
    )
    plan = sm.cbt_intervention()
    result = sim.run(cohort[0], plan, duration_weeks=12)
    print("\nFinal PHQ-9:", result.final_biomarkers["phq9"])

    summary = sm.evaluate_simulation(result, primary_biomarker="phq9")
    print(sm.format_evaluation_report(summary))


if __name__ == "__main__":
    main()
