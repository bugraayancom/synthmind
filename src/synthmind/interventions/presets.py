"""Eight psychotherapy protocol presets.

All citations refer to canonical treatment manuals or efficacy trials.
"""

from __future__ import annotations

from typing import Callable

from .base import InterventionPlan


def cbt_intervention(
    sessions_total: int = 16,
    session_minutes: int = 50,
    sessions_per_week: float = 1.0,
    homework_minutes_per_week: float = 90.0,
    expected_adherence: float = 0.80,
    name: str | None = None,
) -> InterventionPlan:
    """Cognitive Behavioural Therapy protocol.

    Default parameters reflect the Beck-style 16-session protocol used
    in NIMH-funded efficacy trials for moderate depression and
    generalised anxiety disorder (Hofmann et al., 2012).
    """
    return InterventionPlan(
        name=name or f"CBT — {sessions_total} sessions",
        modality="CBT",
        sessions_total=sessions_total,
        session_minutes=session_minutes,
        sessions_per_week=sessions_per_week,
        homework_minutes_per_week=homework_minutes_per_week,
        expected_adherence=expected_adherence,
        targets=("phq9", "gad7", "ybocs", "pcl5"),
        components={
            "psychoeducation": 0.10,
            "cognitive restructuring": 0.35,
            "behavioural experiments": 0.20,
            "behavioural activation": 0.20,
            "relapse prevention": 0.15,
        },
        notes="Beck-style CBT, weekly 50-minute outpatient format.",
    )


def dbt_intervention(
    sessions_total: int = 48,
    session_minutes: int = 60,
    sessions_per_week: float = 2.0,
    homework_minutes_per_week: float = 180.0,
    expected_adherence: float = 0.75,
    name: str | None = None,
) -> InterventionPlan:
    """Standard 6-month outpatient DBT (Linehan, 1993)."""
    return InterventionPlan(
        name=name or f"DBT — {sessions_total} sessions",
        modality="DBT",
        sessions_total=sessions_total,
        session_minutes=session_minutes,
        sessions_per_week=sessions_per_week,
        homework_minutes_per_week=homework_minutes_per_week,
        expected_adherence=expected_adherence,
        targets=("phq9", "gad7", "sds"),
        components={
            "individual therapy": 0.50,
            "skills group": 0.30,
            "phone coaching": 0.10,
            "consultation team": 0.10,
        },
        notes="Linehan's standard outpatient DBT for emotion dysregulation.",
    )


def pe_intervention(
    sessions_total: int = 12,
    session_minutes: int = 90,
    sessions_per_week: float = 1.0,
    homework_minutes_per_week: float = 60.0,
    expected_adherence: float = 0.70,
    name: str | None = None,
) -> InterventionPlan:
    """Prolonged Exposure for PTSD (Foa et al., 2007)."""
    return InterventionPlan(
        name=name or f"PE — {sessions_total} sessions",
        modality="PE",
        sessions_total=sessions_total,
        session_minutes=session_minutes,
        sessions_per_week=sessions_per_week,
        homework_minutes_per_week=homework_minutes_per_week,
        expected_adherence=expected_adherence,
        targets=("pcl5", "gad7"),
        components={
            "imaginal exposure": 0.40,
            "in vivo exposure": 0.40,
            "psychoeducation": 0.10,
            "processing": 0.10,
        },
        notes="Trauma-focused exposure therapy, 12 weekly 90-minute sessions.",
    )


def emdr_intervention(
    sessions_total: int = 10,
    session_minutes: int = 90,
    sessions_per_week: float = 1.0,
    homework_minutes_per_week: float = 30.0,
    expected_adherence: float = 0.78,
    name: str | None = None,
) -> InterventionPlan:
    """Standard 8-phase EMDR protocol (Shapiro, 2017)."""
    return InterventionPlan(
        name=name or f"EMDR — {sessions_total} sessions",
        modality="EMDR",
        sessions_total=sessions_total,
        session_minutes=session_minutes,
        sessions_per_week=sessions_per_week,
        homework_minutes_per_week=homework_minutes_per_week,
        expected_adherence=expected_adherence,
        targets=("pcl5",),
        components={
            "history taking": 0.10,
            "preparation": 0.10,
            "assessment": 0.10,
            "desensitisation": 0.40,
            "installation": 0.15,
            "body scan": 0.05,
            "closure": 0.05,
            "re-evaluation": 0.05,
        },
        notes="Eight-phase EMDR protocol with bilateral stimulation.",
    )


def ipt_intervention(
    sessions_total: int = 16,
    session_minutes: int = 50,
    sessions_per_week: float = 1.0,
    homework_minutes_per_week: float = 30.0,
    expected_adherence: float = 0.82,
    name: str | None = None,
) -> InterventionPlan:
    """Interpersonal Therapy (Klerman & Weissman, 1984)."""
    return InterventionPlan(
        name=name or f"IPT — {sessions_total} sessions",
        modality="IPT",
        sessions_total=sessions_total,
        session_minutes=session_minutes,
        sessions_per_week=sessions_per_week,
        homework_minutes_per_week=homework_minutes_per_week,
        expected_adherence=expected_adherence,
        targets=("phq9", "madrs"),
        components={
            "interpersonal inventory": 0.20,
            "grief": 0.20,
            "role disputes": 0.20,
            "role transitions": 0.20,
            "interpersonal deficits": 0.20,
        },
        notes="Time-limited IPT focused on interpersonal problem area.",
    )


def act_intervention(
    sessions_total: int = 12,
    session_minutes: int = 50,
    sessions_per_week: float = 1.0,
    homework_minutes_per_week: float = 60.0,
    expected_adherence: float = 0.78,
    name: str | None = None,
) -> InterventionPlan:
    """Acceptance and Commitment Therapy (Hayes et al., 2012)."""
    return InterventionPlan(
        name=name or f"ACT — {sessions_total} sessions",
        modality="ACT",
        sessions_total=sessions_total,
        session_minutes=session_minutes,
        sessions_per_week=sessions_per_week,
        homework_minutes_per_week=homework_minutes_per_week,
        expected_adherence=expected_adherence,
        targets=("phq9", "gad7", "sds"),
        components={
            "acceptance": 0.20,
            "cognitive defusion": 0.20,
            "self-as-context": 0.15,
            "present-moment awareness": 0.15,
            "values clarification": 0.15,
            "committed action": 0.15,
        },
        notes="Six-process hexaflex ACT protocol.",
    )


def mbct_intervention(
    sessions_total: int = 8,
    session_minutes: int = 120,
    sessions_per_week: float = 1.0,
    homework_minutes_per_week: float = 270.0,
    expected_adherence: float = 0.72,
    name: str | None = None,
) -> InterventionPlan:
    """Mindfulness-Based Cognitive Therapy (Segal, Williams & Teasdale, 2013)."""
    return InterventionPlan(
        name=name or f"MBCT — {sessions_total} group sessions",
        modality="MBCT",
        sessions_total=sessions_total,
        session_minutes=session_minutes,
        sessions_per_week=sessions_per_week,
        homework_minutes_per_week=homework_minutes_per_week,
        expected_adherence=expected_adherence,
        targets=("phq9", "gad7"),
        components={
            "body scan": 0.20,
            "sitting meditation": 0.25,
            "mindful movement": 0.15,
            "cognitive elements": 0.20,
            "relapse prevention plan": 0.20,
        },
        notes="Eight-session group MBCT for relapse prevention.",
    )


def psychodynamic_intervention(
    sessions_total: int = 25,
    session_minutes: int = 50,
    sessions_per_week: float = 1.0,
    homework_minutes_per_week: float = 0.0,
    expected_adherence: float = 0.85,
    name: str | None = None,
) -> InterventionPlan:
    """Short-term psychodynamic therapy (Leichsenring & Klein, 2014)."""
    return InterventionPlan(
        name=name or f"Short-term psychodynamic — {sessions_total} sessions",
        modality="psychodynamic",
        sessions_total=sessions_total,
        session_minutes=session_minutes,
        sessions_per_week=sessions_per_week,
        homework_minutes_per_week=homework_minutes_per_week,
        expected_adherence=expected_adherence,
        targets=("phq9", "gad7", "iip32"),
        components={
            "transference focus": 0.30,
            "interpretation of defences": 0.25,
            "interpersonal patterns": 0.25,
            "exploration of affect": 0.20,
        },
        notes="Brief psychodynamic therapy emphasising core conflictual themes.",
    )


_REGISTRY: dict[str, Callable[..., InterventionPlan]] = {
    "CBT": cbt_intervention,
    "DBT": dbt_intervention,
    "PE": pe_intervention,
    "EMDR": emdr_intervention,
    "IPT": ipt_intervention,
    "ACT": act_intervention,
    "MBCT": mbct_intervention,
    "psychodynamic": psychodynamic_intervention,
}


def preset_names() -> list[str]:
    """Stable, alphabetised list of preset modality keys."""
    return sorted(_REGISTRY)


def preset_factory(modality: str) -> Callable[..., InterventionPlan]:
    """Look up a preset factory by modality string."""
    if modality not in _REGISTRY:
        raise KeyError(
            f"Unknown intervention modality {modality!r}. "
            f"Known: {preset_names()}"
        )
    return _REGISTRY[modality]
