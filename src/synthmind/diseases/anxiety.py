"""Anxiety disorders."""

from __future__ import annotations

from ._response import exponential_response
from .registry import Disease, DiseaseCategory, PsychConstraints, register


def _gad_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient, intervention=intervention, weeks=weeks,
        primary_biomarker="gad7", primary_scale_max=21.0,
        decay_per_week=0.085,
        intervention_match={
            "CBT": 1.20, "ACT": 1.10, "MBCT": 1.00, "IPT": 0.75,
            "psychodynamic": 0.80, "DBT": 0.65, "PE": 0.55, "EMDR": 0.40,
        },
        secondary={"phq9": 0.45, "sds": 0.5, "whoqol_bref": -0.4},
    )


register(Disease(
    name="generalized_anxiety_disorder",
    label="Generalized Anxiety Disorder",
    icd10="F41.1",
    mesh="Anxiety Disorders",
    category=DiseaseCategory.ANXIETY,
    primary_biomarker="gad7",
    psych_constraints=PsychConstraints(
        expected_response_window_weeks=(8, 16),
        citations=(
            "Hofmann et al. 2012 Cogn Ther Res 36:427",
            "CALM — Roy-Byrne et al. 2010 JAMA 303:1921",
        ),
    ),
    response_to_intervention=_gad_response,
    description="Persistent and excessive worry that impairs daily functioning.",
    aliases=("gad",),
))


def _panic_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient, intervention=intervention, weeks=weeks,
        primary_biomarker="gad7", primary_scale_max=21.0,
        decay_per_week=0.110,
        intervention_match={
            "CBT": 1.30, "PE": 1.10, "ACT": 1.00, "MBCT": 0.85,
            "IPT": 0.65, "psychodynamic": 0.70, "DBT": 0.55, "EMDR": 0.55,
        },
        secondary={"phq9": 0.30, "sds": 0.55},
    )


register(Disease(
    name="panic_disorder",
    label="Panic Disorder",
    icd10="F41.0",
    mesh="Panic Disorder",
    category=DiseaseCategory.ANXIETY,
    primary_biomarker="gad7",
    psych_constraints=PsychConstraints(
        expected_response_window_weeks=(8, 16),
        citations=("Barlow et al. 2000 JAMA 283:2529",),
    ),
    response_to_intervention=_panic_response,
    description="Recurrent unexpected panic attacks with persistent concern.",
))


def _social_anxiety_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient, intervention=intervention, weeks=weeks,
        primary_biomarker="gad7", primary_scale_max=21.0,
        decay_per_week=0.075,
        intervention_match={
            "CBT": 1.20, "PE": 1.05, "ACT": 0.95, "MBCT": 0.80,
            "IPT": 0.70, "psychodynamic": 0.75, "DBT": 0.55, "EMDR": 0.45,
        },
        secondary={"phq9": 0.40, "sds": 0.6},
    )


register(Disease(
    name="social_anxiety_disorder",
    label="Social Anxiety Disorder",
    icd10="F40.10",
    mesh="Phobia, Social",
    category=DiseaseCategory.ANXIETY,
    primary_biomarker="gad7",
    psych_constraints=PsychConstraints(
        expected_response_window_weeks=(8, 16),
        citations=("Mayo-Wilson et al. 2014 Lancet Psychiatry 1:368",),
    ),
    response_to_intervention=_social_anxiety_response,
    description="Marked fear of social or performance situations.",
))


def _specific_phobia_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient, intervention=intervention, weeks=weeks,
        primary_biomarker="gad7", primary_scale_max=21.0,
        decay_per_week=0.140,
        intervention_match={
            "CBT": 1.20, "PE": 1.40, "EMDR": 0.70, "ACT": 0.80,
            "MBCT": 0.55, "IPT": 0.30, "psychodynamic": 0.40, "DBT": 0.30,
        },
        secondary={"sds": 0.4},
    )


register(Disease(
    name="specific_phobia",
    label="Specific Phobia",
    icd10="F40.2",
    mesh="Phobic Disorders",
    category=DiseaseCategory.ANXIETY,
    primary_biomarker="gad7",
    psych_constraints=PsychConstraints(
        expected_response_window_weeks=(2, 8),
        citations=("Wolitzky-Taylor et al. 2008 Clin Psychol Rev 28:1021",),
    ),
    response_to_intervention=_specific_phobia_response,
    description="Marked fear or anxiety about a specific object or situation.",
))


def _agoraphobia_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient, intervention=intervention, weeks=weeks,
        primary_biomarker="gad7", primary_scale_max=21.0,
        decay_per_week=0.080,
        intervention_match={
            "CBT": 1.25, "PE": 1.20, "ACT": 0.95, "MBCT": 0.75,
            "IPT": 0.50, "psychodynamic": 0.55, "DBT": 0.55, "EMDR": 0.45,
        },
        secondary={"phq9": 0.35, "sds": 0.55},
    )


register(Disease(
    name="agoraphobia",
    label="Agoraphobia",
    icd10="F40.00",
    mesh="Agoraphobia",
    category=DiseaseCategory.ANXIETY,
    primary_biomarker="gad7",
    psych_constraints=PsychConstraints(
        expected_response_window_weeks=(8, 16),
        citations=("Gloster et al. 2011 J Consult Clin Psychol 79:406",),
    ),
    response_to_intervention=_agoraphobia_response,
    description="Marked fear of two or more public situations.",
))
