"""Sleep–wake disorders."""

from __future__ import annotations

from ._response import exponential_response
from .registry import Disease, DiseaseCategory, PsychConstraints, register


def _insomnia_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient, intervention=intervention, weeks=weeks,
        primary_biomarker="sleep_efficiency_pct", primary_scale_max=100.0,
        decay_per_week=0.090,
        intervention_match={
            "CBT": -1.30,  # CBT-I improves sleep efficiency (positive delta)
            "MBCT": -0.95, "ACT": -0.85, "DBT": -0.55, "IPT": -0.45,
            "psychodynamic": -0.40, "PE": -0.30, "EMDR": -0.35,
        },
        secondary={"phq9": 0.30, "gad7": 0.30, "sds": 0.30},
    )


# CBT-I improves sleep efficiency, i.e. it should *raise* the
# sleep_efficiency_pct biomarker. The shared exponential helper assumes
# improvement = decrease, so for sleep we register a small wrapper.
def _insomnia_wrapper(patient, intervention, weeks):
    delta = _insomnia_response(patient, intervention, weeks)
    out = dict(delta)
    if "sleep_efficiency_pct" in out:
        out["sleep_efficiency_pct"] = -out["sleep_efficiency_pct"]
    return out


register(Disease(
    name="insomnia_disorder",
    label="Insomnia Disorder",
    icd10="G47.00",
    mesh="Sleep Initiation and Maintenance Disorders",
    category=DiseaseCategory.SLEEP_WAKE,
    primary_biomarker="sleep_efficiency_pct",
    psych_constraints=PsychConstraints(
        expected_response_window_weeks=(4, 8),
        citations=(
            "Trauer et al. 2015 Ann Intern Med 163:191",
            "Edinger et al. 2009 J Consult Clin Psychol 77:692",
        ),
    ),
    response_to_intervention=_insomnia_wrapper,
    description="Chronic difficulty initiating or maintaining sleep.",
))
