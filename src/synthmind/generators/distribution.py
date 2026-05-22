"""Distribution-based generator with realistic clinical means."""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from ..patients import (
    Anthropometrics,
    Demographics,
    Lifestyle,
    Patient,
    PsychometricBiomarkers,
)
from ..utils.random import RandomState, as_random_state, new_patient_id


def _clip(value: float, lo: float, hi: float) -> float:
    return float(max(lo, min(hi, value)))


@dataclass
class DistributionGenerator:
    """Per-field Gaussian / log-normal / Bernoulli draws.

    Default parameters are calibrated to a community outpatient
    psychiatric sample (NESDA, Penninx et al. 2008): mean PHQ-9 ≈ 12,
    GAD-7 ≈ 9, female sex 0.65, mean age 42, with substantial
    between-construct correlation handled either via the
    :class:`CopulaGenerator` or by supplying a primary diagnosis.
    """

    primary_diagnosis: str = "major_depressive_disorder"
    age_mean: float = 42.0
    age_sd: float = 12.0
    female_fraction: float = 0.65
    height_mean: float = 168.0
    height_sd: float = 9.0
    weight_mean: float = 75.0
    weight_sd: float = 16.0
    severity_phq9_mean: float = 14.0
    severity_phq9_sd: float = 4.5
    severity_gad7_mean: float = 9.0
    severity_gad7_sd: float = 4.0
    pcl5_mean: float = 18.0
    pcl5_sd: float = 12.0
    alliance_mean: float = 60.0
    alliance_sd: float = 9.0
    sleep_efficiency_mean: float = 78.0
    sleep_efficiency_sd: float = 11.0
    smoking_distribution: dict = field(
        default_factory=lambda: {"never": 0.55, "former": 0.25, "current": 0.20}
    )
    seed: RandomState = None

    def sample(self, n: int, seed: RandomState = None) -> list[Patient]:
        rng = as_random_state(seed if seed is not None else self.seed)
        smoking_keys = list(self.smoking_distribution.keys())
        smoking_probs = list(self.smoking_distribution.values())
        out: list[Patient] = []
        for _ in range(n):
            age = int(_clip(rng.normal(self.age_mean, self.age_sd), 18, 90))
            sex = "female" if rng.uniform() < self.female_fraction else "male"
            height = _clip(rng.normal(self.height_mean, self.height_sd), 140, 210)
            weight = _clip(rng.normal(self.weight_mean, self.weight_sd), 40, 180)
            bio = PsychometricBiomarkers(
                phq9=_clip(rng.normal(self.severity_phq9_mean, self.severity_phq9_sd), 0, 27),
                gad7=_clip(rng.normal(self.severity_gad7_mean, self.severity_gad7_sd), 0, 21),
                hamd17=_clip(rng.normal(18, 5), 0, 52),
                madrs=_clip(rng.normal(22, 6), 0, 60),
                bdi_ii=_clip(rng.normal(20, 8), 0, 63),
                pcl5=_clip(rng.normal(self.pcl5_mean, self.pcl5_sd), 0, 80),
                ybocs=_clip(rng.normal(8, 7), 0, 40),
                panss_total=_clip(rng.normal(60, 15), 30, 210),
                cgi_s=int(_clip(round(rng.normal(4, 1.0)), 1, 7)),
                whoqol_bref=_clip(rng.normal(55, 12), 0, 100),
                sds=_clip(rng.normal(15, 6), 0, 30),
                working_alliance=_clip(rng.normal(self.alliance_mean, self.alliance_sd), 12, 84),
                sleep_efficiency_pct=_clip(
                    rng.normal(self.sleep_efficiency_mean, self.sleep_efficiency_sd),
                    20, 100,
                ),
                cortisol_am_nmol_L=_clip(rng.normal(380, 90), 100, 900),
            )
            out.append(
                Patient(
                    patient_id=new_patient_id(rng),
                    demographics=Demographics(
                        age_years=age, sex_at_birth=sex,
                        education_years=int(_clip(rng.normal(13, 3), 5, 22)),
                    ),
                    anthropometrics=Anthropometrics(
                        height_cm=float(height), weight_kg=float(weight)
                    ),
                    biomarkers=bio,
                    lifestyle=Lifestyle(
                        smoking_status=str(
                            rng.choice(smoking_keys, p=smoking_probs)
                        ),
                        alcohol_units_per_week=float(_clip(rng.normal(6, 5), 0, 60)),
                        physical_activity_minutes_per_week=int(
                            _clip(rng.normal(120, 80), 0, 600)
                        ),
                        sleep_hours_per_night=float(
                            _clip(rng.normal(7, 1.2), 3, 12)
                        ),
                        socioeconomic_index=float(np.clip(rng.beta(2, 2), 0, 1)),
                    ),
                    diseases=(self.primary_diagnosis,) if self.primary_diagnosis else (),
                )
            )
        return out
