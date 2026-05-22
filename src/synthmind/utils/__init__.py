"""Utilities: random-state control, validators, constants."""

from __future__ import annotations

from .constants import (
    DEFAULT_DURATION_WEEKS,
    DEFAULT_SAMPLING_WEEKS,
    DEFAULT_SEED,
    PP_ADHERENCE_THRESHOLD,
)
from .random import RandomState, as_random_state, new_patient_id
from .validators import ensure_in_range, ensure_non_negative, ensure_probability

__all__ = [
    "DEFAULT_DURATION_WEEKS",
    "DEFAULT_SAMPLING_WEEKS",
    "DEFAULT_SEED",
    "PP_ADHERENCE_THRESHOLD",
    "RandomState",
    "as_random_state",
    "ensure_in_range",
    "ensure_non_negative",
    "ensure_probability",
    "new_patient_id",
]
