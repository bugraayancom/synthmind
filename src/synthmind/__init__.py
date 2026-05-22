"""synthmind — Synthetic patients & psychotherapy-protocol simulation.

This is the top-level package re-exporting the public API.
For more information, see the README and documentation.
"""

from __future__ import annotations

__version__ = "0.1.0"
__author__ = "Buğra Ayan"

# ---- Patients ---------------------------------------------------------
# ---- Behavior ---------------------------------------------------------
from .behavior import (
    BehaviorModel,
    ConstantAdherence,
    DecayingAdherence,
    PerceivedBurdenAdherence,
    StochasticSkipAdherence,
    WeibullDropout,
)

# ---- Causal -----------------------------------------------------------
from .causal import (
    ITE,
    ATEEstimator,
    CausalDAG,
    ConfoundingExperiment,
    cate_by_subgroup,
    counterfactual_run,
)

# ---- Diseases ---------------------------------------------------------
from .diseases import (
    Disease,
    DiseaseCategory,
    PsychConstraints,
    all_diseases,
    by_category,
    get_disease,
    register,
)

# ---- Education / Validation / Evaluation ------------------------------
from .education import (
    ClinicalCase,
    LearningObjective,
    OSCEResult,
    OSCERubricItem,
    OSCEStation,
    built_in_cases,
)
from .evaluation import evaluate_simulation, format_evaluation_report

# ---- Generators -------------------------------------------------------
from .generators import (
    CohortSpec,
    CohortSpecGenerator,
    CopulaGenerator,
    DistributionGenerator,
    Generator,
    MarkovGenerator,
    RandomGenerator,
)

# ---- Indices / Stats / Noise -----------------------------------------
from .indices import (
    clinically_significant_change,
    cohen_d,
    hedges_g,
    reliable_change_index,
    remission,
    response_50pct,
)

# ---- Interactions -----------------------------------------------------
from .interactions import (
    Interaction,
    InteractionDirection,
    all_interactions,
    get_interaction,
)

# ---- Interventions ----------------------------------------------------
from .interventions import (
    InterventionPlan,
    act_intervention,
    cbt_intervention,
    dbt_intervention,
    emdr_intervention,
    ipt_intervention,
    mbct_intervention,
    pe_intervention,
    preset_factory,
    preset_names,
    psychodynamic_intervention,
)
from .noise import (
    MeasurementError,
    inject_mar,
    inject_mcar,
    inject_mnar,
)
from .patients import (
    Anthropometrics,
    Demographics,
    Lifestyle,
    Medication,
    Patient,
    PsychometricBiomarkers,
)

# ---- Psychometrics ----------------------------------------------------
from .psychometrics import (
    Instrument,
    all_instruments,
    by_construct,
    get_instrument,
)

# ---- Simulation -------------------------------------------------------
from .simulation import (
    SimpleSimulator,
    SimulationResult,
    Simulator,
    SymptomTrajectoryEngine,
    TimePoint,
)
from .stats import (
    ancova_two_arm,
    benjamini_hochberg,
    bootstrap_ci,
    permutation_test,
    power_two_sample,
    sample_size_for_power,
)

# ---- Trials -----------------------------------------------------------
from .trials import (
    CrossoverTrial,
    FactorialTrial,
    ParallelTrial,
    TrialResult,
)
from .validation import (
    ValidationReport,
    validate_calm,
    validate_catie,
    validate_prospect,
    validate_star_d,
    validate_tads,
)

__all__ = [
    # version
    "__version__",
    "__author__",
    # patients
    "Anthropometrics",
    "Demographics",
    "Lifestyle",
    "Medication",
    "Patient",
    "PsychometricBiomarkers",
    # diseases
    "Disease",
    "DiseaseCategory",
    "PsychConstraints",
    "all_diseases",
    "by_category",
    "get_disease",
    "register",
    # psychometrics
    "Instrument",
    "all_instruments",
    "by_construct",
    "get_instrument",
    # interactions
    "Interaction",
    "InteractionDirection",
    "all_interactions",
    "get_interaction",
    # interventions
    "InterventionPlan",
    "act_intervention",
    "cbt_intervention",
    "dbt_intervention",
    "emdr_intervention",
    "ipt_intervention",
    "mbct_intervention",
    "pe_intervention",
    "preset_factory",
    "preset_names",
    "psychodynamic_intervention",
    # simulation
    "SimpleSimulator",
    "SimulationResult",
    "Simulator",
    "SymptomTrajectoryEngine",
    "TimePoint",
    # generators
    "CohortSpec",
    "CohortSpecGenerator",
    "CopulaGenerator",
    "DistributionGenerator",
    "Generator",
    "MarkovGenerator",
    "RandomGenerator",
    # behavior
    "BehaviorModel",
    "ConstantAdherence",
    "DecayingAdherence",
    "PerceivedBurdenAdherence",
    "StochasticSkipAdherence",
    "WeibullDropout",
    # trials
    "CrossoverTrial",
    "FactorialTrial",
    "ParallelTrial",
    "TrialResult",
    # causal
    "ATEEstimator",
    "CausalDAG",
    "ConfoundingExperiment",
    "ITE",
    "cate_by_subgroup",
    "counterfactual_run",
    # indices / stats / noise
    "ancova_two_arm",
    "benjamini_hochberg",
    "bootstrap_ci",
    "clinically_significant_change",
    "cohen_d",
    "hedges_g",
    "permutation_test",
    "power_two_sample",
    "reliable_change_index",
    "remission",
    "response_50pct",
    "sample_size_for_power",
    "MeasurementError",
    "inject_mar",
    "inject_mcar",
    "inject_mnar",
    # education / validation / evaluation
    "ClinicalCase",
    "LearningObjective",
    "OSCEResult",
    "OSCERubricItem",
    "OSCEStation",
    "ValidationReport",
    "built_in_cases",
    "evaluate_simulation",
    "format_evaluation_report",
    "validate_calm",
    "validate_catie",
    "validate_prospect",
    "validate_star_d",
    "validate_tads",
]
