# 05 — Dönüm noktası RCT'lere karşı doğrulama

> **Languages / Diller / Idiomas:** [English](../../en/index.md) · **Türkçe** · [Español](../../es/index.md) · [Français](../../fr/index.md) · [Deutsch](../../de/index.md) · [Português](../../pt/index.md) · [Italiano](../../it/index.md) · [中文](../../zh/index.md) · [日本語](../../ja/index.md)

> _The narrative below summarises the canonical English tutorial; code
> blocks are intentionally kept in English so the public API is uniform
> across all translations._


`synthmind.validation` ships five validation routines that compare
simulated effects to the headline mean change reported in published
randomised trials.

| Function | Trial | Comparison |
| --- | --- | --- |
| `validate_star_d` | STAR\*D | mean HAMD-17 change under CBT |
| `validate_tads` | TADS-equivalent | PHQ-9 difference, CBT vs waitlist |
| `validate_calm` | CALM | GAD-7 difference, collaborative CBT vs usual care |
| `validate_catie` | CATIE-equivalent | PANSS difference, CBTp vs TAU |
| `validate_prospect` | PROSPECT | PHQ-9 difference, IPT vs usual care |

```python
from synthmind import (
    validate_calm,
    validate_catie,
    validate_prospect,
    validate_star_d,
    validate_tads,
)

for fn in (validate_star_d, validate_tads, validate_calm,
           validate_catie, validate_prospect):
    print(fn(n_patients=120, seed=42))
```

A `ValidationReport.passed` flag indicates whether the observed
effect fell inside the published tolerance band. Tolerances are
intentionally wide because the simulator is parametric and we only
require the *direction* and *order of magnitude* of effects.

> Reminder: passing these checks does not validate `synthmind` for
> clinical decision-making. The library remains a research and
> teaching tool.


