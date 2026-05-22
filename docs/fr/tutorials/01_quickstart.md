# 01 — Démarrage rapide

> **Languages / Diller / Idiomas:** [English](../../en/index.md) · [Türkçe](../../tr/index.md) · [Español](../../es/index.md) · **Français** · [Deutsch](../../de/index.md) · [Português](../../pt/index.md) · [Italiano](../../it/index.md) · [中文](../../zh/index.md) · [日本語](../../ja/index.md)

> _The narrative below summarises the canonical English tutorial; code
> blocks are intentionally kept in English so the public API is uniform
> across all translations._


This tutorial walks you through generating a synthetic cohort,
delivering a CBT protocol, and evaluating outcomes — all in under a
minute of compute time.

## Install

```bash
pip install -e ".[viz,causal,app]"
```

## Generate a cohort

```python
from synthmind import DistributionGenerator

gen = DistributionGenerator(
    primary_diagnosis="major_depressive_disorder", seed=42,
)
cohort = gen.sample(50)
print(cohort[0].summary())
```

## Deliver an intervention

```python
from synthmind import (
    Simulator,
    SymptomTrajectoryEngine,
    WeibullDropout,
    cbt_intervention,
)

sim = Simulator(
    adherence=WeibullDropout(),
    engine=SymptomTrajectoryEngine(),
    seed=7,
)
plan = cbt_intervention()  # 16-session CBT
result = sim.run(cohort[0], plan, duration_weeks=12)
print(result.final_biomarkers["phq9"])
```

## Score the change

```python
from synthmind import evaluate_simulation, format_evaluation_report

summary = evaluate_simulation(result, primary_biomarker="phq9")
print(format_evaluation_report(summary))
```

The Jacobson-Truax classification will be one of *recovered*,
*improved*, *unchanged* or *deteriorated*.

## Where to next?

- [Tutorial 02 — running an RCT](./02_rct.md)
- [Tutorial 03 — causal inference](./03_causal.md)


