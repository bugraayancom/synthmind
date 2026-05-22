from __future__ import annotations

import pytest

from synthmind import all_diseases, by_category, get_disease
from synthmind.diseases.registry import DiseaseCategory


def test_registry_has_at_least_25_diseases():
    assert len(all_diseases()) >= 25


def test_each_disease_has_required_fields():
    for d in all_diseases():
        assert d.name and d.label and d.icd10
        assert d.primary_biomarker
        assert isinstance(d.category, DiseaseCategory)


def test_get_disease_alias():
    mdd = get_disease("major_depressive_disorder")
    assert get_disease("mdd") is mdd


def test_unknown_disease_raises():
    with pytest.raises(KeyError):
        get_disease("does_not_exist")


def test_by_category_returns_only_that_category():
    mood = by_category(DiseaseCategory.MOOD)
    assert all(d.category == DiseaseCategory.MOOD for d in mood)
    assert any(d.name == "major_depressive_disorder" for d in mood)


def test_response_to_intervention_returns_dict_of_floats(patient_with_mdd, cbt_plan):
    disease = get_disease("major_depressive_disorder")
    deltas = disease.response_to_intervention(patient_with_mdd, cbt_plan, weeks=12)
    assert isinstance(deltas, dict)
    assert "phq9" in deltas
    assert deltas["phq9"] < 0  # CBT reduces PHQ-9


def test_categories_cover_at_least_six():
    categories = {d.category for d in all_diseases()}
    assert len(categories) >= 6
