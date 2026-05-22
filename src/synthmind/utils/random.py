"""Random-state helpers.

We accept any of: ``None``, ``int``, ``np.random.Generator``,
``np.random.RandomState``. Internally we always materialise to a
``numpy.random.Generator`` for reproducibility.
"""

from __future__ import annotations

import uuid
from typing import Union

import numpy as np

RandomState = Union[None, int, np.random.Generator, np.random.RandomState]
"""Type alias accepted everywhere a seed can be passed."""


def as_random_state(seed: RandomState = None) -> np.random.Generator:
    """Coerce *seed* into a :class:`numpy.random.Generator`.

    Parameters
    ----------
    seed:
        - ``None`` → fresh generator with OS entropy.
        - ``int`` → seeded ``default_rng``.
        - ``np.random.Generator`` → returned as-is.
        - ``np.random.RandomState`` (legacy) → wrapped.
    """
    if seed is None:
        return np.random.default_rng()
    if isinstance(seed, np.random.Generator):
        return seed
    if isinstance(seed, np.random.RandomState):
        return np.random.default_rng(seed.randint(0, 2**31 - 1))
    return np.random.default_rng(int(seed))


def new_patient_id(rng: np.random.Generator | None = None) -> str:
    """Generate a synthetic patient identifier.

    The convention follows ``synthdiet``: the first 8 hex digits of a
    UUID4. When *rng* is supplied, the ID is reproducible from the
    given seed.
    """
    if rng is None:
        return uuid.uuid4().hex[:8]
    # Compose 64 bits of entropy from two 32-bit draws to stay
    # within numpy's bounded-integer ranges, then format as hex.
    hi = int(rng.integers(0, 2**32, dtype=np.uint64, endpoint=False))
    lo = int(rng.integers(0, 2**32, dtype=np.uint64, endpoint=False))
    raw = (hi << 32) | lo
    return f"{raw:016x}"[:8]
