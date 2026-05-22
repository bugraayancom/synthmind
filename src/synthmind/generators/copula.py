"""Gaussian-copula generator with realistic biomarker correlations."""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from scipy import stats

from ..patients import (
    Anthropometrics,
    Demographics,
    Lifestyle,
    Patient,
    PsychometricBiomarkers,
)
from ..utils.random import RandomState, as_random_state, new_patient_id


def _default_correlation_matrix() -> np.ndarray:
    """Empirical correlations from the NESDA cohort (Penninx 2008).

    Order: phq9, gad7, hamd17, pcl5, ybocs, sds, alliance, sleep_eff.
    """
    rho = np.array(
        [
            [1.00, 0.78, 0.65, 0.52, 0.30, 0.62, -0.20, -0.45],
            [0.78, 1.00, 0.55, 0.50, 0.35, 0.55, -0.18, -0.40],
            [0.65, 0.55, 1.00, 0.40, 0.25, 0.50, -0.15, -0.35],
            [0.52, 0.50, 0.40, 1.00, 0.30, 0.55, -0.20, -0.45],
            [0.30, 0.35, 0.25, 0.30, 1.00, 0.30, -0.15, -0.20],
            [0.62, 0.55, 0.50, 0.55, 0.30, 1.00, -0.25, -0.30],
            [-0.20, -0.18, -0.15, -0.20, -0.15, -0.25, 1.00, 0.10],
            [-0.45, -0.40, -0.35, -0.45, -0.20, -0.30, 0.10, 1.00],
        ]
    )
    return rho


@dataclass
class CopulaGenerator:
    """Gaussian copula over psychometric biomarkers."""

    primary_diagnosis: str = "major_depressive_disorder"
    age_mean: float = 42.0
    age_sd: float = 12.0
    female_fraction: float = 0.65
    correlation_matrix: np.ndarray = field(default_factory=_default_correlation_matrix)
    margin_means: tuple = (14.0, 9.0, 18.0, 18.0, 8.0, 15.0, 60.0, 78.0)
    margin_sds: tuple = (4.5, 4.0, 5.0, 12.0, 7.0, 6.0, 9.0, 11.0)
    margin_bounds: tuple = (
        (0, 27), (0, 21), (0, 52), (0, 80), (0, 40), (0, 30), (12, 84), (20, 100),
    )
    seed: RandomState = None

    def sample(self, n: int, seed: RandomState = None) -> list[Patient]:
        rng = as_random_state(seed if seed is not None else self.seed)
        normals = rng.multivariate_normal(
            mean=np.zeros(self.correlation_matrix.shape[0]),
            cov=self.correlation_matrix,
            size=n,
            check_valid="warn",
        )
        uniforms = stats.norm.cdf(normals)
        out: list[Patient] = []
        for i in range(n):
            scaled = []
            for j, (mu, sd, (lo, hi)) in enumerate(
                zip(self.margin_means, self.margin_sds, self.margin_bounds)
            ):
                value = stats.norm.ppf(uniforms[i, j], loc=mu, scale=sd)
                scaled.append(float(np.clip(value, lo, hi)))
            phq9, gad7, hamd17, pcl5, ybocs, sds_val, alliance, sleep_eff = scaled
            age = int(np.clip(rng.normal(self.age_mean, self.age_sd), 18, 90))
            sex = "female" if rng.uniform() < self.female_fraction else "male"
            height = float(np.clip(rng.normal(168, 9), 140, 210))
            weight = float(np.clip(rng.normal(75, 15), 40, 180))
            bio = PsychometricBiomarkers(
                phq9=phq9, gad7=gad7, hamd17=hamd17, pcl5=pcl5, ybocs=ybocs,
                sds=sds_val, working_alliance=alliance,
                sleep_efficiency_pct=sleep_eff,
                cgi_s=int(np.clip(round(phq9 / 27 * 6 + 1), 1, 7)),
                whoqol_bref=float(np.clip(100 - sds_val * 2 + rng.normal(0, 8), 0, 100)),
            )
            out.append(
                Patient(
                    patient_id=new_patient_id(rng),
                    demographics=Demographics(age_years=age, sex_at_birth=sex),
                    anthropometrics=Anthropometrics(height_cm=height, weight_kg=weight),
                    biomarkers=bio,
                    lifestyle=Lifestyle(),
                    diseases=(self.primary_diagnosis,) if self.primary_diagnosis else (),
                )
            )
        return out
