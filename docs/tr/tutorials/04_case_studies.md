# 04 — Vaka çalışmaları ve OSCE

> **Languages / Diller / Idiomas:** [English](../../en/index.md) · **Türkçe** · [Español](../../es/index.md) · [Français](../../fr/index.md) · [Deutsch](../../de/index.md) · [Português](../../pt/index.md) · [Italiano](../../it/index.md) · [中文](../../zh/index.md) · [日本語](../../ja/index.md)

> _The narrative below summarises the canonical English tutorial; code
> blocks are intentionally kept in English so the public API is uniform
> across all translations._


`synthmind.education` ships fifteen teaching cases plus an OSCE-style
grader.

## Browse the catalogue

```python
from synthmind import built_in_cases

for case in built_in_cases():
    print(case.case_id, case.title)
```

## Render one case as Markdown

```python
case = built_in_cases()[0]
print(case.as_markdown())
```

## Grade a candidate plan

```python
from synthmind import OSCEStation, cbt_intervention, dbt_intervention

station = OSCEStation(case=case)

correct = station.grade(cbt_intervention())
print(correct.passed, correct.weighted_total)

questionable = station.grade(dbt_intervention())
print(questionable.passed, questionable.rationale)
```

The grader uses a weighted rubric covering modality match, intensity,
homework demands, target overlap with the reference, and safety
(contraindication) considerations.


