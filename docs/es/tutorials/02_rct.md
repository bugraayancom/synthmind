# 02 — Ejecución de un ECA

> **Languages / Diller / Idiomas:** [English](../../en/index.md) · [Türkçe](../../tr/index.md) · **Español** · [Français](../../fr/index.md) · [Deutsch](../../de/index.md) · [Português](../../pt/index.md) · [Italiano](../../it/index.md) · [中文](../../zh/index.md) · [日本語](../../ja/index.md)

> _The narrative below summarises the canonical English tutorial; code
> blocks are intentionally kept in English so the public API is uniform
> across all translations._


This tutorial sets up a two-arm parallel RCT (CBT vs waitlist) on a
cohort of 200 synthetic patients with major depressive disorder.

## Build the cohort

```python
from synthmind import DistributionGenerator

cohort = DistributionGenerator(
    primary_diagnosis="major_depressive_disorder", seed=42,
).sample(200)
```

## Define the arms

```python
from synthmind import cbt_intervention

active = cbt_intervention()
waitlist = cbt_intervention(
    sessions_total=4,
    session_minutes=20,
    sessions_per_week=0.25,
    homework_minutes_per_week=0.0,
    expected_adherence=0.95,
    name="Waitlist (sham)",
)
```

## Run the trial

```python
from synthmind import (
    ParallelTrial,
    Simulator,
    SymptomTrajectoryEngine,
    WeibullDropout,
)

trial = ParallelTrial(
    cohort=cohort,
    arms={"waitlist": waitlist, "active": active},
    simulator=Simulator(
        adherence=WeibullDropout(),
        engine=SymptomTrajectoryEngine(),
    ),
    duration_weeks=12,
    primary_biomarker="phq9",
)
result = trial.run(seed=7)
```

## Analyse

```python
print(result.intention_to_treat())  # ANCOVA
print(result.per_protocol(threshold=0.7))
print(result.as_treated())
print(result.consort_diagram())
```

You will typically observe a 5–7-point PHQ-9 advantage for the active
arm (Cohen's *d* ≈ 0.8), consistent with Cuijpers et al. 2020.


