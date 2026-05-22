"""Sensitivity analysis: how much unmeasured confounding would
explain away the observed effect (E-value style; VanderWeele 2017)."""

from __future__ import annotations

import math
from collections.abc import Iterable
from dataclasses import dataclass


@dataclass
class ConfoundingExperiment:
    """A simple sensitivity sweep over confounding strength.

    Returns the implied risk-ratio that, on both the exposure-confounder
    and outcome-confounder paths, would shift the estimate to the null.
    Implements VanderWeele & Ding (2017) E-value formulation.
    """

    risk_ratio: float

    def e_value(self) -> float:
        """E-value for *risk_ratio* (using approximations for RR > 1)."""
        rr = max(self.risk_ratio, 1.0 / max(self.risk_ratio, 1e-9))
        return float(rr + math.sqrt(rr * (rr - 1)))

    def sweep(self, confounder_rrs: Iterable[float]) -> list[dict]:
        """For each candidate confounder RR, return the residual effect.

        ``residual = observed_RR / confounder_factor`` where
        ``confounder_factor = (RR_AU * RR_UY) / (RR_AU + RR_UY - 1)``.
        """
        rows: list[dict] = []
        for rr_u in confounder_rrs:
            rr_au = rr_uy = float(rr_u)
            confounder_factor = (rr_au * rr_uy) / (rr_au + rr_uy - 1)
            residual = self.risk_ratio / confounder_factor
            rows.append(
                {
                    "rr_confounder": rr_u,
                    "confounder_factor": confounder_factor,
                    "residual_rr": residual,
                    "explained_away": residual <= 1.0,
                }
            )
        return rows
