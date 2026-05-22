"""Core types for the interaction registry."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class InteractionDirection(str, Enum):
    """Whether an interaction *increases* or *decreases* the target metric."""

    INCREASE = "increase"
    DECREASE = "decrease"
    BIDIRECTIONAL = "bidirectional"


_REGISTRY: dict[str, Interaction] = {}


@dataclass(frozen=True)
class Interaction:
    """A registered drug–biomarker / process–outcome relationship."""

    key: str
    source: str  # e.g. "ssri", "alliance", "homework_compliance"
    target: str  # biomarker key or outcome construct
    modality: str | None = None  # therapy modality if applicable
    direction: InteractionDirection = InteractionDirection.INCREASE
    magnitude: float = 0.1  # fractional change at the canonical dose / dose-eq
    description: str = ""
    citation: str = ""

    def apply(self, value: float) -> float:
        """Apply this interaction multiplicatively to *value*."""
        sign = 1.0 if self.direction == InteractionDirection.INCREASE else -1.0
        return float(value) * (1.0 + sign * self.magnitude)


def register_interaction(interaction: Interaction) -> Interaction:
    if interaction.key in _REGISTRY:
        raise ValueError(f"Interaction {interaction.key!r} already registered")
    _REGISTRY[interaction.key] = interaction
    return interaction


def get_interaction(key: str) -> Interaction:
    if key not in _REGISTRY:
        raise KeyError(f"Unknown interaction {key!r}")
    return _REGISTRY[key]


def all_interactions() -> list[Interaction]:
    return sorted(_REGISTRY.values(), key=lambda i: i.key)


def by_modality(modality: str) -> list[Interaction]:
    return [i for i in _REGISTRY.values() if i.modality == modality]
