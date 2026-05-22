"""The :class:`Simulator` and :class:`SimulationResult` types."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Protocol

import pandas as pd

from ..diseases.registry import get_disease
from ..utils.constants import DEFAULT_DURATION_WEEKS, DEFAULT_SAMPLING_WEEKS
from ..utils.random import RandomState, as_random_state

if TYPE_CHECKING:  # pragma: no cover
    from ..interventions.base import InterventionPlan
    from ..patients import Patient


@dataclass(frozen=True)
class TimePoint:
    """One sampled timepoint in a simulation."""

    week: float
    biomarkers: Mapping[str, float]
    attended_session: bool = True
    cumulative_dropout: bool = False


@dataclass
class SimulationResult:
    """Per-patient simulation output."""

    patient_id: str
    intervention_name: str
    timeline: list[TimePoint]
    final_biomarkers: Mapping[str, float]
    dropped_out_at_week: float | None = None
    metadata: dict = field(default_factory=dict)

    def as_dataframe(self) -> pd.DataFrame:
        """Long-format DataFrame: ``(week, biomarker, value)`` rows."""
        rows = []
        for tp in self.timeline:
            for k, v in tp.biomarkers.items():
                rows.append(
                    {
                        "patient_id": self.patient_id,
                        "intervention": self.intervention_name,
                        "week": tp.week,
                        "biomarker": k,
                        "value": v,
                        "attended": tp.attended_session,
                        "dropped_out": tp.cumulative_dropout,
                    }
                )
        return pd.DataFrame(rows)

    @property
    def weight_change_kg(self) -> float | None:
        """Compatibility accessor used by ``synthdiet``-shaped pipelines."""
        return self.metadata.get("weight_change_kg")

    def primary_change(self, biomarker: str) -> float | None:
        """Difference between final and baseline value of *biomarker*."""
        if not self.timeline:
            return None
        first = self.timeline[0].biomarkers.get(biomarker)
        last = self.final_biomarkers.get(biomarker)
        if first is None or last is None:
            return None
        return float(last) - float(first)


class _Engine(Protocol):
    """Internal protocol implemented by both engines."""

    def deltas(
        self,
        patient: Patient,
        intervention: InterventionPlan,
        weeks: float,
    ) -> Mapping[str, float]: ...


@dataclass
class Simulator:
    """Generic simulator that aggregates disease-specific responses.

    Parameters
    ----------
    adherence:
        Optional behaviour model. If ``None``, the patient is assumed
        to attend every session.
    sampling_weeks:
        Cadence at which timepoints are recorded.
    engine:
        Optional :class:`SymptomTrajectoryEngine` (or any compatible
        object). When ``None``, deltas come from the disease registry.
    seed:
        Random seed for stochastic components (e.g. dropout draws).
    """

    adherence: object | None = None
    sampling_weeks: int = DEFAULT_SAMPLING_WEEKS
    engine: object | None = None
    seed: RandomState = None

    def run(
        self,
        patient: Patient,
        intervention: InterventionPlan,
        duration_weeks: int = DEFAULT_DURATION_WEEKS,
    ) -> SimulationResult:
        """Run a simulation for one patient under one intervention."""
        rng = as_random_state(self.seed)
        timeline: list[TimePoint] = [
            TimePoint(week=0.0, biomarkers=dict(patient.biomarkers.as_dict()))
        ]
        current_patient = patient
        cumulative_dropout = False
        dropout_week: float | None = None

        weeks_grid = list(
            range(self.sampling_weeks, duration_weeks + 1, self.sampling_weeks)
        )
        if not weeks_grid or weeks_grid[-1] < duration_weeks:
            weeks_grid.append(duration_weeks)

        attended_so_far = 0
        sessions_so_far = 0

        for week in weeks_grid:
            # Decide attendance / dropout via behaviour model.
            attended = True
            sessions_this_step = max(
                1, int(round(intervention.sessions_per_week * self.sampling_weeks))
            )
            if self.adherence is not None and not cumulative_dropout:
                from ..behavior.base import BehaviorModel  # local import
                model: BehaviorModel = self.adherence  # type: ignore[assignment]
                attended_count = model.attended_sessions(
                    rng=rng,
                    weeks_elapsed=week,
                    scheduled_sessions=sessions_this_step,
                    intervention=intervention,
                    patient=patient,
                )
                attended = attended_count > 0
                attended_so_far += attended_count
                sessions_so_far += sessions_this_step
                if model.has_dropped_out(
                    rng=rng,
                    weeks_elapsed=week,
                    intervention=intervention,
                    patient=patient,
                ):
                    cumulative_dropout = True
                    if dropout_week is None:
                        dropout_week = float(week)

            effective_weeks = self.sampling_weeks
            if cumulative_dropout:
                effective_weeks = 0  # frozen state after dropout

            if effective_weeks > 0:
                deltas = self._step_deltas(
                    current_patient, intervention, effective_weeks
                )
                current_patient = current_patient.with_biomarkers(deltas)

            timeline.append(
                TimePoint(
                    week=float(week),
                    biomarkers=dict(current_patient.biomarkers.as_dict()),
                    attended_session=attended,
                    cumulative_dropout=cumulative_dropout,
                )
            )

        meta: dict = {
            "duration_weeks": duration_weeks,
            "sampling_weeks": self.sampling_weeks,
            "adherence_observed": (
                attended_so_far / sessions_so_far if sessions_so_far else None
            ),
            "engine": (self.engine.__class__.__name__ if self.engine else "registry"),
        }

        return SimulationResult(
            patient_id=patient.patient_id or "",
            intervention_name=intervention.name,
            timeline=timeline,
            final_biomarkers=dict(current_patient.biomarkers.as_dict()),
            dropped_out_at_week=dropout_week,
            metadata=meta,
        )

    def _step_deltas(
        self,
        patient: Patient,
        intervention: InterventionPlan,
        weeks: float,
    ) -> Mapping[str, float]:
        if self.engine is not None:
            return self.engine.deltas(patient, intervention, weeks)  # type: ignore[attr-defined]
        # Otherwise: aggregate per disease from the registry.
        merged: dict = {}
        for disease_name in patient.diseases:
            try:
                disease = get_disease(disease_name)
            except KeyError:
                continue
            partial = disease.response_to_intervention(patient, intervention, weeks)
            for k, v in partial.items():
                merged[k] = merged.get(k, 0.0) + float(v)
        return merged
