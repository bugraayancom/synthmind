"""Causal-inference utilities.

* :func:`counterfactual_run` — run the same patient through two
  interventions and return the contrast.
* :class:`ATEEstimator` — IPTW + g-formula estimators for the average
  treatment effect.
* :func:`cate_by_subgroup` — conditional average treatment effects.
* :class:`ConfoundingExperiment` — run a sensitivity sweep over
  unmeasured confounding strength.
"""

from __future__ import annotations

from .ate import ATEEstimator, cate_by_subgroup
from .confounding import ConfoundingExperiment
from .counterfactual import ITE, counterfactual_run
from .dag import CausalDAG

__all__ = [
    "ATEEstimator",
    "CausalDAG",
    "ConfoundingExperiment",
    "ITE",
    "cate_by_subgroup",
    "counterfactual_run",
]
