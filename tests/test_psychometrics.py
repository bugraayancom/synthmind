from __future__ import annotations

from synthmind import all_instruments, by_construct, get_instrument


def test_catalogue_has_at_least_30_entries():
    assert len(all_instruments()) >= 30


def test_phq9_severity_for_known_score():
    phq9 = get_instrument("phq9")
    assert phq9.severity_for(12) == "moderate"
    assert phq9.severity_for(2) == "minimal"
    assert phq9.severity_for(22) == "severe"


def test_by_construct_filters():
    depression = by_construct("depression")
    assert len(depression) >= 4
    assert all(i.construct == "depression" for i in depression)


def test_each_instrument_has_citation():
    for i in all_instruments():
        assert i.citation, f"missing citation for {i.key}"
