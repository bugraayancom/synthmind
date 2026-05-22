"""Generate patients matching a declarative :class:`CohortSpec`."""

from __future__ import annotations

from dataclasses import dataclass

from ..patients import Patient
from ..utils.random import RandomState, as_random_state
from .base import CohortSpec
from .distribution import DistributionGenerator


@dataclass
class CohortSpecGenerator:
    """Repeat-sample-and-filter generator until *n* matches are produced.

    The sample size grows geometrically when the acceptance rate is
    low. Useful for reproducing inclusion criteria of landmark trials
    (e.g. STAR*D required HAMD ≥ 14 at baseline).
    """

    spec: CohortSpec
    inner: DistributionGenerator | None = None
    max_oversample: int = 50
    seed: RandomState = None

    def sample(self, n: int | None = None, seed: RandomState = None) -> list[Patient]:
        target = self.spec.n if n is None else n
        rng = as_random_state(seed if seed is not None else self.seed)
        gen = self.inner or DistributionGenerator(seed=rng)
        accepted: list[Patient] = []
        attempts = 0
        oversample_factor = 2
        while len(accepted) < target and attempts < self.max_oversample:
            chunk = gen.sample(target * oversample_factor, seed=rng)
            for p in chunk:
                if self.spec.matches(p):
                    accepted.append(p)
                    if len(accepted) >= target:
                        break
            attempts += 1
            oversample_factor *= 2
        if len(accepted) < target:
            raise RuntimeError(
                f"CohortSpecGenerator could not satisfy spec after "
                f"{attempts} attempts (collected {len(accepted)}/{target})."
            )
        return accepted[:target]
