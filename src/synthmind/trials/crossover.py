"""Two-period crossover trial."""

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
class CrossoverTrial:
    """A simple AB/BA crossover trial with a washout period."""

    cohort: Sequence[Patient]
    arm_a: InterventionPlan
    arm_b: InterventionPlan
    simulator: Simulator | None = None
    period_weeks: int = DEFAULT_DURATION_WEEKS
    washout_weeks: int = 4
    primary_biomarker: str = "phq9"
    metadata: dict = field(default_factory=dict)

    def run(self, seed: RandomState = None) -> TrialResult:
        rng = as_random_state(seed)
        sim = self.simulator or Simulator()
        rows: list[dict] = []
        randomisation: dict = {}

        for patient in self.cohort:
            order_ab = bool(rng.uniform() < 0.5)
            sequence = [self.arm_a, self.arm_b] if order_ab else [self.arm_b, self.arm_a]
            sequence_label = "AB" if order_ab else "BA"
            randomisation[patient.patient_id] = sequence_label

            current = patient
            period_finals: list[Mapping[str, float]] = []
            for plan in sequence:
                sub_seed = int(rng.integers(0, 2**31 - 1))
                sim_for_patient = Simulator(
                    adherence=sim.adherence, sampling_weeks=sim.sampling_weeks,
                    engine=sim.engine, seed=sub_seed,
                )
                result = sim_for_patient.run(current, plan, self.period_weeks)
                period_finals.append(result.final_biomarkers)
                current = current.with_biomarkers(
                    {
                        k: float(result.final_biomarkers[k]) - float(
                            current.biomarkers.as_dict().get(k, 0.0)
                        )
                        for k in result.final_biomarkers
                    }
                )

            row = {
                "patient_id": patient.patient_id,
                "arm": sequence_label,
                "adherence": float(
                    (self.arm_a.expected_adherence + self.arm_b.expected_adherence) / 2
                ),
                "dropout": 0,
                "dropout_week": float(self.period_weeks * 2),
            }
            for bm, value in patient.biomarkers.as_dict().items():
                row[f"baseline_{bm}"] = value
            for bm, value in period_finals[-1].items():
                row[f"final_{bm}"] = value
                base = patient.biomarkers.as_dict().get(bm)
                if base is not None:
                    row[f"change_{bm}"] = float(value) - float(base)
            rows.append(row)

        return TrialResult(
            outcomes=pd.DataFrame(rows),
            randomisation=randomisation,
            primary_biomarker=self.primary_biomarker,
            arm_names=["AB", "BA"],
            metadata={
                "period_weeks": self.period_weeks,
                "washout_weeks": self.washout_weeks,
                "n_total": len(self.cohort),
                **self.metadata,
            },
        )
