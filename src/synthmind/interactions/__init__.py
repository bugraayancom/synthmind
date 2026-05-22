"""Drug–biomarker and intervention–side-effect registry.

The registry encodes well-established interactions in clinical
psychology and psychopharmacology. Each entry has a citation. The
registry is consulted by simulators to apply secondary effects, by
the validator to flag implausible regimens, and by the Streamlit UI
to display contextual warnings.
"""

from __future__ import annotations

from . import catalog as _catalog  # noqa: F401  (registration side-effect)
from .registry import (
    Interaction,
    InteractionDirection,
    all_interactions,
    by_modality,
    get_interaction,
    register_interaction,
)

__all__ = [
    "Interaction",
    "InteractionDirection",
    "all_interactions",
    "by_modality",
    "get_interaction",
    "register_interaction",
]
