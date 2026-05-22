# synthmind

[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-97%20passing-brightgreen.svg)](tests)
[![Code style: ruff](https://img.shields.io/badge/lint-ruff-46aef7.svg)](https://github.com/astral-sh/ruff)

> **Sprachen:** [English](README.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [Français](README.fr.md) · **Deutsch** · [Português](README.pt.md) · [Italiano](README.it.md) · [中文](README.zh.md) · [日本語](README.ja.md)

![synthmind hero](assets/hero.png)

**synthmind** ist eine Python-Bibliothek für Forschung und Lehre in der klinischen Psychologie. Sie erzeugt klinisch realistische synthetische Patienten mit DSM-5-Diagnosen und simuliert acht evidenzbasierte Psychotherapieprotokolle (KVT, DBT, PE, EMDR, IPT, ACT, MBCT, Kurzzeit-psychodynamisch).

> **Hinweis.** synthmind ist ein Forschungs- und Lehrwerkzeug. Die erzeugten Patienten sind **nicht real**; die angezeigten Zahlen **dürfen nicht als klinische Empfehlung verwendet werden**. Wenden Sie sich für die Patientenversorgung stets an eine qualifizierte Fachperson.

## Installation

```bash
pip install -e ".[viz,causal,app,dev]"
```

```bash
pip install -e ".[app]"
streamlit run app/streamlit_app.py
```

## 60-Sekunden-Tour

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

## Zitation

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

MIT — siehe `LICENSE`.
