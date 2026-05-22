"""Synthetic patient generators (five strategies).

* :class:`RandomGenerator` — independent uniform draws (debug).
* :class:`DistributionGenerator` — Gaussian/uniform per-field with
  realistic clinical means and SDs.
* :class:`CopulaGenerator` — Gaussian copula reproducing target
  correlations between biomarkers (e.g. PHQ-9 ↔ GAD-7).
* :class:`CohortSpecGenerator` — declarative ``CohortSpec`` matching
  inclusion/exclusion criteria of a target trial.
* :class:`MarkovGenerator` — generates trajectories sampled from a
  transient/recurrent/chronic Markov chain over disease states.
"""

from __future__ import annotations

from .base import CohortSpec, Generator
from .cohort_spec import CohortSpecGenerator
from .copula import CopulaGenerator
from .distribution import DistributionGenerator
from .markov import MarkovGenerator
from .random_basic import RandomGenerator

__all__ = [
    "CohortSpec",
    "CohortSpecGenerator",
    "CopulaGenerator",
    "DistributionGenerator",
    "Generator",
    "MarkovGenerator",
    "RandomGenerator",
]
