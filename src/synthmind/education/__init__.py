"""Teaching cases and OSCE-style grader."""

from __future__ import annotations

from .case import ClinicalCase, LearningObjective
from .cases_catalog import built_in_cases
from .osce import OSCEResult, OSCERubricItem, OSCEStation

__all__ = [
    "ClinicalCase",
    "LearningObjective",
    "OSCEResult",
    "OSCERubricItem",
    "OSCEStation",
    "built_in_cases",
]
