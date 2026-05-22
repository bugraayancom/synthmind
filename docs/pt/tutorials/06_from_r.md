# 06 — Chamando synthmind a partir do R

> **Languages / Diller / Idiomas:** [English](../../en/index.md) · [Türkçe](../../tr/index.md) · [Español](../../es/index.md) · [Français](../../fr/index.md) · [Deutsch](../../de/index.md) · **Português** · [Italiano](../../it/index.md) · [中文](../../zh/index.md) · [日本語](../../ja/index.md)

> _The narrative below summarises the canonical English tutorial; code
> blocks are intentionally kept in English so the public API is uniform
> across all translations._


You can use `synthmind` from R via the [`reticulate`](https://rstudio.github.io/reticulate/)
package. This is convenient for clinicians who teach in R-based
biostatistics courses.

## Install

```bash
pip install synthmind
```

```r
install.packages("reticulate")
```

## Bind the Python module

```r
library(reticulate)
sm <- import("synthmind")
```

## Build a cohort and run a trial

```r
gen <- sm$DistributionGenerator(
  primary_diagnosis = "major_depressive_disorder", seed = 42L
)
cohort <- gen$sample(100L)

active   <- sm$cbt_intervention()
waitlist <- sm$cbt_intervention(
  sessions_total = 4L, session_minutes = 20L,
  sessions_per_week = 0.25, homework_minutes_per_week = 0,
  expected_adherence = 0.95, name = "Waitlist (sham)"
)

trial <- sm$ParallelTrial(
  cohort = cohort,
  arms = list(waitlist = waitlist, active = active),
  simulator = sm$Simulator(
    adherence = sm$WeibullDropout(),
    engine    = sm$SymptomTrajectoryEngine()
  ),
  duration_weeks = 12L,
  primary_biomarker = "phq9"
)
result <- trial$run(seed = 7L)

itt <- result$intention_to_treat()
print(itt)
```

The returned `outcomes` field is a `pandas.DataFrame`; convert it to
an R `data.frame` with `py_to_r(result$outcomes)`.

## Visualising in ggplot2

```r
df <- py_to_r(result$outcomes)
library(ggplot2)
ggplot(df, aes(arm, change_phq9)) +
  geom_boxplot(fill = "#0EA5E9", alpha = 0.4) +
  theme_minimal()
```


