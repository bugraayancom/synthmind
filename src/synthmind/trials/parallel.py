"""Parallel-arms RCT engine."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field

import pandas as pd

from ..interventions.base import InterventionPlan
from ..patients import Patient
from ..simulation.base import Simulator
from ..utils.constants import DEFAULT_DURATION_WEEKS
from ..utils.random import RandomState, as_random_state
from .result import TrialResult


@dataclass
class ParallelTrial:
    """Two- or multi-arm parallel RCT.

    Parameters
    ----------
    cohort:
        Sequence of synthetic patients enrolled in the trial.
    arms:
        Mapping ``arm name → InterventionPlan``. The first arm in
        insertion order is the reference arm.
    simulator:
        :class:`Simulator` used inside each arm. If ``None`` a default
        simulator is constructed.
    duration_weeks:
        Trial duration.
    primary_biomarker:
        Name of the biomarker used by ``intention_to_treat`` etc.
    """

    cohort: Sequence[Patient]
    arms: Mapping[str, InterventionPlan]
    simulator: Simulator | None = None
    duration_weeks: int = DEFAULT_DURATION_WEEKS
    primary_biomarker: str = "phq9"
    randomisation_ratio: list[float] | None = None
    metadata: dict = field(default_factory=dict)

    def run(self, seed: RandomState = None) -> TrialResult:
        rng = as_random_state(seed)
        arm_names = list(self.arms.keys())
        n_arms = len(arm_names)
        if self.randomisation_ratio is None:
            ratio = [1.0] * n_arms
        else:
            if len(self.randomisation_ratio) != n_arms:
                raise ValueError("randomisation_ratio length must match number of arms")
            ratio = list(self.randomisation_ratio)
        weights = [r / sum(ratio) for r in ratio]
        randomisation: dict[str, str] = {}
        rows: list[dict] = []
        sim = self.simulator or Simulator()

        for patient in self.cohort:
            arm = str(rng.choice(arm_names, p=weights))
            pid = patient.patient_id or ""
            randomisation[pid] = arm
            intervention = self.arms[arm]
            sub_seed = int(rng.integers(0, 2**31 - 1))
            sim_for_patient = Simulator(
                adherence=sim.adherence,
                sampling_weeks=sim.sampling_weeks,
                engine=sim.engine,
                seed=sub_seed,
            )
            result = sim_for_patient.run(patient, intervention, self.duration_weeks)
            observed = result.metadata.get("adherence_observed")
            adherence_value = float(
                observed if observed is not None else intervention.expected_adherence
            )
            row = {
                "patient_id": pid,
                "arm": arm,
                "adherence": adherence_value,
                "dropout": int(result.dropped_out_at_week is not None),
                "dropout_week": float(result.dropped_out_at_week or self.duration_weeks),
            }
            for bm, value in patient.biomarkers.as_dict().items():
                row[f"baseline_{bm}"] = value
            for bm, value in result.final_biomarkers.items():
                row[f"final_{bm}"] = value
                base = patient.biomarkers.as_dict().get(bm)
                if base is not None:
                    row[f"change_{bm}"] = float(value) - float(base)
            rows.append(row)

        outcomes = pd.DataFrame(rows)
        return TrialResult(
            outcomes=outcomes,
            randomisation=randomisation,
            primary_biomarker=self.primary_biomarker,
            arm_names=arm_names,
            metadata={
                "duration_weeks": self.duration_weeks,
                "n_total": len(self.cohort),
                **self.metadata,
            },
        )
