"""2×2 factorial trial."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

import pandas as pd

from ..interventions.base import InterventionPlan
from ..patients import Patient
from ..simulation.base import Simulator
from ..utils.constants import DEFAULT_DURATION_WEEKS
from ..utils.random import RandomState, as_random_state
from .result import TrialResult


@dataclass
class FactorialTrial:
    """2×2 factorial trial: factor A × factor B.

    The four arms are formed by the cross-product. For example, A may
    be ``CBT vs waitlist`` and B may be ``SSRI vs placebo``.
    """

    cohort: Sequence[Patient]
    a_on: InterventionPlan
    a_off: InterventionPlan
    b_on: InterventionPlan
    b_off: InterventionPlan
    simulator: Simulator | None = None
    duration_weeks: int = DEFAULT_DURATION_WEEKS
    primary_biomarker: str = "phq9"
    metadata: dict = field(default_factory=dict)

    def run(self, seed: RandomState = None) -> TrialResult:
        rng = as_random_state(seed)
        sim = self.simulator or Simulator()
        arm_names = ["A+B", "A_only", "B_only", "neither"]
        rows: list = []
        randomisation: dict = {}

        for patient in self.cohort:
            arm = str(rng.choice(arm_names))
            randomisation[patient.patient_id] = arm
            if arm == "A+B":
                plan = self._combine(self.a_on, self.b_on)
            elif arm == "A_only":
                plan = self._combine(self.a_on, self.b_off)
            elif arm == "B_only":
                plan = self._combine(self.a_off, self.b_on)
            else:
                plan = self._combine(self.a_off, self.b_off)

            sub_seed = int(rng.integers(0, 2**31 - 1))
            sim_for_patient = Simulator(
                adherence=sim.adherence, sampling_weeks=sim.sampling_weeks,
                engine=sim.engine, seed=sub_seed,
            )
            result = sim_for_patient.run(patient, plan, self.duration_weeks)
            row = {
                "patient_id": patient.patient_id,
                "arm": arm,
                "adherence": plan.expected_adherence,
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

        return TrialResult(
            outcomes=pd.DataFrame(rows),
            randomisation=randomisation,
            primary_biomarker=self.primary_biomarker,
            arm_names=arm_names,
            metadata={
                "duration_weeks": self.duration_weeks,
                "n_total": len(self.cohort),
                **self.metadata,
            },
        )

    @staticmethod
    def _combine(a: InterventionPlan, b: InterventionPlan) -> InterventionPlan:
        from dataclasses import replace
        return replace(
            a,
            name=f"{a.name} + {b.name}",
            sessions_total=max(a.sessions_total, b.sessions_total),
            session_minutes=max(a.session_minutes, b.session_minutes),
            sessions_per_week=max(a.sessions_per_week, b.sessions_per_week),
            homework_minutes_per_week=(
                a.homework_minutes_per_week + b.homework_minutes_per_week
            ),
            expected_adherence=(a.expected_adherence + b.expected_adherence) / 2,
        )
