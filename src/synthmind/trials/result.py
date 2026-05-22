"""Trial result type with ITT / PP / AT analyses."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field

import numpy as np
import pandas as pd
from scipy import stats

from ..utils.constants import PP_ADHERENCE_THRESHOLD


@dataclass
class TrialResult:
    """The output of a trial run.

    Parameters
    ----------
    outcomes:
        Wide-form DataFrame ``patient_id, arm, baseline_<bm>,
        final_<bm>, change_<bm>, adherence, dropout``.
    randomisation:
        ``patient_id → arm`` mapping (used by AT analyses).
    primary_biomarker:
        Default biomarker for the analysis methods below.
    arm_names:
        Stable list of arm names used in the trial.
    metadata:
        Free-form metadata (n per arm, duration_weeks, ...).
    """

    outcomes: pd.DataFrame
    randomisation: Mapping[str, str]
    primary_biomarker: str
    arm_names: list[str]
    metadata: dict = field(default_factory=dict)
    consort: dict[str, dict[str, int]] = field(default_factory=dict)

    # ---- ITT --------------------------------------------------------------
    def intention_to_treat(
        self, biomarker: str | None = None, method: str = "ancova"
    ) -> dict[str, object]:
        """Intention-to-treat effect estimate.

        method="ancova" uses baseline as a covariate (recommended by
        Vickers & Altman 2001 BMJ 323:1123). ``method="change"`` uses
        change scores. ``method="anova"`` uses raw final values.
        """
        bm = biomarker or self.primary_biomarker
        df = self.outcomes.copy()
        change = f"change_{bm}"
        baseline = f"baseline_{bm}"
        final = f"final_{bm}"
        if method == "anova":
            return self._mean_diff(df, final, "anova")
        if method == "change":
            return self._mean_diff(df, change, "change")
        # ANCOVA — fit y = beta0 + beta1 * baseline + beta2 * arm
        return self._ancova(df, baseline, final)

    # ---- PP ---------------------------------------------------------------
    def per_protocol(
        self, threshold: float = PP_ADHERENCE_THRESHOLD,
        biomarker: str | None = None,
        method: str = "ancova",
    ) -> dict[str, object]:
        df = self.outcomes[self.outcomes["adherence"] >= threshold].copy()
        bm = biomarker or self.primary_biomarker
        baseline = f"baseline_{bm}"
        final = f"final_{bm}"
        if method == "ancova":
            return self._ancova(df, baseline, final)
        return self._mean_diff(df, f"change_{bm}", method)

    # ---- AT ---------------------------------------------------------------
    def as_treated(
        self, biomarker: str | None = None, method: str = "ancova"
    ) -> dict[str, object]:
        df = self.outcomes.copy()
        df = df[df["adherence"] >= 0.5]
        bm = biomarker or self.primary_biomarker
        baseline = f"baseline_{bm}"
        final = f"final_{bm}"
        if method == "ancova":
            return self._ancova(df, baseline, final)
        return self._mean_diff(df, f"change_{bm}", method)

    # ---- Adherence summary ------------------------------------------------
    @property
    def adherence_summary(self) -> dict[str, object]:
        return (
            self.outcomes.groupby("arm")["adherence"]
            .agg(["mean", "std", "min", "max"])
            .to_dict("index")
        )

    # ---- CONSORT diagram --------------------------------------------------
    def consort_diagram(self) -> dict[str, dict[str, int]]:
        """Return a CONSORT flow dictionary (assessed/randomised/lost/analysed)."""
        if self.consort:
            return dict(self.consort)
        out = {}
        for arm in self.arm_names:
            sub = self.outcomes[self.outcomes["arm"] == arm]
            n = int(len(sub))
            lost = int(sub["dropout"].sum())
            out[arm] = {
                "assessed_for_eligibility": n,
                "randomised": n,
                "received_intervention": n - lost,
                "lost_to_followup": lost,
                "analysed_itt": n,
                "analysed_pp": int((sub["adherence"] >= PP_ADHERENCE_THRESHOLD).sum()),
            }
        return out

    # ---- helpers ----------------------------------------------------------
    def _mean_diff(self, df: pd.DataFrame, column: str, label: str) -> dict[str, object]:
        if len(self.arm_names) != 2:
            raise NotImplementedError("Mean-diff path supports two arms only.")
        a, b = self.arm_names
        a_vals = df.loc[df["arm"] == a, column].dropna()
        b_vals = df.loc[df["arm"] == b, column].dropna()
        if len(a_vals) < 2 or len(b_vals) < 2:
            return {"method": label, "n_a": len(a_vals), "n_b": len(b_vals)}
        diff = float(b_vals.mean() - a_vals.mean())
        # Welch's t
        t_stat, p = stats.ttest_ind(b_vals, a_vals, equal_var=False)
        pooled_sd = float(np.sqrt(
            ((len(a_vals) - 1) * a_vals.var(ddof=1)
             + (len(b_vals) - 1) * b_vals.var(ddof=1))
            / (len(a_vals) + len(b_vals) - 2)
        ))
        d = float(diff / pooled_sd) if pooled_sd > 0 else 0.0
        return {
            "method": label, "diff": diff, "p_value": float(p),
            "t_stat": float(t_stat), "cohen_d": d,
            "n_a": int(len(a_vals)), "n_b": int(len(b_vals)),
            "mean_a": float(a_vals.mean()), "mean_b": float(b_vals.mean()),
        }

    def _ancova(
        self, df: pd.DataFrame, baseline: str, final: str
    ) -> dict[str, object]:
        if len(self.arm_names) != 2:
            raise NotImplementedError("ANCOVA path supports two arms only.")
        a, b = self.arm_names
        sub = df.dropna(subset=[baseline, final, "arm"]).copy()
        sub["arm_dummy"] = (sub["arm"] == b).astype(float)
        x_baseline = sub[baseline].to_numpy()
        x_arm = sub["arm_dummy"].to_numpy()
        y = sub[final].to_numpy()
        X = np.column_stack([np.ones_like(x_arm), x_baseline, x_arm])
        try:
            beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        except np.linalg.LinAlgError:
            return {"method": "ancova", "error": "lstsq failed"}
        residuals = y - X @ beta
        n, k = X.shape
        if n - k <= 0:
            return {"method": "ancova", "n": n}
        sigma2 = float((residuals @ residuals) / (n - k))
        cov = sigma2 * np.linalg.pinv(X.T @ X)
        se_arm = float(np.sqrt(cov[2, 2]))
        t_stat = float(beta[2] / se_arm) if se_arm > 0 else 0.0
        p = float(2 * stats.t.sf(abs(t_stat), df=n - k))
        return {
            "method": "ancova",
            "diff": float(beta[2]),
            "se": se_arm,
            "t_stat": t_stat,
            "p_value": p,
            "n": int(n),
            "baseline_coef": float(beta[1]),
        }
