"""Concrete behaviour models.

* :class:`ConstantAdherence`
* :class:`DecayingAdherence`
* :class:`StochasticSkipAdherence`
* :class:`PerceivedBurdenAdherence`
* :class:`WeibullDropout`
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np


@dataclass
class ConstantAdherence:
    """Bernoulli attendance with a fixed probability."""

    probability: float = 0.85

    def attended_sessions(self, *, rng, weeks_elapsed, scheduled_sessions,
                          intervention, patient) -> int:
        return int(np.sum(rng.uniform(size=scheduled_sessions) < self.probability))

    def has_dropped_out(self, *, rng, weeks_elapsed, intervention, patient) -> bool:
        return False


@dataclass
class DecayingAdherence:
    """Attendance probability decays exponentially over time."""

    initial_probability: float = 0.92
    decay_per_week: float = 0.015
    floor: float = 0.45

    def _p_at(self, weeks_elapsed: float) -> float:
        p = self.initial_probability * math.exp(-self.decay_per_week * weeks_elapsed)
        return float(max(self.floor, p))

    def attended_sessions(self, *, rng, weeks_elapsed, scheduled_sessions,
                          intervention, patient) -> int:
        p = self._p_at(weeks_elapsed)
        return int(np.sum(rng.uniform(size=scheduled_sessions) < p))

    def has_dropped_out(self, *, rng, weeks_elapsed, intervention, patient) -> bool:
        return False


@dataclass
class StochasticSkipAdherence:
    """Two-state Markov chain: present ↔ absent."""

    p_attend_given_attended: float = 0.92
    p_attend_given_skipped: float = 0.55

    def attended_sessions(self, *, rng, weeks_elapsed, scheduled_sessions,
                          intervention, patient) -> int:
        attended = 0
        last_attended = True
        for _ in range(scheduled_sessions):
            p = (
                self.p_attend_given_attended if last_attended
                else self.p_attend_given_skipped
            )
            now = bool(rng.uniform() < p)
            attended += int(now)
            last_attended = now
        return attended

    def has_dropped_out(self, *, rng, weeks_elapsed, intervention, patient) -> bool:
        return False


@dataclass
class PerceivedBurdenAdherence:
    """Attendance depends on out-of-session demands and PHQ-9 burden.

    Specifically, higher homework demands and higher symptom severity
    increase the probability of skipping a session — consistent with
    motivational impairment in depression.
    """

    base_probability: float = 0.88
    homework_burden_per_hour: float = 0.04
    severity_burden_per_unit: float = 0.005

    def _p(self, intervention, patient) -> float:
        homework_hours = intervention.homework_minutes_per_week / 60
        burden = (
            self.homework_burden_per_hour * homework_hours
            + self.severity_burden_per_unit * (patient.biomarkers.phq9 or 0.0)
        )
        return float(max(0.4, min(0.99, self.base_probability - burden)))

    def attended_sessions(self, *, rng, weeks_elapsed, scheduled_sessions,
                          intervention, patient) -> int:
        p = self._p(intervention, patient)
        return int(np.sum(rng.uniform(size=scheduled_sessions) < p))

    def has_dropped_out(self, *, rng, weeks_elapsed, intervention, patient) -> bool:
        return False


@dataclass
class WeibullDropout:
    """Weibull-distributed time-to-dropout (synthdiet's default)."""

    shape: float = 1.5
    scale_weeks: float = 40.0

    def _hazard_at(self, weeks_elapsed: float) -> float:
        if weeks_elapsed <= 0:
            return 0.0
        return float(
            self.shape / self.scale_weeks
            * (weeks_elapsed / self.scale_weeks) ** (self.shape - 1)
        )

    def has_dropped_out(self, *, rng, weeks_elapsed, intervention, patient) -> bool:
        if weeks_elapsed <= 0:
            return False
        # Survival probability at weeks_elapsed:
        survival = math.exp(-(weeks_elapsed / self.scale_weeks) ** self.shape)
        return bool(rng.uniform() > survival)

    def attended_sessions(self, *, rng, weeks_elapsed, scheduled_sessions,
                          intervention, patient) -> int:
        # Fall back to expected adherence when no skip model is composed.
        p = float(intervention.expected_adherence)
        return int(np.sum(rng.uniform(size=scheduled_sessions) < p))
