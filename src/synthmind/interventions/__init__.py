"""Psychotherapy intervention presets.

Eight ready-made :class:`InterventionPlan` factory functions:

* :func:`cbt_intervention` — Cognitive Behavioural Therapy
* :func:`dbt_intervention` — Dialectical Behaviour Therapy
* :func:`pe_intervention` — Prolonged Exposure
* :func:`emdr_intervention` — Eye Movement Desensitisation & Reprocessing
* :func:`ipt_intervention` — Interpersonal Therapy
* :func:`act_intervention` — Acceptance and Commitment Therapy
* :func:`mbct_intervention` — Mindfulness-Based Cognitive Therapy
* :func:`psychodynamic_intervention` — Short-term Psychodynamic Therapy

Each preset returns the same :class:`InterventionPlan` type so that
the simulator and trial engine treat them uniformly.
"""

from __future__ import annotations

from .base import InterventionPlan
from .presets import (
    act_intervention,
    cbt_intervention,
    dbt_intervention,
    emdr_intervention,
    ipt_intervention,
    mbct_intervention,
    pe_intervention,
    preset_factory,
    preset_names,
    psychodynamic_intervention,
)

__all__ = [
    "InterventionPlan",
    "act_intervention",
    "cbt_intervention",
    "dbt_intervention",
    "emdr_intervention",
    "ipt_intervention",
    "mbct_intervention",
    "pe_intervention",
    "preset_factory",
    "preset_names",
    "psychodynamic_intervention",
]
