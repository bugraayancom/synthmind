"""Markov-chain disease-state generator.

Patients are sampled by walking a small Markov chain over the states
``healthy`` → ``acute`` → ``recurrent`` → ``chronic`` and assigning a
primary diagnosis at the chain's terminal state.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from ..patients import Patient
from ..utils.random import RandomState, as_random_state
from .distribution import DistributionGenerator


def _default_transitions() -> dict[str, dict[str, float]]:
    return {
        "healthy": {"healthy": 0.55, "acute": 0.45},
        "acute": {"acute": 0.20, "recurrent": 0.55, "chronic": 0.25},
        "recurrent": {"recurrent": 0.50, "chronic": 0.30, "remission": 0.20},
        "chronic": {"chronic": 0.85, "remission": 0.15},
        "remission": {"remission": 0.70, "recurrent": 0.30},
    }


def _default_diseases_for_state() -> dict[str, tuple[str, ...]]:
    return {
        "acute": ("major_depressive_disorder", "panic_disorder", "ptsd"),
        "recurrent": (
            "recurrent_depressive_disorder", "generalized_anxiety_disorder",
            "ocd",
        ),
        "chronic": (
            "persistent_depressive_disorder", "schizophrenia",
            "borderline_personality_disorder",
        ),
        "remission": (),
        "healthy": (),
    }


@dataclass
class MarkovGenerator:
    """Sample patients via random walks on a disease-state Markov chain."""

    steps: int = 4
    transitions: dict[str, dict[str, float]] = field(default_factory=_default_transitions)
    diseases_for_state: dict[str, tuple[str, ...]] = field(
        default_factory=_default_diseases_for_state
    )
    inner: DistributionGenerator | None = None
    seed: RandomState = None

    def _walk(self, rng: np.random.Generator) -> str:
        state = "healthy"
        for _ in range(self.steps):
            transitions = self.transitions.get(state, {state: 1.0})
            states = list(transitions.keys())
            probs = list(transitions.values())
            state = str(rng.choice(states, p=probs))
        return state

    def sample(self, n: int, seed: RandomState = None) -> list[Patient]:
        rng = as_random_state(seed if seed is not None else self.seed)
        gen = self.inner or DistributionGenerator(primary_diagnosis="", seed=rng)
        base = gen.sample(n, seed=rng)
        out: list[Patient] = []
        for patient in base:
            terminal = self._walk(rng)
            choices = self.diseases_for_state.get(terminal, ())
            new_diseases: tuple
            if not choices:
                new_diseases = ()
            else:
                new_diseases = (str(rng.choice(choices)),)
                # ~25% have a comorbid second condition.
                if rng.uniform() < 0.25 and len(choices) > 1:
                    second = str(rng.choice(choices))
                    if second != new_diseases[0]:
                        new_diseases = (*new_diseases, second)
            out.append(patient.evolve(diseases=new_diseases))
        return out
