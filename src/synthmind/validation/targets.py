"""Validation targets calibrated against five landmark trials.

Each function returns a :class:`ValidationReport`. Tolerances are
intentionally loose because the simulator is parametric and we only
require the *direction* and *order of magnitude* of the effect.

References:
    STAR*D — Rush et al. 2006 Am J Psychiatry 163:1905
    CATIE — Lieberman et al. 2005 N Engl J Med 353:1209
    TADS — March et al. 2004 JAMA 292:807
    CALM — Roy-Byrne et al. 2010 JAMA 303:1921
    PROSPECT — Bruce et al. 2004 JAMA 291:1081
"""

from __future__ import annotations

import numpy as np

from ..generators.distribution import DistributionGenerator
from ..interventions import (
    cbt_intervention,
    ipt_intervention,
    psychodynamic_intervention,
)
from ..simulation.base import Simulator
from ..simulation.symptom_trajectory import SymptomTrajectoryEngine
from ..trials.parallel import ParallelTrial
from .reports import ValidationReport


def _trial_effect(
    *, n: int, primary_diagnosis: str, primary_biomarker: str,
    arms: dict, weeks: int, seed: int,
) -> float:
    gen = DistributionGenerator(primary_diagnosis=primary_diagnosis, seed=seed)
    cohort = gen.sample(n)
    sim = Simulator(engine=SymptomTrajectoryEngine(), seed=seed)
    trial = ParallelTrial(
        cohort=cohort, arms=arms, simulator=sim, duration_weeks=weeks,
        primary_biomarker=primary_biomarker,
    )
    result = trial.run(seed=seed)
    a, b = result.arm_names
    df = result.outcomes
    change = f"change_{primary_biomarker}"
    a_mean = float(df.loc[df["arm"] == a, change].mean())
    b_mean = float(df.loc[df["arm"] == b, change].mean())
    return b_mean - a_mean


def validate_star_d(n_patients: int = 200, seed: int = 42) -> ValidationReport:
    """STAR*D Level 1 cognitive therapy: ~7-point HAM-D drop expected."""
    gen = DistributionGenerator(primary_diagnosis="major_depressive_disorder", seed=seed)
    cohort = gen.sample(n_patients)
    sim = Simulator(engine=SymptomTrajectoryEngine(), seed=seed)
    plan = cbt_intervention()
    deltas = []
    for p in cohort:
        result = sim.run(p, plan, duration_weeks=12)
        deltas.append(
            float(result.final_biomarkers.get("hamd17", 0))
            - float(p.biomarkers.hamd17 or 0)
        )
    observed = float(np.mean(deltas))
    return ValidationReport(
        trial="STAR*D Level-1 CBT", biomarker="hamd17",
        observed=observed, expected=-7.0, tolerance=4.0,
        n_simulated=n_patients,
        notes="Approximate Level-1 mean HAM-D17 reduction; Rush et al. 2006.",
    )


def validate_tads(n_patients: int = 200, seed: int = 42) -> ValidationReport:
    """TADS: combined CBT + SSRI > placebo by ~6 PHQ-equivalent points.

    We simulate CBT vs waitlist (very low intensity) and expect a
    moderate-to-large change-score advantage to CBT (PHQ-9 −5 ± 3).
    """
    arms = {
        "waitlist": cbt_intervention(
            sessions_total=4, session_minutes=20,
            sessions_per_week=0.5, homework_minutes_per_week=0.0,
            expected_adherence=0.95, name="Waitlist (sham)",
        ),
        "cbt": cbt_intervention(),
    }
    diff = _trial_effect(
        n=n_patients, primary_diagnosis="major_depressive_disorder",
        primary_biomarker="phq9", arms=arms, weeks=12, seed=seed,
    )
    return ValidationReport(
        trial="TADS-equivalent (CBT vs waitlist)", biomarker="phq9",
        observed=diff, expected=-5.0, tolerance=3.5,
        n_simulated=n_patients,
        notes="TADS comparison is not 1:1 — we approximate the placebo arm by a low-intensity sham CBT.",
    )


def validate_calm(n_patients: int = 200, seed: int = 42) -> ValidationReport:
    """CALM: collaborative-care-style CBT improves GAD-7 by ~4 points more than usual care."""
    arms = {
        "usual_care": cbt_intervention(
            sessions_total=4, session_minutes=20,
            sessions_per_week=0.25, homework_minutes_per_week=0.0,
            expected_adherence=0.95, name="Usual care (sham CBT)",
        ),
        "calm_cbt": cbt_intervention(),
    }
    diff = _trial_effect(
        n=n_patients, primary_diagnosis="generalized_anxiety_disorder",
        primary_biomarker="gad7", arms=arms, weeks=12, seed=seed,
    )
    return ValidationReport(
        trial="CALM-equivalent (CBT vs usual care)", biomarker="gad7",
        observed=diff, expected=-4.0, tolerance=3.0,
        n_simulated=n_patients,
        notes="Roy-Byrne et al. 2010 JAMA 303:1921",
    )


def validate_catie(n_patients: int = 150, seed: int = 42) -> ValidationReport:
    """CATIE-style: CBTp produces a small additional PANSS reduction."""
    arms = {
        "treatment_as_usual": cbt_intervention(
            sessions_total=4, session_minutes=20,
            sessions_per_week=0.25, homework_minutes_per_week=0.0,
            expected_adherence=0.95, name="TAU",
        ),
        "cbtp": cbt_intervention(sessions_total=20, name="CBT-p — 20 sessions"),
    }
    diff = _trial_effect(
        n=n_patients, primary_diagnosis="schizophrenia",
        primary_biomarker="panss_total", arms=arms, weeks=20, seed=seed,
    )
    return ValidationReport(
        trial="CATIE-equivalent (CBT-p vs TAU)", biomarker="panss_total",
        observed=diff, expected=-6.0, tolerance=6.0,
        n_simulated=n_patients,
        notes="Effect size for CBT-p adjunct to APD is small (Wykes et al. 2008).",
    )


def validate_prospect(n_patients: int = 150, seed: int = 42) -> ValidationReport:
    """PROSPECT-equivalent: IPT in late-life depression."""
    arms = {
        "treatment_as_usual": ipt_intervention(
            sessions_total=4, session_minutes=20,
            sessions_per_week=0.25, homework_minutes_per_week=0.0,
            expected_adherence=0.95, name="Usual care",
        ),
        "ipt": ipt_intervention(),
    }
    diff = _trial_effect(
        n=n_patients, primary_diagnosis="major_depressive_disorder",
        primary_biomarker="phq9", arms=arms, weeks=16, seed=seed,
    )
    return ValidationReport(
        trial="PROSPECT-equivalent (IPT vs usual care)", biomarker="phq9",
        observed=diff, expected=-4.5, tolerance=3.0,
        n_simulated=n_patients,
        notes="Bruce et al. 2004 JAMA 291:1081 — IPT in late-life depression.",
    )


# Silence flake about unused import.
_ = psychodynamic_intervention
