"""ANCOVA helper for two-arm trials with a baseline covariate."""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats


def ancova_two_arm(
    df: pd.DataFrame,
    *,
    arm_col: str,
    baseline_col: str,
    final_col: str,
    reference_arm: str | None = None,
) -> dict:
    """OLS estimate of arm effect adjusting for baseline."""
    arms = sorted(df[arm_col].unique())
    if len(arms) != 2:
        raise ValueError("ancova_two_arm requires exactly two arms")
    if reference_arm is None:
        reference_arm = arms[0]
    other_arm = [a for a in arms if a != reference_arm][0]

    sub = df.dropna(subset=[arm_col, baseline_col, final_col]).copy()
    sub["arm_dummy"] = (sub[arm_col] == other_arm).astype(float)
    X = np.column_stack(
        [
            np.ones(len(sub)),
            sub[baseline_col].to_numpy(),
            sub["arm_dummy"].to_numpy(),
        ]
    )
    y = sub[final_col].to_numpy()
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    residuals = y - X @ beta
    n, k = X.shape
    if n - k <= 0:
        return {"n": int(n), "k": int(k)}
    sigma2 = float((residuals @ residuals) / (n - k))
    cov = sigma2 * np.linalg.pinv(X.T @ X)
    se_arm = float(np.sqrt(cov[2, 2]))
    t_stat = float(beta[2] / se_arm) if se_arm > 0 else 0.0
    p = float(2 * stats.t.sf(abs(t_stat), df=n - k))
    return {
        "intercept": float(beta[0]),
        "baseline_coef": float(beta[1]),
        "arm_effect": float(beta[2]),
        "se_arm": se_arm,
        "t": t_stat,
        "p_value": p,
        "reference_arm": reference_arm,
        "n": int(n),
    }
