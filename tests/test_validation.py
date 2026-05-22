from __future__ import annotations

import pytest

from synthmind import validate_calm, validate_star_d, validate_tads
from synthmind.validation import validate_catie, validate_prospect

pytestmark = pytest.mark.slow


def test_star_d_validation_passes():
    report = validate_star_d(n_patients=80, seed=42)
    assert report.passed, report


def test_calm_validation_passes():
    report = validate_calm(n_patients=80, seed=42)
    assert report.passed, report


def test_tads_validation_passes():
    report = validate_tads(n_patients=80, seed=42)
    assert report.passed, report


def test_catie_validation_runs():
    report = validate_catie(n_patients=60, seed=42)
    assert -30 <= report.observed <= 30


def test_prospect_validation_runs():
    report = validate_prospect(n_patients=60, seed=42)
    assert -30 <= report.observed <= 30
