"""Psychometric instrument catalogue.

This package is the analogue of ``synthdiet.nutrition``: a curated
table of measurement instruments with metadata (range, cut-offs,
psychometric properties, citation). It is consumed by simulators
(for clinically meaningful change), validators, and the Streamlit
UI to render score interpretations.
"""

from __future__ import annotations

from . import catalog as _catalog  # noqa: F401  (registration side-effect)
from .instruments import (
    Instrument,
    all_instruments,
    by_construct,
    get_instrument,
    register_instrument,
)

__all__ = [
    "Instrument",
    "all_instruments",
    "by_construct",
    "get_instrument",
    "register_instrument",
]
