"""Fifteen built-in teaching cases covering the registered disorders."""

from __future__ import annotations

from ..interventions import (
    cbt_intervention,
    dbt_intervention,
    ipt_intervention,
    mbct_intervention,
    pe_intervention,
    psychodynamic_intervention,
)
from ..patients import (
    Anthropometrics,
    Demographics,
    Lifestyle,
    Patient,
    PsychometricBiomarkers,
)
from .case import ClinicalCase, LearningObjective


def _patient(
    *,
    age: int,
    sex: str,
    diseases: tuple,
    biomarkers: dict,
    pid: str,
) -> Patient:
    return Patient(
        patient_id=pid,
        demographics=Demographics(age_years=age, sex_at_birth=sex),
        anthropometrics=Anthropometrics(height_cm=170, weight_kg=72),
        biomarkers=PsychometricBiomarkers(**biomarkers),
        lifestyle=Lifestyle(),
        diseases=diseases,
    )


_LO_CASE = (
    LearningObjective("Formulate a working hypothesis given the vignette.", "analyse"),
    LearningObjective("Select an evidence-based first-line intervention.", "apply"),
    LearningObjective("Specify session frequency, duration and outcome targets.", "apply"),
    LearningObjective("Anticipate adherence/dropout risk factors.", "evaluate"),
    LearningObjective("Identify red-flag indications for referral.", "evaluate"),
)


def built_in_cases() -> list[ClinicalCase]:
    """Return the canonical 15 cases used in the tutorials and the Streamlit app."""
    cases: list[ClinicalCase] = []

    cases.append(ClinicalCase(
        case_id="C01",
        title="First-episode major depression in a 32-year-old engineer",
        vignette=(
            "A 32-year-old male software engineer presents with two months of low "
            "mood, anhedonia, fatigue, and difficulty concentrating after a recent "
            "break-up. Sleep is fragmented; appetite is reduced. He denies "
            "suicidal intent but reports passive death wishes."
        ),
        patient=_patient(age=32, sex="male", pid="case01__",
                         diseases=("major_depressive_disorder",),
                         biomarkers={"phq9": 17, "gad7": 11, "hamd17": 21,
                                     "working_alliance": 64, "sleep_efficiency_pct": 72,
                                     "sds": 17}),
        primary_diagnosis="major_depressive_disorder",
        differential_diagnoses=("persistent_depressive_disorder", "adjustment_disorder"),
        reference_solution=cbt_intervention(sessions_total=16),
        learning_objectives=_LO_CASE,
    ))

    cases.append(ClinicalCase(
        case_id="C02",
        title="Treatment-resistant recurrent depression",
        vignette=(
            "A 45-year-old woman with three prior depressive episodes presents in "
            "her fourth recurrence. Two adequate SSRI trials produced only partial "
            "response. She is motivated for psychotherapy."
        ),
        patient=_patient(age=45, sex="female", pid="case02__",
                         diseases=("recurrent_depressive_disorder",),
                         biomarkers={"phq9": 14, "madrs": 24, "working_alliance": 70,
                                     "sds": 15}),
        primary_diagnosis="recurrent_depressive_disorder",
        differential_diagnoses=("bipolar_disorder_ii",),
        reference_solution=mbct_intervention(),
        learning_objectives=_LO_CASE,
    ))

    cases.append(ClinicalCase(
        case_id="C03",
        title="Combat-related PTSD in a 38-year-old veteran",
        vignette=(
            "A 38-year-old male veteran with prior deployment reports nightmares, "
            "hyperarousal, avoidance of crowded places, and severe sleep "
            "disturbance over the past 18 months."
        ),
        patient=_patient(age=38, sex="male", pid="case03__",
                         diseases=("ptsd",),
                         biomarkers={"pcl5": 56, "phq9": 13, "gad7": 14,
                                     "working_alliance": 62, "sleep_efficiency_pct": 58,
                                     "sds": 22}),
        primary_diagnosis="ptsd",
        differential_diagnoses=("major_depressive_disorder", "acute_stress_disorder"),
        reference_solution=pe_intervention(),
        learning_objectives=_LO_CASE,
    ))

    cases.append(ClinicalCase(
        case_id="C04",
        title="Generalised anxiety with somatic features",
        vignette=(
            "A 28-year-old woman reports persistent worry across multiple domains "
            "for over a year, with muscle tension, irritability and fatigue. "
            "She would like to avoid medication."
        ),
        patient=_patient(age=28, sex="female", pid="case04__",
                         diseases=("generalized_anxiety_disorder",),
                         biomarkers={"gad7": 16, "phq9": 9, "working_alliance": 70,
                                     "sds": 13}),
        primary_diagnosis="generalized_anxiety_disorder",
        differential_diagnoses=("panic_disorder",),
        reference_solution=cbt_intervention(sessions_total=12),
        learning_objectives=_LO_CASE,
    ))

    cases.append(ClinicalCase(
        case_id="C05",
        title="Panic disorder with limited agoraphobia",
        vignette=(
            "A 35-year-old man describes recurrent unexpected panic attacks, fear of "
            "having a heart attack, and avoidance of underground transit."
        ),
        patient=_patient(age=35, sex="male", pid="case05__",
                         diseases=("panic_disorder",),
                         biomarkers={"gad7": 14, "phq9": 8, "working_alliance": 66,
                                     "sds": 12}),
        primary_diagnosis="panic_disorder",
        differential_diagnoses=("agoraphobia",),
        reference_solution=cbt_intervention(sessions_total=12),
        learning_objectives=_LO_CASE,
    ))

    cases.append(ClinicalCase(
        case_id="C06",
        title="Social anxiety disorder in a 22-year-old graduate student",
        vignette=(
            "A 22-year-old graduate student avoids classroom presentations and "
            "social gatherings due to overwhelming fear of negative evaluation."
        ),
        patient=_patient(age=22, sex="female", pid="case06__",
                         diseases=("social_anxiety_disorder",),
                         biomarkers={"gad7": 13, "phq9": 9, "working_alliance": 60,
                                     "sds": 14}),
        primary_diagnosis="social_anxiety_disorder",
        differential_diagnoses=("avoidant_personality_disorder",),
        reference_solution=cbt_intervention(sessions_total=14),
        learning_objectives=_LO_CASE,
    ))

    cases.append(ClinicalCase(
        case_id="C07",
        title="OCD with contamination fears",
        vignette=(
            "A 27-year-old man performs ≥4 hours of handwashing daily and avoids "
            "shaking hands. Insight is preserved."
        ),
        patient=_patient(age=27, sex="male", pid="case07__",
                         diseases=("ocd",),
                         biomarkers={"ybocs": 26, "phq9": 12, "gad7": 12,
                                     "working_alliance": 60, "sds": 18}),
        primary_diagnosis="ocd",
        differential_diagnoses=("body_dysmorphic_disorder",),
        reference_solution=cbt_intervention(sessions_total=20, name="ERP-augmented CBT — 20 sessions"),
        learning_objectives=_LO_CASE,
    ))

    cases.append(ClinicalCase(
        case_id="C08",
        title="Borderline personality disorder with self-injury",
        vignette=(
            "A 24-year-old woman presents with chronic emptiness, intense relationships, "
            "frequent self-harm and recurrent suicidal ideation."
        ),
        patient=_patient(age=24, sex="female", pid="case08__",
                         diseases=("borderline_personality_disorder",),
                         biomarkers={"phq9": 18, "gad7": 16, "working_alliance": 50,
                                     "sds": 22}),
        primary_diagnosis="borderline_personality_disorder",
        differential_diagnoses=("major_depressive_disorder", "bipolar_disorder_ii"),
        reference_solution=dbt_intervention(),
        learning_objectives=_LO_CASE,
    ))

    cases.append(ClinicalCase(
        case_id="C09",
        title="First-episode psychosis after recovery from acute phase",
        vignette=(
            "A 21-year-old man on risperidone, six months after a first psychotic "
            "episode, has residual positive symptoms (intermittent voices) and "
            "social withdrawal."
        ),
        patient=_patient(age=21, sex="male", pid="case09__",
                         diseases=("schizophrenia",),
                         biomarkers={"panss_total": 78, "phq9": 12, "working_alliance": 58,
                                     "sds": 22}),
        primary_diagnosis="schizophrenia",
        differential_diagnoses=("schizoaffective_disorder",),
        reference_solution=cbt_intervention(sessions_total=20, name="CBT-p — 20 sessions"),
        learning_objectives=_LO_CASE,
    ))

    cases.append(ClinicalCase(
        case_id="C10",
        title="Bulimia nervosa, purging type",
        vignette=(
            "A 19-year-old woman binges 4–5 times per week and self-induces vomiting; "
            "self-evaluation is heavily weight-driven."
        ),
        patient=_patient(age=19, sex="female", pid="case10__",
                         diseases=("bulimia_nervosa",),
                         biomarkers={"phq9": 14, "gad7": 12, "working_alliance": 64,
                                     "sds": 17}),
        primary_diagnosis="bulimia_nervosa",
        differential_diagnoses=("binge_eating_disorder",),
        reference_solution=cbt_intervention(sessions_total=20, name="CBT-E — 20 sessions"),
        learning_objectives=_LO_CASE,
    ))

    cases.append(ClinicalCase(
        case_id="C11",
        title="Insomnia disorder unresponsive to sleep hygiene advice",
        vignette=(
            "A 52-year-old man reports six months of difficulty initiating and "
            "maintaining sleep, with daytime fatigue and worsening mood."
        ),
        patient=_patient(age=52, sex="male", pid="case11__",
                         diseases=("insomnia_disorder",),
                         biomarkers={"sleep_efficiency_pct": 62, "phq9": 9, "gad7": 8,
                                     "working_alliance": 66, "sds": 11}),
        primary_diagnosis="insomnia_disorder",
        differential_diagnoses=("major_depressive_disorder",),
        reference_solution=cbt_intervention(sessions_total=8, name="CBT-I — 8 sessions"),
        learning_objectives=_LO_CASE,
    ))

    cases.append(ClinicalCase(
        case_id="C12",
        title="Adult ADHD with depressive overlay",
        vignette=(
            "A 33-year-old creative-industry professional reports lifelong "
            "inattention, executive-function difficulty and chronic underachievement, "
            "now compounded by low mood."
        ),
        patient=_patient(age=33, sex="male", pid="case12__",
                         diseases=("adhd",),
                         biomarkers={"sds": 18, "phq9": 11, "gad7": 9,
                                     "working_alliance": 60}),
        primary_diagnosis="adhd",
        differential_diagnoses=("major_depressive_disorder",),
        reference_solution=cbt_intervention(sessions_total=12, name="CBT for adult ADHD — 12 sessions"),
        learning_objectives=_LO_CASE,
    ))

    cases.append(ClinicalCase(
        case_id="C13",
        title="Alcohol use disorder following bereavement",
        vignette=(
            "A 47-year-old widower has been drinking 28 units per week for nine "
            "months following his wife's death; he wishes to cut down."
        ),
        patient=_patient(age=47, sex="male", pid="case13__",
                         diseases=("alcohol_use_disorder",),
                         biomarkers={"audit": 22, "phq9": 13, "working_alliance": 64,
                                     "sds": 14}),
        primary_diagnosis="alcohol_use_disorder",
        differential_diagnoses=("adjustment_disorder", "major_depressive_disorder"),
        reference_solution=cbt_intervention(sessions_total=12, name="MET/CBT — 12 sessions"),
        learning_objectives=_LO_CASE,
    ))

    cases.append(ClinicalCase(
        case_id="C14",
        title="Adjustment disorder after job loss",
        vignette=(
            "A 41-year-old woman has experienced low mood and anxiety since being "
            "made redundant six weeks ago. Symptoms are clinically significant but "
            "fall short of MDD criteria."
        ),
        patient=_patient(age=41, sex="female", pid="case14__",
                         diseases=("adjustment_disorder",),
                         biomarkers={"phq9": 9, "gad7": 11, "working_alliance": 70,
                                     "sds": 12}),
        primary_diagnosis="adjustment_disorder",
        differential_diagnoses=("major_depressive_disorder",),
        reference_solution=ipt_intervention(sessions_total=12),
        learning_objectives=_LO_CASE,
    ))

    cases.append(ClinicalCase(
        case_id="C15",
        title="Treatment of complicated grief in late life",
        vignette=(
            "A 71-year-old man, two years after his wife's death, presents with "
            "intense longing, intrusive memories, and avoidance of reminders."
        ),
        patient=_patient(age=71, sex="male", pid="case15__",
                         diseases=("major_depressive_disorder",),
                         biomarkers={"phq9": 16, "pcl5": 30, "working_alliance": 70,
                                     "sds": 15}),
        primary_diagnosis="major_depressive_disorder",
        differential_diagnoses=("ptsd", "adjustment_disorder"),
        reference_solution=psychodynamic_intervention(sessions_total=20),
        learning_objectives=_LO_CASE,
    ))

    return cases
