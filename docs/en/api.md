# API reference

This page summarises the public API. All names are re-exported from
the top-level `synthmind` namespace.

## Patients

| Symbol | Purpose |
| --- | --- |
| `Patient` | Aggregate frozen-dataclass record |
| `Demographics` | Age, sex, education, marital status |
| `Anthropometrics` | Height, weight, BMI |
| `Lifestyle` | Smoking, alcohol, sleep, activity |
| `PsychometricBiomarkers` | PHQ-9, GAD-7, HAMD-17, MADRS, BDI-II, PCL-5, Y-BOCS, PANSS, etc. |
| `Medication` | Drug, dose, indication |

## Diseases

| Symbol | Purpose |
| --- | --- |
| `Disease` | Single registered disorder |
| `DiseaseCategory` | DSM-5–style category |
| `PsychConstraints` | Contraindications, response window, alliance threshold |
| `register(disease)` | Register a new disease |
| `get_disease(name)` | Lookup |
| `all_diseases()` | List the registry |
| `by_category(category)` | Filter |

## Psychometrics

| Symbol | Purpose |
| --- | --- |
| `Instrument` | Catalogued psychometric instrument |
| `get_instrument(key)` | Lookup |
| `all_instruments()` | List |
| `by_construct(construct)` | Filter |

## Interactions

| Symbol | Purpose |
| --- | --- |
| `Interaction` | Drug–biomarker / process–outcome relationship |
| `InteractionDirection` | Increase / decrease / bidirectional |
| `get_interaction(key)` | Lookup |
| `all_interactions()` | List |

## Interventions

Eight presets:

| Symbol | Modality | Default sessions |
| --- | --- | --- |
| `cbt_intervention` | CBT | 16 |
| `dbt_intervention` | DBT | 48 |
| `pe_intervention` | PE | 12 |
| `emdr_intervention` | EMDR | 10 |
| `ipt_intervention` | IPT | 16 |
| `act_intervention` | ACT | 12 |
| `mbct_intervention` | MBCT | 8 |
| `psychodynamic_intervention` | psychodynamic | 25 |

## Simulation

| Symbol | Purpose |
| --- | --- |
| `Simulator` | Generic simulator |
| `SimpleSimulator` | Alias of `Simulator` |
| `SymptomTrajectoryEngine` | Domain-specific exponential decay engine |
| `SimulationResult` | Per-patient output |
| `TimePoint` | One sampled record |

## Generators

`RandomGenerator`, `DistributionGenerator`, `CopulaGenerator`,
`CohortSpecGenerator`, `MarkovGenerator`, plus the declarative
`CohortSpec`.

## Behaviour models

`ConstantAdherence`, `DecayingAdherence`, `StochasticSkipAdherence`,
`PerceivedBurdenAdherence`, `WeibullDropout`.

## Trials

`ParallelTrial`, `CrossoverTrial`, `FactorialTrial`. All return a
`TrialResult` with `intention_to_treat`, `per_protocol`, `as_treated`,
`adherence_summary`, `consort_diagram`.

## Causal

`counterfactual_run`, `ITE`, `ATEEstimator` (with `naive`, `iptw`,
`g_formula`), `cate_by_subgroup`, `ConfoundingExperiment`, `CausalDAG`.

## Indices

`reliable_change_index`, `clinically_significant_change`,
`response_50pct`, `remission`, `cohen_d`, `hedges_g`.

## Stats

`power_two_sample`, `sample_size_for_power`, `bootstrap_ci`,
`permutation_test`, `benjamini_hochberg`, `ancova_two_arm`.

## Noise

`MeasurementError`, `inject_mcar`, `inject_mar`, `inject_mnar`.

## Education

`ClinicalCase`, `LearningObjective`, `OSCEStation`, `OSCERubricItem`,
`OSCEResult`, `built_in_cases()`.

## Validation

`ValidationReport`, `validate_star_d`, `validate_tads`, `validate_calm`,
`validate_catie`, `validate_prospect`.

## Evaluation

`evaluate_simulation`, `format_evaluation_report`.
