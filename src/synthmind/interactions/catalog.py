"""Catalogued interactions (≥12 entries with citations)."""

from __future__ import annotations

from .registry import Interaction, InteractionDirection, register_interaction

register_interaction(Interaction(
    key="ssri_sexual_dysfunction",
    source="ssri", target="sexual_dysfunction_rate",
    direction=InteractionDirection.INCREASE, magnitude=0.30,
    description="SSRIs increase the rate of sexual side-effects, dose-dependent.",
    citation="Serretti & Chiesa (2009) J Clin Psychopharmacol 29:259",
))

register_interaction(Interaction(
    key="ssri_suicidality_youth",
    source="ssri", target="suicidality_event_rate",
    direction=InteractionDirection.INCREASE, magnitude=0.40,
    description=(
        "Black-box warning: small absolute increase in suicidal ideation "
        "in adolescents and young adults during the first weeks of SSRI."
    ),
    citation="Hammad et al. (2006) Arch Gen Psychiatry 63:332",
))

register_interaction(Interaction(
    key="benzodiazepine_cognitive_impairment",
    source="benzodiazepine", target="cognitive_processing_speed",
    direction=InteractionDirection.DECREASE, magnitude=0.15,
    description="Benzodiazepines impair episodic memory and processing speed.",
    citation="Barker et al. (2004) Arch Clin Neuropsychol 19:437",
))

register_interaction(Interaction(
    key="benzodiazepine_blunts_exposure",
    source="benzodiazepine", target="pcl5", modality="PE",
    direction=InteractionDirection.INCREASE, magnitude=0.20,
    description=(
        "Benzodiazepines can blunt fear extinction, attenuating exposure-"
        "based therapy gains."
    ),
    citation="Rosen et al. (2013) Am J Psychiatry 170:1201",
))

register_interaction(Interaction(
    key="alliance_outcome_moderator",
    source="working_alliance", target="primary_outcome",
    direction=InteractionDirection.DECREASE, magnitude=0.075,
    description=(
        "Working alliance accounts for ~7.5% of variance in psychotherapy "
        "outcome (meta-analysis)."
    ),
    citation="Flückiger et al. (2018) Psychotherapy 55:316",
))

register_interaction(Interaction(
    key="homework_compliance_outcome",
    source="homework_compliance", target="primary_outcome", modality="CBT",
    direction=InteractionDirection.DECREASE, magnitude=0.20,
    description="Homework completion enhances CBT outcomes.",
    citation="Kazantzis et al. (2016) Cogn Ther Res 40:755",
))

register_interaction(Interaction(
    key="ptsd_comorbid_attenuates_cbt",
    source="comorbid_ptsd", target="primary_outcome", modality="CBT",
    direction=InteractionDirection.INCREASE, magnitude=0.20,
    description="Comorbid PTSD attenuates CBT response in depression and GAD.",
    citation="Green et al. (2014) Compr Psychiatry 55:1051",
))

register_interaction(Interaction(
    key="trauma_history_increases_dropout",
    source="trauma_history", target="dropout_hazard",
    direction=InteractionDirection.INCREASE, magnitude=0.30,
    description="Childhood adversity is associated with higher dropout rates.",
    citation="Nanni et al. (2012) Am J Psychiatry 169:141",
))

register_interaction(Interaction(
    key="therapist_experience_outcome",
    source="therapist_experience_years", target="primary_outcome",
    direction=InteractionDirection.DECREASE, magnitude=0.05,
    description="More-experienced therapists yield modestly better outcomes.",
    citation="Goldberg et al. (2016) J Couns Psychol 63:1",
))

register_interaction(Interaction(
    key="antipsychotic_metabolic",
    source="second_gen_antipsychotic", target="metabolic_syndrome_rate",
    direction=InteractionDirection.INCREASE, magnitude=0.40,
    description="Second-generation antipsychotics cause weight gain and dyslipidaemia.",
    citation="De Hert et al. (2011) Nat Rev Endocrinol 7:683",
))

register_interaction(Interaction(
    key="lithium_renal",
    source="lithium", target="renal_function",
    direction=InteractionDirection.DECREASE, magnitude=0.10,
    description="Long-term lithium can reduce eGFR by ~10–20% over years.",
    citation="McKnight et al. (2012) Lancet 379:721",
))

register_interaction(Interaction(
    key="mindfulness_relapse_protective",
    source="mindfulness_practice", target="relapse_rate", modality="MBCT",
    direction=InteractionDirection.DECREASE, magnitude=0.45,
    description="MBCT reduces depression relapse for patients with ≥3 prior episodes.",
    citation="Kuyken et al. (2016) JAMA Psychiatry 73:565",
))

register_interaction(Interaction(
    key="comorbid_substance_retention",
    source="comorbid_substance_use", target="retention_rate",
    direction=InteractionDirection.DECREASE, magnitude=0.25,
    description="Active substance use lowers retention in psychotherapy.",
    citation="Barbosa-Leiker et al. (2013) Addiction 108:1397",
))
