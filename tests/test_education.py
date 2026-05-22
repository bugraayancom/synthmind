from __future__ import annotations

from synthmind import (
    OSCEStation,
    built_in_cases,
    cbt_intervention,
    dbt_intervention,
)


def test_built_in_cases_count_is_15():
    cases = built_in_cases()
    assert len(cases) == 15


def test_cases_have_unique_ids():
    cases = built_in_cases()
    ids = [c.case_id for c in cases]
    assert len(set(ids)) == len(ids)


def test_case_markdown_and_html_render():
    case = built_in_cases()[0]
    md = case.as_markdown()
    html = case.as_html()
    assert "Vignette" in md
    assert "synthmind-case" in html


def test_case_has_learning_objectives():
    for c in built_in_cases():
        assert len(c.learning_objectives) >= 4


def test_osce_pass_with_correct_modality():
    case = built_in_cases()[0]  # MDD case → CBT reference
    station = OSCEStation(case=case)
    result = station.grade(cbt_intervention())
    assert result.passed
    assert result.weighted_total >= 0.65


def test_osce_fail_with_incompatible_modality():
    case = built_in_cases()[0]
    station = OSCEStation(case=case)
    # An IPT plan would be partial credit; pure DBT for a depressed
    # patient is more questionable.
    result = station.grade(dbt_intervention())
    assert result.weighted_total < 0.85
