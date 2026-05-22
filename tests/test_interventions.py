from __future__ import annotations

import pytest

from synthmind import (
    InterventionPlan,
    act_intervention,
    cbt_intervention,
    dbt_intervention,
    emdr_intervention,
    ipt_intervention,
    mbct_intervention,
    pe_intervention,
    preset_factory,
    preset_names,
    psychodynamic_intervention,
)


@pytest.mark.parametrize("factory", [
    cbt_intervention, dbt_intervention, pe_intervention, emdr_intervention,
    ipt_intervention, act_intervention, mbct_intervention,
    psychodynamic_intervention,
])
def test_preset_returns_valid_plan(factory):
    plan = factory()
    assert isinstance(plan, InterventionPlan)
    assert plan.sessions_total > 0
    assert 0 <= plan.expected_adherence <= 1


def test_preset_names_match_eight():
    assert sorted(preset_names()) == [
        "ACT", "CBT", "DBT", "EMDR", "IPT", "MBCT", "PE", "psychodynamic",
    ]


def test_preset_factory_lookup():
    assert preset_factory("CBT") is cbt_intervention
    with pytest.raises(KeyError):
        preset_factory("does_not_exist")


def test_summary_contains_modality_and_adherence():
    plan = cbt_intervention()
    s = plan.summary()
    assert "CBT" in s
    assert "adherence" in s


def test_with_adherence_returns_new_plan():
    plan = cbt_intervention()
    plan2 = plan.with_adherence(0.5)
    assert plan2.expected_adherence == 0.5
    assert plan.expected_adherence != plan2.expected_adherence


def test_invalid_adherence_raises():
    with pytest.raises(ValueError):
        cbt_intervention(expected_adherence=1.5)


def test_unknown_modality_raises():
    with pytest.raises(ValueError):
        InterventionPlan(
            name="bogus", modality="unknown", sessions_total=10,
            session_minutes=50, sessions_per_week=1, homework_minutes_per_week=30,
            expected_adherence=0.8,
        )
