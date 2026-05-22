# synthmind

[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-97%20passing-brightgreen.svg)](tests)
[![Code style: ruff](https://img.shields.io/badge/lint-ruff-46aef7.svg)](https://github.com/astral-sh/ruff)
[![Built with synthdiet blueprint](https://img.shields.io/badge/blueprint-synthdiet-0EA5E9.svg)](https://github.com/bugraayancom/synthdiet)

> **Diller:**
> [English](README.md) ·
> **Türkçe** ·
> [Español](README.es.md) ·
> [Français](README.fr.md) ·
> [Deutsch](README.de.md) ·
> [Português](README.pt.md) ·
> [Italiano](README.it.md) ·
> [中文](README.zh.md) ·
> [日本語](README.ja.md)

![synthmind hero](assets/hero.png)

**synthmind**, klinik psikoloji araştırması ve eğitimi için bir Python
kütüphanesidir. DSM-5 tarzı ruh sağlığı tanılarına sahip klinik açıdan
gerçekçi sentetik hastalar üretir ve sekiz kanıta dayalı psikoterapi
protokolünü (BDT, DDT, PE, EMDR, KPT, KKT, MBCT ve kısa süreli
psikodinamik terapi) simüle eder. Bu temellerin üzerine RCT motorları,
nedensel çıkarım araçları, OSCE tarzı vakalar, beş dönüm noktası RCT'ye
karşı doğrulama ve bir Streamlit arayüzü inşa edilmiştir.

> **Yasal uyarı.** synthmind bir araştırma ve öğretim aracıdır. Bu
> arayüzde üretilen hastalar **gerçek değildir**; gösterilen sayılar
> **klinik öneri olarak kullanılamaz**. Hasta bakımı için her zaman
> yetkili kayıtlı bir uzmana danışın.

## Yazar

**Buğra Ayan** — Ankara, Türkiye · [bugraayan.com](https://bugraayan.com)

## Özellikler

* On DSM-5 kategorisinde **27 ruh sağlığı tanısı**, yayınlanmış
  meta-analizlere kalibre edilmiş parametrik yanıt eğrileriyle.
* **31 psikometrik enstrüman** (PHQ-9, GAD-7, HAMD-17, MADRS, BDI-II,
  PCL-5, CAPS-5, Y-BOCS, PANSS, CGI, WHOQoL-BREF, SDS, WAI-SR, AUDIT,
  DAST-10, ISI, PSQI, WHO-5, ORS, IIP-32 ve daha fazlası) — şiddet
  kesim noktaları ve güvenilir değişim değerleriyle.
* **Sekiz kanıta dayalı psikoterapi preseti** birlikte tek tip
  `InterventionPlan` arayüzünü paylaşır.
* **İki simülasyon motoru** — genel `Simulator` ve alana özgü
  `SymptomTrajectoryEngine` (üstel azalım + ittifak modülatörü +
  doz tepkisi).
* **Beş üreteç** (`Random`, `Distribution`, `Copula`, `CohortSpec`,
  `Markov`).
* **Beş davranış modeli** (sabit, azalan, stokastik atla,
  algılanan-yük, Weibull bırakma).
* **Üç RCT motoru** (paralel, çapraz, faktöriyel) — ITT/PP/AT ve
  başlangıç-uyumlu değişimde ANCOVA.
* **Nedensel çıkarım kiti** — karşı-olgusal simülasyon, naive + IPTW
  + g-formül ATE tahmincileri, koşullu ATE, E-değer hassasiyet
  taraması ve elle yazılmış `CausalDAG`.
* **Güvenilir değişim ve klinik anlamlı değişim indeksleri**
  (Jacobson-Truax), Cohen *d*, Hedges *g*, yanıt ve remisyon yardımcıları.
* **İstatistiksel yardımcılar** — güç, örneklem büyüklüğü, bootstrap
  CI, permütasyon, Benjamini-Hochberg, ANCOVA.
* **Ölçüm hatası ve eksik veri enjeksiyonu** (CV%, MCAR, MAR, MNAR).
* **15 OSCE tarzı eğitsel vaka**, ağırlıklı rubrikli not verici ile.
* **Beş dönüm noktası RCT'ye karşı doğrulama** (STAR\*D, TADS muadili,
  CALM, CATIE muadili, PROSPECT muadili).
* **Streamlit web uygulaması** — clinical-clean tema, Plotly trajektör
  animasyonları ve özel CONSORT diyagramı.
* **Dokümantasyon dokuz dilde** (en, tr, es, fr, de, pt, it, zh, ja).

## Kurulum

```bash
pip install -e ".[viz,causal,app,dev]"
```

Streamlit uygulaması için sadece `app` ek paketi gerekir:

```bash
pip install -e ".[app]"
streamlit run app/streamlit_app.py
```

## 60-saniye turu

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
print(result.consort_diagram())
```

![Ortalama PHQ-9 trajektörü](assets/rct_trajectory.png)

## Proje yapısı

İngilizce README'deki tablonun aynısı; modüller İngilizce isimleriyle korunur.

## Atıf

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

## Lisans

MIT — bkz. `LICENSE`.
