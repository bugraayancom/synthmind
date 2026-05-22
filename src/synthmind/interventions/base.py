"""The :class:`InterventionPlan` data model.

This is the analogue of ``synthdiet.diets.DietPlan``. It captures
everything needed to *deliver* a psychotherapy protocol to a synthetic
patient: modality, session schedule, intensity, expected adherence,
and free-form notes.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field

from ..utils.validators import ensure_non_negative, ensure_probability


@dataclass(frozen=True)
class InterventionPlan:
    """An immutable description of a psychotherapy protocol.

    Parameters
    ----------
    name:
        Display name (e.g. ``"CBT for moderate MDD, 16 sessions"``).
    modality:
        Canonical modality key — one of ``"CBT"``, ``"DBT"``, ``"PE"``,
        ``"EMDR"``, ``"IPT"``, ``"ACT"``, ``"MBCT"`` or
        ``"psychodynamic"``. Disease response curves dispatch on this
        key.
    sessions_total:
        Number of planned sessions across the whole course.
    session_minutes:
        Length of one session in minutes.
    sessions_per_week:
        Mean number of sessions per week (e.g. 1.0 for weekly CBT,
        2.5 for intensive PE).
    homework_minutes_per_week:
        Recommended out-of-session practice minutes.
    expected_adherence:
        Probability in ``[0, 1]`` that the patient attends a given
        scheduled session at baseline (before any per-patient
        modifier from the behaviour module).
    targets:
        List of biomarker keys the protocol primarily targets.
    components:
        Mapping ``component → relative weight`` (purely descriptive,
        e.g. cognitive restructuring 0.4, behavioural activation 0.3).
    notes:
        Free-form clinician notes shown in the UI.
    """

    name: str
    modality: str
    sessions_total: int
    session_minutes: int
    sessions_per_week: float
    homework_minutes_per_week: float
    expected_adherence: float
    targets: tuple = ()
    components: Mapping[str, float] = field(default_factory=dict)
    notes: str = ""

    _ALLOWED_MODALITIES = {
        "CBT", "DBT", "PE", "EMDR", "IPT", "ACT", "MBCT", "psychodynamic",
    }

    def __post_init__(self) -> None:
        if self.modality not in self._ALLOWED_MODALITIES:
            raise ValueError(
                f"Unknown modality {self.modality!r}; expected one of "
                f"{sorted(self._ALLOWED_MODALITIES)}"
            )
        if self.sessions_total <= 0:
            raise ValueError("sessions_total must be positive")
        if self.session_minutes <= 0:
            raise ValueError("session_minutes must be positive")
        ensure_non_negative(self.sessions_per_week, "sessions_per_week")
        ensure_non_negative(self.homework_minutes_per_week, "homework_minutes_per_week")
        ensure_probability(self.expected_adherence, "expected_adherence")
        if not isinstance(self.targets, tuple):
            object.__setattr__(self, "targets", tuple(self.targets))

    @property
    def expected_duration_weeks(self) -> float:
        if self.sessions_per_week <= 0:
            return float("inf")
        return self.sessions_total / self.sessions_per_week

    @property
    def total_contact_hours(self) -> float:
        return self.sessions_total * self.session_minutes / 60.0

    def summary(self) -> str:
        targets = ", ".join(self.targets) if self.targets else "global"
        return (
            f"{self.name} [{self.modality}] — {self.sessions_total}× "
            f"{self.session_minutes}-min sessions ({self.sessions_per_week:.1f}/wk), "
            f"{self.homework_minutes_per_week:.0f} min/wk homework, "
            f"adherence={self.expected_adherence:.0%}, targets=[{targets}]"
        )

    def with_adherence(self, expected_adherence: float) -> InterventionPlan:
        from dataclasses import replace
        return replace(self, expected_adherence=expected_adherence)

    def list_components(self) -> list[str]:
        return [f"{k} ({v:.0%})" for k, v in self.components.items()]

    def __str__(self) -> str:  # pragma: no cover - trivial
        return self.summary()
