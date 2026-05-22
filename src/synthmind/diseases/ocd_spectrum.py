"""Obsessive-compulsive and related disorders."""

from __future__ import annotations

from ._response import exponential_response
from .registry import Disease, DiseaseCategory, PsychConstraints, register


def _ocd_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient, intervention=intervention, weeks=weeks,
        primary_biomarker="ybocs", primary_scale_max=40.0,
        decay_per_week=0.060,
        intervention_match={
            "CBT": 1.30,  # encompassing ERP variant of CBT
            "PE": 1.10, "ACT": 0.85, "MBCT": 0.75,
            "IPT": 0.45, "psychodynamic": 0.40, "DBT": 0.50, "EMDR": 0.45,
        },
        secondary={"gad7": 0.40, "phq9": 0.25, "sds": 0.4},
    )


register(Disease(
    name="ocd",
    label="Obsessive-Compulsive Disorder",
    icd10="F42",
    mesh="Obsessive-Compulsive Disorder",
    category=DiseaseCategory.OCD_SPECTRUM,
    primary_biomarker="ybocs",
    psych_constraints=PsychConstraints(
        expected_response_window_weeks=(12, 20),
        citations=(
            "Foa et al. 2005 Am J Psychiatry 162:151",
            "Skapinakis et al. 2016 Lancet Psychiatry 3:730",
        ),
    ),
    response_to_intervention=_ocd_response,
    description="OCD with intrusive obsessions and compulsive rituals.",
))


def _bdd_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient, intervention=intervention, weeks=weeks,
        primary_biomarker="ybocs", primary_scale_max=40.0,
        decay_per_week=0.050,
        intervention_match={
            "CBT": 1.20, "PE": 1.00, "ACT": 0.85, "MBCT": 0.70,
            "IPT": 0.45, "psychodynamic": 0.55, "DBT": 0.45, "EMDR": 0.55,
        },
        secondary={"phq9": 0.30, "sds": 0.4},
    )


register(Disease(
    name="body_dysmorphic_disorder",
    label="Body Dysmorphic Disorder",
    icd10="F45.22",
    mesh="Body Dysmorphic Disorders",
    category=DiseaseCategory.OCD_SPECTRUM,
    primary_biomarker="ybocs",
    psych_constraints=PsychConstraints(
        expected_response_window_weeks=(12, 24),
        citations=("Phillips et al. 2014 J Am Acad Dermatol 71:551",),
    ),
    response_to_intervention=_bdd_response,
    description="Preoccupation with perceived defects in physical appearance.",
))


def _trichotillomania_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient, intervention=intervention, weeks=weeks,
        primary_biomarker="ybocs", primary_scale_max=40.0,
        decay_per_week=0.090,
        intervention_match={
            "CBT": 1.20,  # habit-reversal training under the CBT umbrella
            "ACT": 1.10, "DBT": 0.90, "MBCT": 0.75,
            "IPT": 0.40, "psychodynamic": 0.40, "PE": 0.45, "EMDR": 0.40,
        },
        secondary={"sds": 0.3},
    )


register(Disease(
    name="trichotillomania",
    label="Trichotillomania (Hair-Pulling Disorder)",
    icd10="F63.3",
    mesh="Trichotillomania",
    category=DiseaseCategory.OCD_SPECTRUM,
    primary_biomarker="ybocs",
    psych_constraints=PsychConstraints(
        expected_response_window_weeks=(8, 12),
        citations=("Bloch et al. 2007 Biol Psychiatry 62:839",),
    ),
    response_to_intervention=_trichotillomania_response,
    description="Recurrent pulling out of one's hair leading to hair loss.",
))
