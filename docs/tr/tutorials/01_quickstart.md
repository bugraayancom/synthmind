# 01 — Hızlı başlangıç

Bu eğitsel kılavuz sentetik bir kohort üretmenize, BDT protokolü
uygulamanıza ve sonuçları değerlendirmenize rehberlik eder — tüm bunları
bir dakikadan kısa hesaplama süresinde.

## Kurulum

```bash
pip install -e ".[viz,causal,app]"
```

## Bir kohort üretin

```python
from synthmind import DistributionGenerator

gen = DistributionGenerator(
    primary_diagnosis="major_depressive_disorder", seed=42,
)
cohort = gen.sample(50)
print(cohort[0].summary())
```

## Bir müdahale uygulayın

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
plan = cbt_intervention()
result = sim.run(cohort[0], plan, duration_weeks=12)
print(result.final_biomarkers["phq9"])
```

## Değişimi puanlayın

```python
from synthmind import evaluate_simulation, format_evaluation_report

summary = evaluate_simulation(result, primary_biomarker="phq9")
print(format_evaluation_report(summary))
```

Jacobson-Truax sınıflandırması *iyileşti*, *düzeldi*, *değişmedi*
veya *kötüleşti* kategorilerinden biri olacaktır.
