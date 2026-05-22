"""Psychometric instrument metadata."""

from __future__ import annotations

from dataclasses import dataclass

_REGISTRY: dict[str, Instrument] = {}


@dataclass(frozen=True)
class Instrument:
    """Metadata for a single psychometric instrument."""

    key: str  # snake_case key used in the biomarker model
    label: str
    construct: str  # e.g. "depression", "anxiety", "ptsd", "ocd"
    score_range: tuple[float, float]
    informant: str  # "self" | "clinician" | "informant"
    items: int
    response_format: str  # e.g. "0-3 Likert", "1-7 Likert"
    severity_cutoffs: tuple[tuple[float, str], ...] = ()
    reliable_change: float | None = None  # absolute score units
    minimal_clinically_important_difference: float | None = None
    citation: str = ""

    def severity_for(self, score: float) -> str:
        """Return the canonical severity label for *score* using cut-offs."""
        if score is None or not self.severity_cutoffs:
            return "unrated"
        last = self.severity_cutoffs[0][1]
        for cutoff, label in self.severity_cutoffs:
            if score >= cutoff:
                last = label
        return last


def register_instrument(instrument: Instrument) -> Instrument:
    if instrument.key in _REGISTRY:
        raise ValueError(f"Instrument {instrument.key!r} already registered")
    _REGISTRY[instrument.key] = instrument
    return instrument


def get_instrument(key: str) -> Instrument:
    if key not in _REGISTRY:
        raise KeyError(f"Unknown instrument {key!r}")
    return _REGISTRY[key]


def all_instruments() -> list[Instrument]:
    return sorted(_REGISTRY.values(), key=lambda i: (i.construct, i.key))


def by_construct(construct: str) -> list[Instrument]:
    return [i for i in _REGISTRY.values() if i.construct == construct]
