# synthmind — English documentation

> **Languages:** **English** ·
> [Türkçe](../tr/index.md) ·
> [Español](../es/index.md) ·
> [Français](../fr/index.md) ·
> [Deutsch](../de/index.md) ·
> [Português](../pt/index.md) ·
> [Italiano](../it/index.md) ·
> [中文](../zh/index.md) ·
> [日本語](../ja/index.md)

`synthmind` is a Python library for clinical-psychology research and
teaching. It generates clinically realistic synthetic patients with
DSM-5–style mental-health conditions and simulates eight evidence-based
psychotherapy protocols (CBT, DBT, PE, EMDR, IPT, ACT, MBCT and
short-term psychodynamic therapy). On top of those primitives it
provides RCT engines (parallel, crossover, factorial), causal-inference
tools, change indices (RCI, Jacobson-Truax), OSCE-style teaching cases,
validation against landmark trials, and a Streamlit web interface.

## Table of contents

- [API reference](./api.md)
- Tutorials
  - [01 — Quickstart](./tutorials/01_quickstart.md)
  - [02 — Running an RCT](./tutorials/02_rct.md)
  - [03 — Causal inference](./tutorials/03_causal.md)
  - [04 — Case studies and OSCE](./tutorials/04_case_studies.md)
  - [05 — Validation against landmark trials](./tutorials/05_validation.md)
  - [06 — Calling synthmind from R](./tutorials/06_from_r.md)

## Citation

If you use `synthmind` in academic work, cite it via `CITATION.cff`
or:

> Ayan, B. (2026). *synthmind: synthetic patients and psychotherapy
> simulation for clinical psychology* (version 0.1.0).
> https://github.com/bugraayancom/synthmind

## License

MIT — see `LICENSE`.

## Disclaimer

`synthmind` is a research and teaching tool. The patients generated
in this interface are **not real**; the numbers shown **cannot be
used as clinical recommendations**. For patient care always consult
a qualified registered specialist.
