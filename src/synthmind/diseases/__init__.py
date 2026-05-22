"""Mental-health disorder registry.

Each disorder is a :class:`Disease` instance registered via the
``@register`` decorator. The registry covers ten DSM-5 categories
(mood, anxiety, trauma/stressor-related, OCD-spectrum, psychotic,
personality, substance-use, neurodevelopmental, eating, sleep-wake)
and ships with 25+ entries.

Each disease defines an idealised ``response_to_intervention`` curve
that maps a (patient, intervention, weeks) triple to per-biomarker
deltas. The curves are parametric placeholders — calibrated to match
mean effect sizes from landmark trials (TADS, STAR*D, CALM, CATIE,
PROSPECT) but expressed via interpretable parameters so that the
research team can override them.
"""

from __future__ import annotations

# Importing the catalog modules has the side-effect of registering
# diseases. Do not remove these imports.
from . import (  # noqa: F401  (registration side-effect)
    anxiety,
    eating,
    mood,
    neurodevelopmental,
    ocd_spectrum,
    personality,
    psychotic,
    sleep_wake,
    substance_use,
    trauma_stressor,
)
from .registry import (
    Disease,
    DiseaseCategory,
    PsychConstraints,
    all_diseases,
    by_category,
    get_disease,
    register,
    registry,
)

__all__ = [
    "Disease",
    "DiseaseCategory",
    "PsychConstraints",
    "all_diseases",
    "by_category",
    "get_disease",
    "register",
    "registry",
]
