"""Core disease-registry types.

The decorator pattern below mirrors ``synthdiet``'s registry.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from enum import Enum
from typing import TYPE_CHECKING, Callable

if TYPE_CHECKING:  # pragma: no cover
    from ..interventions.base import InterventionPlan
    from ..patients import Patient


class DiseaseCategory(str, Enum):
    """DSM-5–style high-level categories used in the registry."""

    MOOD = "mood"
    ANXIETY = "anxiety"
    TRAUMA_STRESSOR = "trauma_stressor"
    OCD_SPECTRUM = "ocd_spectrum"
    PSYCHOTIC = "psychotic"
    PERSONALITY = "personality"
    SUBSTANCE_USE = "substance_use"
    NEURODEVELOPMENTAL = "neurodevelopmental"
    EATING = "eating"
    SLEEP_WAKE = "sleep_wake"


@dataclass(frozen=True)
class PsychConstraints:
    """Clinical constraints used by simulators and validators.

    Attributes
    ----------
    contraindicated_interventions:
        Names of intervention presets that should not be applied to
        patients with this diagnosis (e.g. exposure therapy in active
        psychosis).
    expected_response_window_weeks:
        Typical response window from the literature, used as a sanity
        check by ``validation``.
    minimum_alliance_for_response:
        Below this WAI-SR score, response is markedly attenuated.
    """

    contraindicated_interventions: tuple = ()
    expected_response_window_weeks: tuple = (6, 16)
    minimum_alliance_for_response: float = 36.0
    citations: tuple = ()


ResponseFn = Callable[
    ["Patient", "InterventionPlan", float],
    Mapping[str, float],
]


@dataclass(frozen=True)
class Disease:
    """A registered disorder.

    Parameters
    ----------
    name:
        Stable machine-readable key (snake_case).
    label:
        Human-readable label.
    icd10:
        ICD-10 code, e.g. ``"F32.1"`` for moderate depressive episode.
    mesh:
        MeSH term, e.g. ``"Depressive Disorder, Major"``.
    category:
        :class:`DiseaseCategory`.
    primary_biomarker:
        Name of the biomarker most directly indexing severity (e.g.
        ``"phq9"`` for major depressive disorder).
    psych_constraints:
        :class:`PsychConstraints` bundle.
    response_to_intervention:
        Callable returning per-biomarker delta dict.
    description:
        Free-text description used by docs and the Streamlit UI.
    """

    name: str
    label: str
    icd10: str
    mesh: str
    category: DiseaseCategory
    primary_biomarker: str
    psych_constraints: PsychConstraints
    response_to_intervention: ResponseFn
    description: str = ""
    aliases: tuple = ()

    @property
    def nutritional_constraints(self) -> PsychConstraints:
        """Backwards-compat alias matching the synthdiet API surface."""
        return self.psych_constraints


# --- registry -----------------------------------------------------------

registry: dict[str, Disease] = {}


def register(disease: Disease) -> Disease:
    """Register *disease* in the package-level registry."""
    if disease.name in registry:
        raise ValueError(f"Disease {disease.name!r} already registered")
    registry[disease.name] = disease
    for alias in disease.aliases:
        if alias in registry:
            raise ValueError(f"Alias {alias!r} collides with another disease")
        registry[alias] = disease
    return disease


def get_disease(name: str) -> Disease:
    """Return the :class:`Disease` registered under *name*."""
    if name not in registry:
        raise KeyError(f"Unknown disease {name!r}")
    return registry[name]


def all_diseases() -> list[Disease]:
    """Return a stable, deduplicated list of registered diseases."""
    seen: dict[str, Disease] = {}
    for d in registry.values():
        seen.setdefault(d.name, d)
    return sorted(seen.values(), key=lambda d: (d.category.value, d.name))


def by_category(category: DiseaseCategory) -> list[Disease]:
    """Return all diseases belonging to *category*."""
    return [d for d in all_diseases() if d.category == category]
