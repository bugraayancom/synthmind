from __future__ import annotations

import pytest

from synthmind import all_interactions, get_interaction
from synthmind.interactions.registry import InteractionDirection


def test_registry_has_at_least_12_entries():
    assert len(all_interactions()) >= 12


def test_each_interaction_has_citation():
    for i in all_interactions():
        assert i.citation


def test_apply_increases_when_direction_is_increase():
    i = get_interaction("ssri_sexual_dysfunction")
    assert i.direction == InteractionDirection.INCREASE
    assert i.apply(100) > 100


def test_apply_decreases_when_direction_is_decrease():
    i = get_interaction("benzodiazepine_cognitive_impairment")
    assert i.direction == InteractionDirection.DECREASE
    assert i.apply(100) < 100


def test_unknown_key_raises():
    with pytest.raises(KeyError):
        get_interaction("nope")
