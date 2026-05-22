from __future__ import annotations

from synthmind import (
    Simulator,
    SymptomTrajectoryEngine,
    cbt_intervention,
    evaluate_simulation,
    format_evaluation_report,
)


def test_evaluate_returns_keys(patient_with_mdd):
    sim = Simulator(engine=SymptomTrajectoryEngine(), seed=7)
    result = sim.run(patient_with_mdd, cbt_intervention(), duration_weeks=12)
    out = evaluate_simulation(result, primary_biomarker="phq9")
    for k in ("baseline", "final", "absolute_change", "rci",
              "classification", "response_50pct"):
        assert k in out


def test_format_evaluation_report_renders_markdown(patient_with_mdd):
    sim = Simulator(engine=SymptomTrajectoryEngine(), seed=7)
    result = sim.run(patient_with_mdd, cbt_intervention(), duration_weeks=12)
    out = evaluate_simulation(result, primary_biomarker="phq9")
    md = format_evaluation_report(out)
    assert "Outcome summary" in md
    assert "Patient:" in md
