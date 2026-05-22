"""Average and conditional average treatment-effect estimators."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from ..trials.result import TrialResult


@dataclass
class ATEEstimator:
    """Estimate the average treatment effect from a :class:`TrialResult`."""

    biomarker: str = "phq9"

    def naive(self, result: TrialResult) -> float:
        """Naive difference of arm means on change scores."""
        df = result.outcomes
        change = f"change_{self.biomarker}"
        if len(result.arm_names) != 2:
            raise ValueError("naive() requires exactly two arms")
        a, b = result.arm_names
        return float(
            df.loc[df["arm"] == b, change].mean()
            - df.loc[df["arm"] == a, change].mean()
        )

    def iptw(
        self,
        result: TrialResult,
        propensity_features: list[str] | None = None,
    ) -> float:
        """Inverse-probability-of-treatment weighting estimator.

        Propensity scores are estimated by logistic regression on the
        baseline biomarker plus any *propensity_features* the user
        supplies. We use a small, dependency-free Newton-Raphson IRLS.
        """
        if len(result.arm_names) != 2:
            raise ValueError("iptw() requires exactly two arms")
        a, b = result.arm_names
        df = result.outcomes.copy()
        baseline_col = f"baseline_{self.biomarker}"
        cols = [baseline_col] + (propensity_features or [])
        for c in cols:
            if c not in df.columns:
                raise KeyError(f"missing covariate {c!r}")
        X = np.column_stack([np.ones(len(df))] + [df[c].to_numpy() for c in cols])
        z = (df["arm"].to_numpy() == b).astype(float)
        beta = self._irls(X, z)
        propensity = 1 / (1 + np.exp(-X @ beta))
        # Weights with stabilisation: w = z/p + (1-z)/(1-p), capped.
        propensity = np.clip(propensity, 0.05, 0.95)
        weights = z / propensity + (1 - z) / (1 - propensity)
        change = df[f"change_{self.biomarker}"].to_numpy()
        weighted_mean_b = (weights * z * change).sum() / (weights * z).sum()
        weighted_mean_a = (weights * (1 - z) * change).sum() / (weights * (1 - z)).sum()
        return float(weighted_mean_b - weighted_mean_a)

    def g_formula(
        self,
        result: TrialResult,
        propensity_features: list[str] | None = None,
    ) -> float:
        """G-formula via OLS outcome model."""
        if len(result.arm_names) != 2:
            raise ValueError("g_formula() requires exactly two arms")
        a, b = result.arm_names
        df = result.outcomes.copy()
        baseline_col = f"baseline_{self.biomarker}"
        change_col = f"change_{self.biomarker}"
        cols = [baseline_col] + (propensity_features or [])
        z = (df["arm"].to_numpy() == b).astype(float)
        X = np.column_stack([np.ones(len(df)), z] + [df[c].to_numpy() for c in cols])
        y = df[change_col].to_numpy()
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        return float(beta[1])

    @staticmethod
    def _irls(X: np.ndarray, y: np.ndarray, max_iter: int = 50, tol: float = 1e-6) -> np.ndarray:
        beta = np.zeros(X.shape[1])
        for _ in range(max_iter):
            eta = X @ beta
            mu = 1 / (1 + np.exp(-eta))
            mu = np.clip(mu, 1e-6, 1 - 1e-6)
            W = mu * (1 - mu)
            grad = X.T @ (y - mu)
            hess = -(X.T * W) @ X
            try:
                step = np.linalg.solve(hess, grad)
            except np.linalg.LinAlgError:
                break
            beta_new = beta - step
            if np.max(np.abs(beta_new - beta)) < tol:
                beta = beta_new
                break
            beta = beta_new
        return beta


def cate_by_subgroup(
    result: TrialResult,
    subgroup_column: str,
    biomarker: str = "phq9",
) -> dict[str, float]:
    """Conditional average treatment effects by subgroup.

    Returns ``{subgroup_value: mean_change_diff}``.
    """
    if len(result.arm_names) != 2:
        raise ValueError("cate_by_subgroup() requires exactly two arms")
    a, b = result.arm_names
    df = result.outcomes
    change = f"change_{biomarker}"
    if subgroup_column not in df.columns:
        raise KeyError(f"missing subgroup column {subgroup_column!r}")
    out: dict[str, float] = {}
    for value, sub in df.groupby(subgroup_column):
        a_vals = sub.loc[sub["arm"] == a, change]
        b_vals = sub.loc[sub["arm"] == b, change]
        if len(a_vals) >= 2 and len(b_vals) >= 2:
            out[str(value)] = float(b_vals.mean() - a_vals.mean())
    return out
