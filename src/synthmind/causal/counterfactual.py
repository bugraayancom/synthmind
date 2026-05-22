"""Counterfactual / individual-treatment-effect utilities."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from ..interventions.base import InterventionPlan
from ..patients import Patient
from ..simulation.base import Simulator
from ..utils.constants import DEFAULT_DURATION_WEEKS


@dataclass(frozen=True)
class ITE:
    """Per-patient individual treatment effect."""

    patient_id: str
    arm_a_finals: Mapping[str, float]
    arm_b_finals: Mapping[str, float]
    contrasts: Mapping[str, float]


def counterfactual_run(
    patient: Patient,
    intervention_a: InterventionPlan,
    intervention_b: InterventionPlan,
    duration_weeks: int = DEFAULT_DURATION_WEEKS,
    simulator: Simulator | None = None,
    seed: int = 0,
) -> ITE:
    """Run *patient* twice — once under each arm — using the same seed.

    The contrast ``arm_b - arm_a`` is the patient-level individual
    treatment effect (ITE) on each biomarker.
    """
    sim = simulator or Simulator(seed=seed)
    sim_a = Simulator(
        adherence=sim.adherence, sampling_weeks=sim.sampling_weeks,
        engine=sim.engine, seed=seed,
    )
    sim_b = Simulator(
        adherence=sim.adherence, sampling_weeks=sim.sampling_weeks,
        engine=sim.engine, seed=seed,
    )
    result_a = sim_a.run(patient, intervention_a, duration_weeks)
    result_b = sim_b.run(patient, intervention_b, duration_weeks)
    contrasts = {}
    for bm in result_a.final_biomarkers:
        if bm in result_b.final_biomarkers:
            contrasts[bm] = float(
                result_b.final_biomarkers[bm] - result_a.final_biomarkers[bm]
            )
    return ITE(
        patient_id=patient.patient_id or "",
        arm_a_finals=result_a.final_biomarkers,
        arm_b_finals=result_b.final_biomarkers,
        contrasts=contrasts,
    )
