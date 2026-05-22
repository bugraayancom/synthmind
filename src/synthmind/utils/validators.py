"""Lightweight runtime validators used by dataclasses."""

from __future__ import annotations


def ensure_non_negative(value: float, name: str) -> float:
    if value < 0:
        raise ValueError(f"{name} must be non-negative, got {value!r}")
    return float(value)


def ensure_probability(value: float, name: str) -> float:
    if not 0.0 <= float(value) <= 1.0:
        raise ValueError(f"{name} must lie in [0, 1], got {value!r}")
    return float(value)


def ensure_in_range(value: float, name: str, bounds: tuple[float, float]) -> float:
    lo, hi = bounds
    v = float(value)
    if not lo <= v <= hi:
        raise ValueError(f"{name} must lie in [{lo}, {hi}], got {value!r}")
    return v
