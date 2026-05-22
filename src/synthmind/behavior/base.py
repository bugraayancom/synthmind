"""Common :class:`BehaviorModel` interface."""

from __future__ import annotations

from typing import TYPE_CHECKING, Protocol

import numpy as np

if TYPE_CHECKING:  # pragma: no cover
    from ..interventions.base import InterventionPlan
    from ..patients import Patient


class BehaviorModel(Protocol):
    """Decide attendance and dropout."""

    def attended_sessions(
        self,
        *,
        rng: np.random.Generator,
        weeks_elapsed: float,
        scheduled_sessions: int,
        intervention: InterventionPlan,
        patient: Patient,
    ) -> int:
        """Return number of sessions actually attended in this step."""
        ...

    def has_dropped_out(
        self,
        *,
        rng: np.random.Generator,
        weeks_elapsed: float,
        intervention: InterventionPlan,
        patient: Patient,
    ) -> bool:
        """Return True if the patient has dropped out by *weeks_elapsed*."""
        ...
