"""Simulation engines.

Two engines are exposed:

* :class:`SimpleSimulator` — applies the registered disease response
  function for each diagnosis at each sampling timepoint.
* :class:`SymptomTrajectoryEngine` — the domain-specific engine,
  combining exponential symptom decay, a working-alliance moderator
  and a per-session dropout hazard. This is the canonical engine and
  matches the meta-prompt's ``SIM_MODEL_NAME``.
"""

from __future__ import annotations

from .base import SimulationResult, Simulator, TimePoint
from .symptom_trajectory import SymptomTrajectoryEngine

# Preserve the synthdiet-style ``SimpleSimulator`` alias.
SimpleSimulator = Simulator

__all__ = [
    "SimpleSimulator",
    "SimulationResult",
    "Simulator",
    "SymptomTrajectoryEngine",
    "TimePoint",
]
