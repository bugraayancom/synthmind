"""Domain-specific engine: symptom-trajectory exponential decay.

The engine combines:

* Per-disease exponential decay (delegated to the disease registry).
* A working-alliance moderator (Flückiger et al. 2018).
* A homework-compliance multiplier that scales with intervention
  ``homework_minutes_per_week``.
* A per-session dropout hazard that the simulator turns into a
  Weibull survival probability.

These are calibrated against the published placebo-corrected effect
sizes for CBT in MDD (~d=0.71; Cuijpers 2020), CBT-E in bulimia
(d ≈ 1.0), CBTp in schizophrenia (d ≈ 0.4) and PE for PTSD
(d ≈ 1.1; Bisson et al. 2013).
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import TYPE_CHECKING

from ..diseases.registry import get_disease

if TYPE_CHECKING:  # pragma: no cover
    from ..interventions.base import InterventionPlan
    from ..patients import Patient


@dataclass
class SymptomTrajectoryEngine:
    """Exponential symptom-decay engine with alliance and homework modifiers."""

    alliance_weight: float = 1.0
    homework_weight: float = 0.5
    placebo_decay_per_week: float = 0.010
    """Spontaneous improvement rate even with a sham/placebo intervention."""

    def deltas(
        self,
        patient: Patient,
        intervention: InterventionPlan,
        weeks: float,
    ) -> Mapping[str, float]:
        merged: dict = {}
        for disease_name in patient.diseases:
            try:
                disease = get_disease(disease_name)
            except KeyError:
                continue
            partial = disease.response_to_intervention(patient, intervention, weeks)
            modifier = self._modifier(patient, intervention)
            for k, v in partial.items():
                merged[k] = merged.get(k, 0.0) + float(v) * modifier

        # Even patients without registered diagnoses receive a tiny
        # placebo-equivalent change on the primary-rated biomarkers.
        if not merged:
            placebo_targets = ("phq9", "gad7", "pcl5", "ybocs", "panss_total")
            for key in placebo_targets:
                value = getattr(patient.biomarkers, key, None)
                if value is None:
                    continue
                merged[key] = -value * self.placebo_decay_per_week * weeks
        return merged

    def _modifier(self, patient: Patient, intervention: InterventionPlan) -> float:
        wai = patient.biomarkers.working_alliance
        if wai is None:
            alliance_term = 1.0
        else:
            alliance_term = 0.7 + 0.3 * (wai - 12) / 72
        homework_term = 0.7 + 0.3 * min(
            intervention.homework_minutes_per_week / 180.0, 1.5
        )
        return float(
            (1 - self.alliance_weight) + self.alliance_weight * alliance_term
        ) * float(
            (1 - self.homework_weight) + self.homework_weight * homework_term
        )
