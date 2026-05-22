"""Generator protocol and the declarative :class:`CohortSpec`."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import Protocol

from ..patients import Patient
from ..utils.random import RandomState


class Generator(Protocol):
    """Common protocol implemented by every generator strategy."""

    def sample(self, n: int, seed: RandomState = None) -> list[Patient]: ...


@dataclass
class CohortSpec:
    """Declarative inclusion/exclusion criteria for a synthetic cohort.

    Closely mirrors the CONSORT-style spec used in clinical trials.
    """

    n: int = 100
    age_range: tuple = (18, 75)
    sex_distribution: dict = field(
        default_factory=lambda: {"female": 0.6, "male": 0.4}
    )
    diseases_required: tuple = ()
    diseases_excluded: tuple = ()
    phq9_range: tuple | None = None
    gad7_range: tuple | None = None
    pcl5_range: tuple | None = None
    panss_range: tuple | None = None
    education_years_range: tuple = (8, 22)
    smoking_status_distribution: dict | None = None
    require_baseline_alliance: bool = True

    def matches(self, patient: Patient) -> bool:
        """Return whether *patient* satisfies the spec."""
        lo, hi = self.age_range
        if not lo <= patient.age <= hi:
            return False
        for required in self.diseases_required:
            if required not in patient.diseases:
                return False
        for excluded in self.diseases_excluded:
            if excluded in patient.diseases:
                return False
        for attr, span in (
            ("phq9", self.phq9_range), ("gad7", self.gad7_range),
            ("pcl5", self.pcl5_range), ("panss_total", self.panss_range),
        ):
            if span is None:
                continue
            value = getattr(patient.biomarkers, attr)
            if value is None or not span[0] <= value <= span[1]:
                return False
        return True

    def filter(self, patients: Sequence[Patient]) -> list[Patient]:
        return [p for p in patients if self.matches(p)]
