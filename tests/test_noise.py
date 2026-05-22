from __future__ import annotations

import numpy as np
import pandas as pd

from synthmind import MeasurementError, inject_mar, inject_mcar, inject_mnar


def _df():
    rng = np.random.default_rng(42)
    return pd.DataFrame({
        "phq9": rng.uniform(0, 27, size=200),
        "gad7": rng.uniform(0, 21, size=200),
    })


def test_measurement_error_changes_values():
    df = _df()
    out = MeasurementError(columns=["phq9"], cv=0.1, seed=1).apply(df)
    assert not (df["phq9"].to_numpy() == out["phq9"].to_numpy()).all()


def test_inject_mcar_introduces_missingness():
    df = _df()
    out = inject_mcar(df, ["phq9"], rate=0.3, seed=42)
    assert out["phq9"].isna().sum() > 0


def test_inject_mar_uses_predictor():
    df = _df()
    out = inject_mar(df, ["gad7"], predictor="phq9", intercept=-2, slope=0.1, seed=42)
    assert out["gad7"].isna().sum() > 0


def test_inject_mnar_uses_value_itself():
    df = _df()
    out = inject_mnar(df, ["phq9"], intercept=-2, slope=0.1, seed=42)
    assert out["phq9"].isna().sum() > 0
