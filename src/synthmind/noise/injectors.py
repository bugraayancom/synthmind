"""Add measurement error and missingness to simulated outcomes."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

import numpy as np
import pandas as pd

from ..utils.random import RandomState, as_random_state


@dataclass
class MeasurementError:
    """Add Gaussian measurement noise to one or more biomarkers.

    *cv* is the coefficient of variation, expressed as a fraction
    (``0.05`` = 5% CV).
    """

    columns: Sequence[str]
    cv: float = 0.05
    seed: RandomState = None

    def apply(self, df: pd.DataFrame) -> pd.DataFrame:
        rng = as_random_state(self.seed)
        out = df.copy()
        for col in self.columns:
            if col not in out.columns:
                continue
            sd = out[col].abs() * self.cv
            out[col] = out[col] + rng.normal(0, 1, size=len(out)) * sd
        return out


@dataclass
class MissingData:
    """Marker class for missing-data injectors."""

    pass


def inject_mcar(
    df: pd.DataFrame,
    columns: Sequence[str],
    rate: float = 0.1,
    seed: RandomState = None,
) -> pd.DataFrame:
    """Missing completely at random."""
    rng = as_random_state(seed)
    out = df.copy()
    for col in columns:
        mask = rng.uniform(size=len(out)) < rate
        out.loc[mask, col] = np.nan
    return out


def inject_mar(
    df: pd.DataFrame,
    columns: Sequence[str],
    *,
    predictor: str,
    intercept: float = -2.0,
    slope: float = 0.05,
    seed: RandomState = None,
) -> pd.DataFrame:
    """Missing at random — probability depends on an observed *predictor*.

    Logistic missingness:
        P(missing) = sigmoid(intercept + slope * predictor)
    """
    rng = as_random_state(seed)
    out = df.copy()
    if predictor not in out.columns:
        raise KeyError(f"predictor {predictor!r} not in DataFrame")
    z = intercept + slope * out[predictor].to_numpy()
    p = 1 / (1 + np.exp(-z))
    for col in columns:
        mask = rng.uniform(size=len(out)) < p
        out.loc[mask, col] = np.nan
    return out


def inject_mnar(
    df: pd.DataFrame,
    columns: Sequence[str],
    *,
    intercept: float = -2.0,
    slope: float = 0.05,
    seed: RandomState = None,
) -> pd.DataFrame:
    """Missing not at random — probability depends on the unobserved value itself."""
    rng = as_random_state(seed)
    out = df.copy()
    for col in columns:
        if col not in out.columns:
            continue
        z = intercept + slope * out[col].to_numpy()
        p = 1 / (1 + np.exp(-z))
        mask = rng.uniform(size=len(out)) < p
        out.loc[mask, col] = np.nan
    return out
