"""The simplest generator: independent uniform draws."""

from __future__ import annotations

from dataclasses import dataclass

from ..patients import (
    Anthropometrics,
    Demographics,
    Lifestyle,
    Patient,
    PsychometricBiomarkers,
)
from ..utils.random import RandomState, as_random_state, new_patient_id


@dataclass
class RandomGenerator:
    """Independent uniform draws over canonical clinical ranges.

    Useful for unit tests, sanity checks and stress-testing pipelines.
    """

    age_range: tuple = (18, 75)
    seed: RandomState = None

    def sample(self, n: int, seed: RandomState = None) -> list[Patient]:
        rng = as_random_state(seed if seed is not None else self.seed)
        out: list[Patient] = []
        for _ in range(n):
            age = int(rng.integers(self.age_range[0], self.age_range[1] + 1))
            sex = rng.choice(["female", "male"], p=[0.55, 0.45])
            height = float(155 + rng.uniform(0, 35))
            weight = float(50 + rng.uniform(0, 50))
            bio = PsychometricBiomarkers(
                phq9=float(rng.integers(0, 28)),
                gad7=float(rng.integers(0, 22)),
                pcl5=float(rng.integers(0, 81)),
                ybocs=float(rng.integers(0, 41)),
                panss_total=float(rng.integers(30, 211)),
                cgi_s=int(rng.integers(1, 8)),
                whoqol_bref=float(rng.uniform(20, 90)),
                sds=float(rng.uniform(0, 30)),
                working_alliance=float(rng.uniform(12, 84)),
                sleep_efficiency_pct=float(rng.uniform(40, 95)),
            )
            out.append(
                Patient(
                    patient_id=new_patient_id(rng),
                    demographics=Demographics(
                        age_years=age, sex_at_birth=str(sex)
                    ),
                    anthropometrics=Anthropometrics(
                        height_cm=height, weight_kg=weight
                    ),
                    biomarkers=bio,
                    lifestyle=Lifestyle(),
                )
            )
        return out
