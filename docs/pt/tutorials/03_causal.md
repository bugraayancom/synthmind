# 03 — Inferência causal

> **Languages / Diller / Idiomas:** [English](../../en/index.md) · [Türkçe](../../tr/index.md) · [Español](../../es/index.md) · [Français](../../fr/index.md) · [Deutsch](../../de/index.md) · **Português** · [Italiano](../../it/index.md) · [中文](../../zh/index.md) · [日本語](../../ja/index.md)

> _The narrative below summarises the canonical English tutorial; code
> blocks are intentionally kept in English so the public API is uniform
> across all translations._


`synthmind` provides counterfactual simulation, average and
conditional treatment-effect estimators, and a sensitivity-analysis
helper.

## Counterfactual simulation

```python
from synthmind import (
    DistributionGenerator,
    cbt_intervention,
    counterfactual_run,
    ipt_intervention,
)

patient = DistributionGenerator(seed=42).sample(1)[0]
ite = counterfactual_run(
    patient, cbt_intervention(), ipt_intervention(),
    duration_weeks=12, seed=3,
)
print(ite.contrasts["phq9"])
```

## Average treatment effect

```python
from synthmind import ATEEstimator, ParallelTrial

trial_result = ...  # see tutorial 02
ate = ATEEstimator(biomarker="phq9")
print("naive ", ate.naive(trial_result))
print("IPTW  ", ate.iptw(trial_result))
print("g-form", ate.g_formula(trial_result))
```

## Conditional ATE by subgroup

```python
from synthmind import cate_by_subgroup

df = trial_result.outcomes.copy()
df["bucket"] = (df["baseline_phq9"] >= 14).astype(int).astype(str)
trial_result.outcomes = df
print(cate_by_subgroup(trial_result, "bucket"))
```

## Sensitivity to unmeasured confounding

```python
from synthmind import ConfoundingExperiment

exp = ConfoundingExperiment(risk_ratio=1.8)
print("E-value:", exp.e_value())
for row in exp.sweep([1.5, 2.0, 3.0]):
    print(row)
```

## Declaring a causal DAG

```python
from synthmind import CausalDAG

dag = CausalDAG.example_psychotherapy()
print(dag.topological_order())
```


