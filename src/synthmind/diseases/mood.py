"""Mood disorders.

References for response coefficients:
    Cuijpers et al. (2020), World Psychiatry 19:92 — CBT for MDD
    Driessen et al. (2017), Cochrane CD008381 — psychodynamic
    Kupfer et al. (2012), Lancet 379:1045 — bipolar maintenance
    Reynolds et al. (2006) — PROSPECT, late-life depression
"""

from __future__ import annotations

from ._response import exponential_response
from .registry import Disease, DiseaseCategory, PsychConstraints, register


def _mdd_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient,
        intervention=intervention,
        weeks=weeks,
        primary_biomarker="phq9",
        primary_scale_max=27.0,
        decay_per_week=0.075,
        intervention_match={
            "CBT": 1.20,
            "IPT": 1.10,
            "MBCT": 0.95,
            "ACT": 0.95,
            "psychodynamic": 0.85,
            "DBT": 0.65,
            "PE": 0.45,
            "EMDR": 0.55,
        },
        secondary={"hamd17": 1.4, "madrs": 1.6, "bdi_ii": 1.6, "sds": 0.6,
                   "whoqol_bref": -0.5, "cgi_s": 0.05},
    )


register(Disease(
    name="major_depressive_disorder",
    label="Major Depressive Disorder, single episode (moderate)",
    icd10="F32.1",
    mesh="Depressive Disorder, Major",
    category=DiseaseCategory.MOOD,
    primary_biomarker="phq9",
    psych_constraints=PsychConstraints(
        contraindicated_interventions=(),
        expected_response_window_weeks=(6, 12),
        minimum_alliance_for_response=36.0,
        citations=(
            "Cuijpers et al. 2020 World Psychiatry 19:92",
            "STAR*D — Rush et al. 2006 Am J Psychiatry 163:1905",
        ),
    ),
    response_to_intervention=_mdd_response,
    description=(
        "Major depressive disorder, moderate severity. Canonical target "
        "of CBT and IPT efficacy trials; serves as the reference disease "
        "in synthmind."
    ),
    aliases=("mdd",),
))


def _persistent_depressive_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient,
        intervention=intervention,
        weeks=weeks,
        primary_biomarker="phq9",
        primary_scale_max=27.0,
        decay_per_week=0.045,
        intervention_match={
            "CBT": 1.05,
            "IPT": 1.05,
            "psychodynamic": 1.10,
            "MBCT": 0.85,
            "ACT": 0.85,
            "DBT": 0.55,
            "PE": 0.30,
            "EMDR": 0.40,
        },
        secondary={"hamd17": 1.4, "sds": 0.5, "whoqol_bref": -0.4},
    )


register(Disease(
    name="persistent_depressive_disorder",
    label="Persistent Depressive Disorder (Dysthymia)",
    icd10="F34.1",
    mesh="Dysthymic Disorder",
    category=DiseaseCategory.MOOD,
    primary_biomarker="phq9",
    psych_constraints=PsychConstraints(
        expected_response_window_weeks=(12, 24),
        citations=("Cuijpers et al. 2010 Br J Psychiatry 196:173",),
    ),
    response_to_intervention=_persistent_depressive_response,
    description="Chronic, low-grade depression lasting at least two years.",
))


def _bipolar_response(patient, intervention, weeks):
    # Psychotherapy for bipolar primarily reduces relapse risk; we
    # model a smaller direct symptom delta.
    return exponential_response(
        patient=patient,
        intervention=intervention,
        weeks=weeks,
        primary_biomarker="madrs",
        primary_scale_max=60.0,
        decay_per_week=0.030,
        intervention_match={
            "CBT": 0.85,
            "IPT": 1.00,
            "MBCT": 0.85,
            "ACT": 0.55,
            "DBT": 0.45,
            "PE": 0.20,
            "EMDR": 0.20,
            "psychodynamic": 0.55,
        },
        secondary={"phq9": 0.45, "sds": 0.4},
    )


register(Disease(
    name="bipolar_disorder_ii",
    label="Bipolar II disorder (current depressive episode)",
    icd10="F31.81",
    mesh="Bipolar Disorder",
    category=DiseaseCategory.MOOD,
    primary_biomarker="madrs",
    psych_constraints=PsychConstraints(
        contraindicated_interventions=(),  # caution rather than absolute
        expected_response_window_weeks=(12, 24),
        citations=("Miklowitz et al. 2007 Arch Gen Psychiatry 64:419",),
    ),
    response_to_intervention=_bipolar_response,
    description=(
        "Bipolar II disorder, currently in a depressive phase. "
        "Adjunctive psychotherapy supports pharmacotherapy."
    ),
))


def _recurrent_mdd_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient,
        intervention=intervention,
        weeks=weeks,
        primary_biomarker="phq9",
        primary_scale_max=27.0,
        decay_per_week=0.060,
        intervention_match={
            "CBT": 1.10, "MBCT": 1.20,  # MBCT prevents relapse strongly
            "IPT": 1.00, "psychodynamic": 0.90, "ACT": 0.95,
            "DBT": 0.65, "PE": 0.45, "EMDR": 0.55,
        },
        secondary={"hamd17": 1.4, "madrs": 1.5, "sds": 0.5},
    )


register(Disease(
    name="recurrent_depressive_disorder",
    label="Recurrent Depressive Disorder",
    icd10="F33.1",
    mesh="Depressive Disorder, Major",
    category=DiseaseCategory.MOOD,
    primary_biomarker="phq9",
    psych_constraints=PsychConstraints(
        expected_response_window_weeks=(8, 16),
        citations=("Kuyken et al. 2015 Lancet 386:63",),
    ),
    response_to_intervention=_recurrent_mdd_response,
    description=(
        "Recurrent depressive disorder; MBCT is particularly effective "
        "at preventing relapse in this population."
    ),
))
