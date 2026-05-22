"""Validation report data type."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ValidationReport:
    """Outcome of one validation against a landmark trial."""

    trial: str
    biomarker: str
    observed: float
    expected: float
    tolerance: float
    n_simulated: int
    notes: str = ""

    @property
    def passed(self) -> bool:
        return abs(self.observed - self.expected) <= self.tolerance

    def __str__(self) -> str:  # pragma: no cover - pretty print only
        status = "PASS" if self.passed else "FAIL"
        return (
            f"[{status}] {self.trial} on {self.biomarker}: "
            f"observed={self.observed:.2f} expected={self.expected:.2f} "
            f"(±{self.tolerance:.2f}) n={self.n_simulated}"
        )
