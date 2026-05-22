# synthmind

[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-97%20passing-brightgreen.svg)](tests)
[![Code style: ruff](https://img.shields.io/badge/lint-ruff-46aef7.svg)](https://github.com/astral-sh/ruff)

> **语言:** [English](README.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · **中文** · [日本語](README.ja.md)

![synthmind hero](assets/hero.png)

**synthmind** 是一个面向临床心理学研究与教学的 Python 库。 生成具有 DSM-5 风格诊断的临床真实合成患者，并模拟八种循证心理治疗方案（CBT、DBT、PE、EMDR、IPT、ACT、MBCT、短程心理动力学治疗）。

> **免责声明.** synthmind 是一款研究与教学工具。此处生成的患者 **并非真实病例**；所显示的数值 **不能作为临床建议**。患者诊疗请始终咨询具有合法资质的注册专业人员。

## 安装

```bash
pip install -e ".[viz,causal,app,dev]"
```

```bash
pip install -e ".[app]"
streamlit run app/streamlit_app.py
```

## 60 秒快速概览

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

## 引用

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

MIT — 详见 `LICENSE`。
