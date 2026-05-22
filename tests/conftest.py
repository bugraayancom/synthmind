"""Shared pytest fixtures."""

from __future__ import annotations

import pytest

from synthmind import (
    DistributionGenerator,
    Patient,
    PsychometricBiomarkers,
    Simulator,
    SymptomTrajectoryEngine,
    cbt_intervention,
)
from synthmind.patients import Anthropometrics, Demographics, Lifestyle


@pytest.fixture
def small_cohort() -> list[Patient]:
    return DistributionGenerator(
        primary_diagnosis="major_depressive_disorder", seed=42
    ).sample(20)


@pytest.fixture
def patient_with_mdd() -> Patient:
    return Patient(
        patient_id="test0001",
        demographics=Demographics(age_years=35, sex_at_birth="female"),
        anthropometrics=Anthropometrics(height_cm=165, weight_kg=70),
        biomarkers=PsychometricBiomarkers(phq9=18, gad7=12, working_alliance=60,
                                           hamd17=20, sds=15, sleep_efficiency_pct=70),
        lifestyle=Lifestyle(),
        diseases=("major_depressive_disorder",),
    )


@pytest.fixture
def cbt_plan():
    return cbt_intervention()


@pytest.fixture
def simulator():
    return Simulator(engine=SymptomTrajectoryEngine(), seed=7)
