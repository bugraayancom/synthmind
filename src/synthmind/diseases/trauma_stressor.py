"""Trauma- and stressor-related disorders."""

from __future__ import annotations

from ._response import exponential_response
from .registry import Disease, DiseaseCategory, PsychConstraints, register


def _ptsd_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient, intervention=intervention, weeks=weeks,
        primary_biomarker="pcl5", primary_scale_max=80.0,
        decay_per_week=0.075,
        intervention_match={
            "PE": 1.40, "EMDR": 1.30, "CBT": 1.10, "ACT": 0.80,
            "MBCT": 0.70, "IPT": 0.55, "psychodynamic": 0.60, "DBT": 0.65,
        },
        secondary={"phq9": 0.45, "gad7": 0.40, "sds": 0.55,
                   "sleep_efficiency_pct": -0.20},
    )


register(Disease(
    name="ptsd",
    label="Post-Traumatic Stress Disorder",
    icd10="F43.10",
    mesh="Stress Disorders, Post-Traumatic",
    category=DiseaseCategory.TRAUMA_STRESSOR,
    primary_biomarker="pcl5",
    psych_constraints=PsychConstraints(
        contraindicated_interventions=(),
        expected_response_window_weeks=(8, 16),
        citations=(
            "Foa et al. 2007 Effective Treatments for PTSD",
            "Bisson et al. 2013 Cochrane CD003388",
        ),
    ),
    response_to_intervention=_ptsd_response,
    description=(
        "PTSD following exposure to a traumatic event, with re-experiencing, "
        "avoidance, negative cognitions/mood and arousal symptoms."
    ),
))


def _acute_stress_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient, intervention=intervention, weeks=weeks,
        primary_biomarker="pcl5", primary_scale_max=80.0,
        decay_per_week=0.130,
        intervention_match={
            "CBT": 1.20, "PE": 1.10, "EMDR": 0.95, "ACT": 0.75,
            "MBCT": 0.70, "IPT": 0.50, "psychodynamic": 0.55, "DBT": 0.55,
        },
        secondary={"gad7": 0.40, "phq9": 0.30},
    )


register(Disease(
    name="acute_stress_disorder",
    label="Acute Stress Disorder",
    icd10="F43.0",
    mesh="Stress Disorders, Traumatic, Acute",
    category=DiseaseCategory.TRAUMA_STRESSOR,
    primary_biomarker="pcl5",
    psych_constraints=PsychConstraints(
        expected_response_window_weeks=(2, 6),
        citations=("Bryant et al. 2008 Am J Psychiatry 165:659",),
    ),
    response_to_intervention=_acute_stress_response,
    description="Trauma-related distress in the first month post-exposure.",
))


def _adjustment_disorder_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient, intervention=intervention, weeks=weeks,
        primary_biomarker="phq9", primary_scale_max=27.0,
        decay_per_week=0.110,
        intervention_match={
            "CBT": 1.05, "IPT": 1.10, "ACT": 0.95, "MBCT": 0.80,
            "PE": 0.55, "EMDR": 0.55, "psychodynamic": 0.85, "DBT": 0.55,
        },
        secondary={"gad7": 0.55, "sds": 0.4},
    )


register(Disease(
    name="adjustment_disorder",
    label="Adjustment Disorder with Mixed Anxiety and Depressed Mood",
    icd10="F43.23",
    mesh="Adjustment Disorders",
    category=DiseaseCategory.TRAUMA_STRESSOR,
    primary_biomarker="phq9",
    psych_constraints=PsychConstraints(
        expected_response_window_weeks=(4, 12),
        citations=("O'Donnell et al. 2019 Lancet Psychiatry 6:295",),
    ),
    response_to_intervention=_adjustment_disorder_response,
    description="Distress and impairment in response to an identifiable stressor.",
))
