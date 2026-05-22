"""Feeding and eating disorders."""

from __future__ import annotations

from ._response import exponential_response
from .registry import Disease, DiseaseCategory, PsychConstraints, register


def _bn_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient, intervention=intervention, weeks=weeks,
        primary_biomarker="phq9", primary_scale_max=27.0,
        decay_per_week=0.075,
        intervention_match={
            "CBT": 1.30,  # CBT-E
            "IPT": 1.05, "DBT": 0.85, "ACT": 0.75, "MBCT": 0.65,
            "psychodynamic": 0.55, "PE": 0.45, "EMDR": 0.40,
        },
        secondary={"gad7": 0.45, "sds": 0.4, "whoqol_bref": -0.4},
    )


register(Disease(
    name="bulimia_nervosa",
    label="Bulimia Nervosa",
    icd10="F50.2",
    mesh="Bulimia Nervosa",
    category=DiseaseCategory.EATING,
    primary_biomarker="phq9",
    psych_constraints=PsychConstraints(
        expected_response_window_weeks=(16, 26),
        citations=(
            "Fairburn et al. 2009 Am J Psychiatry 166:311",
            "Hay et al. 2009 Cochrane CD000562",
        ),
    ),
    response_to_intervention=_bn_response,
    description="Recurrent binge-eating with compensatory behaviours.",
))


def _bed_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient, intervention=intervention, weeks=weeks,
        primary_biomarker="phq9", primary_scale_max=27.0,
        decay_per_week=0.085,
        intervention_match={
            "CBT": 1.25, "IPT": 1.05, "DBT": 0.95, "ACT": 0.85,
            "MBCT": 0.70, "psychodynamic": 0.55, "PE": 0.40, "EMDR": 0.40,
        },
        secondary={"gad7": 0.40, "sds": 0.4},
    )


register(Disease(
    name="binge_eating_disorder",
    label="Binge-Eating Disorder",
    icd10="F50.81",
    mesh="Binge-Eating Disorder",
    category=DiseaseCategory.EATING,
    primary_biomarker="phq9",
    psych_constraints=PsychConstraints(
        expected_response_window_weeks=(12, 20),
        citations=("Wilson et al. 2010 Arch Gen Psychiatry 67:94",),
    ),
    response_to_intervention=_bed_response,
    description="Recurrent episodes of binge eating without compensatory behaviour.",
))


def _an_response(patient, intervention, weeks):
    return exponential_response(
        patient=patient, intervention=intervention, weeks=weeks,
        primary_biomarker="phq9", primary_scale_max=27.0,
        decay_per_week=0.025,
        intervention_match={
            "CBT": 0.90, "IPT": 0.65, "DBT": 0.55, "ACT": 0.55,
            "MBCT": 0.50, "psychodynamic": 0.65, "PE": 0.30, "EMDR": 0.30,
        },
        secondary={"sds": 0.45, "whoqol_bref": -0.4},
    )


register(Disease(
    name="anorexia_nervosa",
    label="Anorexia Nervosa, restricting type",
    icd10="F50.01",
    mesh="Anorexia Nervosa",
    category=DiseaseCategory.EATING,
    primary_biomarker="phq9",
    psych_constraints=PsychConstraints(
        contraindicated_interventions=("PE",),
        expected_response_window_weeks=(40, 52),
        citations=("Zipfel et al. 2014 Lancet 383:127",),
    ),
    response_to_intervention=_an_response,
    description="Restrictive eating with significantly low body weight.",
))
