"""Synthetic patient data model for clinical psychology.

The primary class is :class:`Patient`, a frozen dataclass composed of
four sub-records (:class:`Demographics`, :class:`Anthropometrics`,
:class:`Lifestyle`, :class:`PsychometricBiomarkers`) plus an immutable
list of co-occurring conditions and current medications.

Patients are constructed once and modified via the ``evolve`` method,
which returns a new instance — there is no in-place mutation. This
matches the conventions of ``synthdiet`` and makes patients safe to
share across simulation arms.
"""

from __future__ import annotations

from .biomarkers import PsychometricBiomarkers
from .demographics import Anthropometrics, Demographics, Lifestyle
from .patient import Medication, Patient

__all__ = [
    "Anthropometrics",
    "Demographics",
    "Lifestyle",
    "Medication",
    "Patient",
    "PsychometricBiomarkers",
]
