"""Project-wide default constants.

These mirror the conventions used by the sibling project ``synthdiet``
so that downstream tooling (RCT engines, validation reports, the
Streamlit interface) behaves predictably.
"""

from __future__ import annotations

DEFAULT_SEED: int = 42
"""Default random-state seed used everywhere when none is supplied."""

DEFAULT_SAMPLING_WEEKS: int = 4
"""Default cadence (in weeks) at which the simulator records timepoints."""

DEFAULT_DURATION_WEEKS: int = 12
"""Default trial duration. Twelve weeks is the canonical CBT/IPT length."""

PP_ADHERENCE_THRESHOLD: float = 0.7
"""Per-protocol adherence threshold (fraction of sessions attended)."""
