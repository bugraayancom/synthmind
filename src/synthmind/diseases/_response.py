"""Shared response-curve helpers used by every disease module.

We model symptom response as exponential decay toward an asymptote::

    severity(t) = severity_0 * exp(-k * t * match)

where ``match`` is the overlap between the disease and the intervention
mechanism (e.g. exposure therapy is highly matched to PTSD but poorly
matched to schizophrenia). The *delta* returned is the change from
baseline, ``severity(t) - severity_0``.

A working-alliance modifier attenuates the slope when the patient has
poor working alliance, consistent with the meta-analytic finding by
Flückiger et al. (2018, Psychotherapy 55:316–340) that alliance
explains ~7.5% of outcome variance.
"""

from __future__ import annotations

import math
from collections.abc import Mapping
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover
    from ..interventions.base import InterventionPlan
    from ..patients import Patient


def _alliance_modifier(patient: Patient) -> float:
    """Return a multiplicative modifier in roughly [0.6, 1.2]."""
    score = patient.biomarkers.working_alliance
    if score is None:
        return 1.0
    return float(0.6 + 0.6 * (score - 12) / 72)


def _adherence_modifier(intervention: InterventionPlan) -> float:
    """Higher session-completion expectations → larger expected effect."""
    return float(0.7 + 0.3 * intervention.expected_adherence)


def _dose_modifier(intervention: InterventionPlan) -> float:
    """Scale effect by session frequency and homework demands.

    A standard 1 session/week protocol with 90 min/wk homework returns
    ~1.0; a low-intensity sham (0.25 sessions/wk, no homework) returns
    ~0.20.
    """
    session_term = min(intervention.sessions_per_week / 1.0, 1.5)
    homework_term = 0.5 + 0.5 * min(intervention.homework_minutes_per_week / 90.0, 1.5)
    return float(session_term * homework_term)


def _intervention_match(
    intervention: InterventionPlan,
    matrix: Mapping[str, float],
    default: float = 0.4,
) -> float:
    """Look up the (disease, intervention)-specific effect coefficient."""
    return float(matrix.get(intervention.modality, default))


def exponential_response(
    *,
    patient: Patient,
    intervention: InterventionPlan,
    weeks: float,
    primary_biomarker: str,
    primary_scale_max: float,
    decay_per_week: float,
    intervention_match: Mapping[str, float],
    secondary: Mapping[str, float] | None = None,
) -> Mapping[str, float]:
    """Return per-biomarker deltas using the exponential-decay model.

    Parameters
    ----------
    primary_biomarker:
        Field on ``patient.biomarkers`` (e.g. ``"phq9"``).
    primary_scale_max:
        Upper bound of the scale, used when the patient lacks a
        baseline score (we then assume mid-severity).
    decay_per_week:
        Rate constant in :math:`exp(-k \\cdot t)`; typically ~0.05-0.12
        for psychotherapy in major depression.
    intervention_match:
        Mapping ``modality → multiplicative coefficient in [0, 1.5]``.
    secondary:
        Mapping of additional biomarker → fractional change of the
        primary delta to apply.
    """
    baseline = getattr(patient.biomarkers, primary_biomarker, None)
    if baseline is None:
        baseline = primary_scale_max * 0.5

    match = _intervention_match(intervention, intervention_match)
    alliance = _alliance_modifier(patient)
    adherence = _adherence_modifier(intervention)
    dose = _dose_modifier(intervention)

    fraction_remaining = math.exp(
        -decay_per_week * weeks * match * alliance * adherence * dose
    )
    new_severity = baseline * fraction_remaining
    primary_delta = new_severity - baseline  # negative = improvement

    deltas = {primary_biomarker: primary_delta}
    if secondary:
        for name, scale in secondary.items():
            deltas[name] = primary_delta * float(scale)
    return deltas
