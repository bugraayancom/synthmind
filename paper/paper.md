---
title: "synthmind: synthetic patients and psychotherapy-protocol simulation for clinical psychology"
tags:
  - Python
  - clinical psychology
  - psychotherapy
  - synthetic patients
  - simulation
  - randomised controlled trial
  - causal inference
authors:
  - name: Buğra Ayan
    orcid: 0000-0000-0000-0000
    corresponding: true
    affiliation: 1
affiliations:
  - name: Independent Researcher, Ankara, Türkiye
    index: 1
date: 22 May 2026
bibliography: paper.bib
---

# Summary

`synthmind` is a Python library for clinical-psychology research and
teaching. It generates clinically realistic synthetic patients with
DSM-5 -- style mental-health conditions and simulates eight evidence-
based psychotherapy protocols (CBT, DBT, PE, EMDR, IPT, ACT, MBCT and
short-term psychodynamic therapy). On top of those primitives it
provides parallel, crossover and factorial randomised-controlled-trial
engines with intention-to-treat, per-protocol and as-treated analyses;
counterfactual simulation and average-treatment-effect estimators
(IPTW and g-formula); reliable-change and clinical-significance
indices [@jacobson1991]; OSCE-style teaching cases; validation against
five landmark trials; and a Streamlit web interface.

# Statement of need

Methods education in clinical psychology requires hands-on practice
with cohorts that mirror the heterogeneity of real-world outpatients,
yet privacy regulation, IRB constraints and the cost of recruiting
clinical samples limit access to such data. Existing synthetic-data
tools either (i) target structured electronic health records rather
than mental-health phenotypes [@walonoski2018], (ii) focus on a single
disorder, or (iii) lack a coherent randomised-trial layer. `synthmind`
fills this gap by combining a curated registry of 27 mental-health
disorders with parametric symptom-trajectory simulators calibrated
against the published literature [@cuijpers2020;@hofmann2012], an
RCT engine, causal-inference utilities, OSCE-style cases and a
clinician-facing Streamlit interface. The library is intended for
research and teaching; it explicitly excludes any clinical
decision-support claim.

# Software

`synthmind` is implemented in pure Python (>= 3.9) with `numpy`,
`pandas` and `scipy` as the only required dependencies. Optional
extras (`viz`, `causal`, `app`) add `matplotlib`, `networkx` and
`streamlit`/`plotly`. The code is MIT-licensed and unit-tested in CI
on Python 3.9-3.12.

The architecture mirrors the sibling project `synthdiet` (synthetic
patients for clinical nutrition), so users familiar with one library
find the other immediately accessible. The public API includes:

* `Patient`, `Demographics`, `Anthropometrics`, `Lifestyle`,
  `PsychometricBiomarkers` -- frozen dataclasses;
* a `Disease` registry with 27 entries across ten DSM-5 categories;
* eight psychotherapy presets returning a uniform `InterventionPlan`;
* `Simulator` with two engines (a generic registry-driven simulator
  and the domain-specific `SymptomTrajectoryEngine`);
* five generators (`Random`, `Distribution`, `Copula`, `CohortSpec`,
  `Markov`);
* `ParallelTrial`, `CrossoverTrial`, `FactorialTrial`;
* `counterfactual_run`, `ATEEstimator`, `cate_by_subgroup`,
  `ConfoundingExperiment`;
* change indices (`reliable_change_index`,
  `clinically_significant_change`, `cohen_d`, `hedges_g`);
* validation routines for STAR\*D-, TADS-, CALM-, CATIE- and
  PROSPECT-equivalent comparisons;
* an OSCE rubric (`OSCEStation.grade`) over fifteen built-in cases.

# Validation

The bundled validation routines compare simulator output to published
mean changes from five landmark trials [@rush2006;@march2004;@royb2010;
@lieberman2005;@bruce2004]. With default parameters and *n*=120
synthetic patients per arm, all five validation reports return
`passed = True` within published tolerance bands. These are not formal
clinical validation; they confirm that the parametric model reproduces
the *direction* and *order of magnitude* of effects reported in the
literature.

# Acknowledgements

We thank the open-source clinical-psychology community for the public
trial reports that calibrate the simulators. The author has no
financial conflicts of interest to declare.

# References
