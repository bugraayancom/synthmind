"""Optional matplotlib visualisations.

These functions degrade gracefully if matplotlib is not installed.
"""

from __future__ import annotations

from .plots import (
    consort_diagram,
    forest_plot,
    table_one,
    trajectory_plot,
)

__all__ = [
    "consort_diagram",
    "forest_plot",
    "table_one",
    "trajectory_plot",
]
