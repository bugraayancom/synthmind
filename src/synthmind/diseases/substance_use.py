"""Substance use disorders."""

from __future__ import annotations

from ._response import exponential_response
from .registry import Disease, DiseaseCategory, PsychConstraints, register


def _aud_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient, intervention=intervention, weeks=weeks,
        primary_biomarker="audit", primary_scale_max=40.0,
        decay_per_week=0.060,
        intervention_match={
            "CBT": 1.20,  # encompasses MET/CBT
            "ACT": 0.95, "DBT": 0.85, "MBCT": 0.85,
            "IPT": 0.55, "psychodynamic": 0.55, "PE": 0.45, "EMDR": 0.40,
        },
        secondary={"phq9": 0.30, "gad7": 0.25, "sds": 0.4},
    )


register(Disease(
    name="alcohol_use_disorder",
    label="Alcohol Use Disorder, moderate",
    icd10="F10.20",
    mesh="Alcoholism",
    category=DiseaseCategory.SUBSTANCE_USE,
    primary_biomarker="audit",
    psych_constraints=PsychConstraints(
        expected_response_window_weeks=(12, 24),
        citations=(
            "Project MATCH Research Group 1997 J Stud Alcohol 58:7",
            "Magill & Ray 2009 J Stud Alcohol Drugs 70:516",
        ),
    ),
    response_to_intervention=_aud_response,
    description="Recurrent alcohol use causing clinically significant impairment.",
    aliases=("aud",),
))


def _stimulant_use_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient, intervention=intervention, weeks=weeks,
        primary_biomarker="dast10", primary_scale_max=10.0,
        decay_per_week=0.045,
        intervention_match={
            "CBT": 1.15,  # contingency-management adjacent
            "ACT": 0.85, "DBT": 0.85, "MBCT": 0.70,
            "IPT": 0.45, "psychodynamic": 0.45, "PE": 0.45, "EMDR": 0.35,
        },
        secondary={"phq9": 0.20, "sds": 0.3},
    )


register(Disease(
    name="stimulant_use_disorder",
    label="Stimulant Use Disorder",
    icd10="F15.20",
    mesh="Substance-Related Disorders",
    category=DiseaseCategory.SUBSTANCE_USE,
    primary_biomarker="dast10",
    psych_constraints=PsychConstraints(
        expected_response_window_weeks=(12, 24),
        citations=("Higgins et al. 2003 Psychol Addict Behav 17:122",),
    ),
    response_to_intervention=_stimulant_use_response,
    description="Cocaine, methamphetamine or other stimulant use disorder.",
))
