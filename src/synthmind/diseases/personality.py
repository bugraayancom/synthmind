"""Personality disorders (BPD as the canonical entry)."""

from __future__ import annotations

from ._response import exponential_response
from .registry import Disease, DiseaseCategory, PsychConstraints, register


def _bpd_response(patient, intervention, weeks):
    # Borderline personality disorder is the prototypical DBT target.
    return exponential_response(
        patient=patient, intervention=intervention, weeks=weeks,
        primary_biomarker="phq9", primary_scale_max=27.0,
        decay_per_week=0.045,
        intervention_match={
            "DBT": 1.40,
            "CBT": 0.95,  # schema-focused CBT
            "psychodynamic": 1.10,  # mentalisation-based therapy
            "ACT": 0.85, "MBCT": 0.75, "IPT": 0.65,
            "PE": 0.45, "EMDR": 0.55,
        },
        secondary={"gad7": 0.55, "sds": 0.5, "whoqol_bref": -0.4,
                   "cgi_s": 0.05},
    )


register(Disease(
    name="borderline_personality_disorder",
    label="Borderline Personality Disorder",
    icd10="F60.3",
    mesh="Borderline Personality Disorder",
    category=DiseaseCategory.PERSONALITY,
    primary_biomarker="phq9",
    psych_constraints=PsychConstraints(
        contraindicated_interventions=(),
        expected_response_window_weeks=(24, 52),
        minimum_alliance_for_response=42.0,
        citations=(
            "Linehan et al. 2006 Arch Gen Psychiatry 63:757",
            "Bateman & Fonagy 2009 Am J Psychiatry 166:1355",
        ),
    ),
    response_to_intervention=_bpd_response,
    description=(
        "BPD with affective instability, identity disturbance, "
        "interpersonal dysregulation and impulsivity."
    ),
    aliases=("bpd",),
))


def _avoidant_pd_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient, intervention=intervention, weeks=weeks,
        primary_biomarker="gad7", primary_scale_max=21.0,
        decay_per_week=0.030,
        intervention_match={
            "CBT": 1.10, "psychodynamic": 1.05, "ACT": 0.95,
            "MBCT": 0.75, "IPT": 0.65, "DBT": 0.65, "PE": 0.65, "EMDR": 0.45,
        },
        secondary={"phq9": 0.45, "sds": 0.45},
    )


register(Disease(
    name="avoidant_personality_disorder",
    label="Avoidant Personality Disorder",
    icd10="F60.6",
    mesh="Personality Disorders",
    category=DiseaseCategory.PERSONALITY,
    primary_biomarker="gad7",
    psych_constraints=PsychConstraints(
        expected_response_window_weeks=(24, 52),
        citations=("Emmelkamp et al. 2006 Br J Psychiatry 189:60",),
    ),
    response_to_intervention=_avoidant_pd_response,
    description="Pervasive social inhibition and feelings of inadequacy.",
))
