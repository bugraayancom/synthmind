# synthmind

[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-97%20passing-brightgreen.svg)](tests)
[![Code style: ruff](https://img.shields.io/badge/lint-ruff-46aef7.svg)](https://github.com/astral-sh/ruff)

> **Langues:** [English](README.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [中文](README.zh.md) · [日本語](README.ja.md)

![synthmind hero](assets/hero.png)

**synthmind** est une bibliothèque Python pour la recherche et l'enseignement en psychologie clinique. Elle génère des patients synthétiques cliniquement réalistes avec des troubles de type DSM-5 et simule huit protocoles psychothérapeutiques (TCC, TCD, PE, EMDR, IPT, ACT, MBCT, psychodynamique brève).

> **Avertissement.** synthmind est un outil de recherche et d'enseignement. Les patients générés **ne sont pas réels** ; les chiffres affichés **ne peuvent pas servir de recommandations cliniques**. Consultez toujours un spécialiste agréé pour la prise en charge des patients.

## Installation

```bash
pip install -e ".[viz,causal,app,dev]"
```

```bash
pip install -e ".[app]"
streamlit run app/streamlit_app.py
```

## Tour en 60 secondes

```python
import synthmind as sm

cohort = sm.DistributionGenerator(
    primary_diagnosis="major_depressive_disorder", seed=42,
).sample(80)

trial = sm.ParallelTrial(
    cohort=cohort,
    arms={
        "waitlist": sm.cbt_intervention(
            sessions_total=4, sessions_per_week=0.25,
            homework_minutes_per_week=0,
            expected_adherence=0.95, name="Waitlist (sham)",
        ),
        "active": sm.cbt_intervention(),
    },
    simulator=sm.Simulator(
        adherence=sm.WeibullDropout(),
        engine=sm.SymptomTrajectoryEngine(),
    ),
    duration_weeks=12,
    primary_biomarker="phq9",
)
result = trial.run(seed=7)
print(result.intention_to_treat())
```


![Mean PHQ-9 trajectory](assets/rct_trajectory.png)

## Citation

```bibtex
@software{ayan2026synthmind,
  author  = {Ayan, Buğra},
  title   = {synthmind: synthetic patients and psychotherapy
             simulation for clinical psychology},
  version = {0.1.0},
  year    = {2026},
  url     = {https://github.com/bugraayancom/synthmind},
}
```


## License

MIT — voir `LICENSE`.
