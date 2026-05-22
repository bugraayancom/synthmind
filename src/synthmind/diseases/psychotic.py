"""Schizophrenia spectrum and other psychotic disorders.

Note: psychotherapy in the psychotic-disorder domain is adjunctive
to antipsychotic pharmacotherapy. Effect sizes here are deliberately
modest, consistent with the CATIE and CBTp meta-analyses.
"""

from __future__ import annotations

from ._response import exponential_response
from .registry import Disease, DiseaseCategory, PsychConstraints, register


def _schizophrenia_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient, intervention=intervention, weeks=weeks,
        primary_biomarker="panss_total", primary_scale_max=210.0,
        decay_per_week=0.012,
        intervention_match={
            "CBT": 0.55,  # CBTp adjunct effect is small (Wykes 2008)
            "ACT": 0.40, "MBCT": 0.30,
            "IPT": 0.40, "psychodynamic": 0.40, "DBT": 0.40,
            "PE": 0.25,  # contraindicated for active hallucinations
            "EMDR": 0.25,
        },
        secondary={"sds": 0.35, "phq9": 0.30, "whoqol_bref": -0.30},
    )


register(Disease(
    name="schizophrenia",
    label="Schizophrenia",
    icd10="F20.9",
    mesh="Schizophrenia",
    category=DiseaseCategory.PSYCHOTIC,
    primary_biomarker="panss_total",
    psych_constraints=PsychConstraints(
        contraindicated_interventions=("PE",),
        expected_response_window_weeks=(12, 26),
        citations=(
            "CATIE — Lieberman et al. 2005 N Engl J Med 353:1209",
            "Wykes et al. 2008 Schizophr Bull 34:523",
        ),
    ),
    response_to_intervention=_schizophrenia_response,
    description=(
        "Schizophrenia. Cognitive behavioural therapy for psychosis "
        "(CBTp) provides modest adjunctive benefit on positive symptoms "
        "and functioning."
    ),
))


def _schizoaffective_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient, intervention=intervention, weeks=weeks,
        primary_biomarker="panss_total", primary_scale_max=210.0,
        decay_per_week=0.015,
        intervention_match={
            "CBT": 0.55, "ACT": 0.40, "MBCT": 0.35,
            "IPT": 0.30, "psychodynamic": 0.30, "DBT": 0.30,
            "PE": 0.20, "EMDR": 0.20,
        },
        secondary={"phq9": 0.40, "madrs": 0.45, "sds": 0.35},
    )


register(Disease(
    name="schizoaffective_disorder",
    label="Schizoaffective Disorder",
    icd10="F25.9",
    mesh="Schizoaffective Disorder",
    category=DiseaseCategory.PSYCHOTIC,
    primary_biomarker="panss_total",
    psych_constraints=PsychConstraints(
        contraindicated_interventions=("PE",),
        expected_response_window_weeks=(12, 26),
        citations=("Wykes et al. 2008 Schizophr Bull 34:523",),
    ),
    response_to_intervention=_schizoaffective_response,
    description="Concurrent psychotic and mood-disorder features.",
))
