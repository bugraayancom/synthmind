"""Aggregate a :class:`SimulationResult` into a clinician-friendly report."""

from __future__ import annotations

import textwrap
from collections.abc import Mapping

from ..indices.change import (
    clinically_significant_change,
    response_50pct,
)
from ..psychometrics.instruments import get_instrument
from ..simulation.base import SimulationResult


def evaluate_simulation(
    result: SimulationResult,
    *,
    primary_biomarker: str = "phq9",
    sd_baseline: float | None = None,
    test_retest_reliability: float = 0.85,
    clinical_cutoff: float | None = None,
) -> Mapping[str, object]:
    """Compute a small bundle of summary metrics."""
    timeline = result.timeline
    if not timeline:
        return {"error": "empty timeline"}
    first = timeline[0].biomarkers.get(primary_biomarker)
    final = result.final_biomarkers.get(primary_biomarker)
    if first is None or final is None:
        return {"error": f"biomarker {primary_biomarker!r} not present"}

    if sd_baseline is None or clinical_cutoff is None:
        try:
            instrument = get_instrument(primary_biomarker)
            cutoffs = instrument.severity_cutoffs
            if cutoffs and clinical_cutoff is None:
                # Use the first non-zero severity threshold.
                for value, _label in cutoffs:
                    if value > 0:
                        clinical_cutoff = float(value)
                        break
                else:
                    clinical_cutoff = float(cutoffs[-1][0])
            if sd_baseline is None and instrument.reliable_change is not None:
                # Approximate SD from RC: RC = 1.96 * sqrt(2) * sd * sqrt(1-r).
                import math
                sd_baseline = float(
                    instrument.reliable_change
                    / (1.96 * math.sqrt(2) * math.sqrt(1 - test_retest_reliability))
                )
        except KeyError:
            pass

    if sd_baseline is None:
        sd_baseline = 5.0
    if clinical_cutoff is None:
        clinical_cutoff = 5.0

    cs = clinically_significant_change(
        first, final, sd_baseline=sd_baseline,
        test_retest_reliability=test_retest_reliability,
        clinical_cutoff=clinical_cutoff,
    )
    return {
        "patient_id": result.patient_id,
        "intervention": result.intervention_name,
        "primary_biomarker": primary_biomarker,
        "baseline": float(first),
        "final": float(final),
        "absolute_change": float(final) - float(first),
        "rci": cs.rci,
        "reliable_change": cs.reliable_change,
        "clinically_significant": cs.clinically_significant,
        "classification": cs.classification,
        "response_50pct": response_50pct(float(first), float(final)),
        "dropped_out_at_week": result.dropped_out_at_week,
    }


def format_evaluation_report(eval_dict: Mapping[str, object]) -> str:
    """Render an :func:`evaluate_simulation` dictionary as Markdown."""
    if "error" in eval_dict:
        return f"_evaluation error: {eval_dict['error']}_"
    return textwrap.dedent(
        f"""
        ### Outcome summary

        - **Patient:** {eval_dict['patient_id']}
        - **Intervention:** {eval_dict['intervention']}
        - **Primary biomarker:** {eval_dict['primary_biomarker']}
        - **Baseline → final:** {eval_dict['baseline']:.1f} → {eval_dict['final']:.1f}
          (Δ = {eval_dict['absolute_change']:+.1f})
        - **RCI:** {eval_dict['rci']:+.2f}
          ({'reliable' if eval_dict['reliable_change'] else 'not reliable'})
        - **Clinically significant change:**
          {'yes' if eval_dict['clinically_significant'] else 'no'}
        - **Jacobson-Truax classification:** **{eval_dict['classification']}**
        - **≥50% response:** {'yes' if eval_dict['response_50pct'] else 'no'}
        - **Dropped out at week:** {eval_dict['dropped_out_at_week']}
        """
    ).strip()
