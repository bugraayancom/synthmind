"""Neurodevelopmental disorders.

These conditions are typically managed with skill-building and
behavioural strategies rather than symptom-removing psychotherapy;
effect sizes here are conservative and represent functional outcome.
"""

from __future__ import annotations

from ._response import exponential_response
from .registry import Disease, DiseaseCategory, PsychConstraints, register


def _adhd_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient, intervention=intervention, weeks=weeks,
        primary_biomarker="sds", primary_scale_max=30.0,
        decay_per_week=0.045,
        intervention_match={
            "CBT": 1.10, "ACT": 0.85, "DBT": 0.85, "MBCT": 0.75,
            "IPT": 0.40, "psychodynamic": 0.40, "PE": 0.30, "EMDR": 0.35,
        },
        secondary={"phq9": 0.25, "gad7": 0.20, "whoqol_bref": -0.30},
    )


register(Disease(
    name="adhd",
    label="Attention-Deficit/Hyperactivity Disorder, adult",
    icd10="F90.0",
    mesh="Attention Deficit Disorder with Hyperactivity",
    category=DiseaseCategory.NEURODEVELOPMENTAL,
    primary_biomarker="sds",
    psych_constraints=PsychConstraints(
        expected_response_window_weeks=(12, 26),
        citations=("Safren et al. 2010 JAMA 304:875",),
    ),
    response_to_intervention=_adhd_response,
    description="Adult ADHD with persistent inattentive/hyperactive symptoms.",
))


def _autism_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient, intervention=intervention, weeks=weeks,
        primary_biomarker="sds", primary_scale_max=30.0,
        decay_per_week=0.025,
        intervention_match={
            "CBT": 1.05,  # adapted CBT for anxiety/depression in ASD
            "ACT": 0.85, "DBT": 0.65, "MBCT": 0.65,
            "IPT": 0.40, "psychodynamic": 0.30, "PE": 0.45, "EMDR": 0.40,
        },
        secondary={"gad7": 0.50, "phq9": 0.40},
    )


register(Disease(
    name="autism_spectrum_adult",
    label="Autism Spectrum Disorder, adult (with anxiety)",
    icd10="F84.0",
    mesh="Autism Spectrum Disorder",
    category=DiseaseCategory.NEURODEVELOPMENTAL,
    primary_biomarker="sds",
    psych_constraints=PsychConstraints(
        expected_response_window_weeks=(12, 26),
        citations=("Spain et al. 2015 Res Autism Spectr Disord 9:151",),
    ),
    response_to_intervention=_autism_response,
    description="Adults on the autism spectrum with anxiety comorbidity.",
))
