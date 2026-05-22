"""OSCE-style grader for trainees' intervention plans."""

from __future__ import annotations

from dataclasses import dataclass, field

from ..interventions.base import InterventionPlan
from .case import ClinicalCase


@dataclass(frozen=True)
class OSCERubricItem:
    """One scored criterion."""

    key: str
    label: str
    weight: float = 1.0
    description: str = ""


@dataclass
class OSCEResult:
    """The grader's verdict for a single attempt."""

    case_id: str
    candidate_modality: str
    item_scores: dict[str, float]
    weighted_total: float
    passed: bool
    rationale: list[str] = field(default_factory=list)


@dataclass
class OSCEStation:
    """Wraps a :class:`ClinicalCase` with a scoring rubric."""

    case: ClinicalCase
    rubric: list[OSCERubricItem] = field(default_factory=lambda: [
        OSCERubricItem("modality_match", "Selected modality matches reference", 0.30),
        OSCERubricItem("intensity", "Session frequency / duration is appropriate", 0.20),
        OSCERubricItem("homework", "Out-of-session demands match the modality", 0.15),
        OSCERubricItem("targets", "Targets the primary biomarker(s)", 0.15),
        OSCERubricItem("safety", "Considers contraindications / red flags", 0.20),
    ])
    pass_threshold: float = 0.65

    def grade(self, plan: InterventionPlan) -> OSCEResult:
        ref = self.case.reference_solution
        if ref is None:
            raise ValueError("Case lacks reference_solution; cannot grade.")
        rationale: list[str] = []
        scores: dict[str, float] = {}

        if plan.modality == ref.modality:
            scores["modality_match"] = 1.0
        elif self._modality_compatible(plan.modality, ref.modality):
            scores["modality_match"] = 0.5
            rationale.append(
                f"Modality {plan.modality!r} is plausible but reference is {ref.modality!r}."
            )
        else:
            scores["modality_match"] = 0.0
            rationale.append(
                f"Modality {plan.modality!r} is unlikely first-line for "
                f"{self.case.primary_diagnosis}."
            )

        scores["intensity"] = self._proximity(
            plan.sessions_total, ref.sessions_total, tolerance=0.4
        )
        scores["homework"] = self._proximity(
            plan.homework_minutes_per_week, ref.homework_minutes_per_week,
            tolerance=0.5,
        )

        target_overlap = (
            len(set(plan.targets) & set(ref.targets)) / max(len(ref.targets), 1)
            if ref.targets else 1.0
        )
        scores["targets"] = float(target_overlap)

        # Safety: deduct if contraindicated for the diagnosis.
        from ..diseases.registry import get_disease
        try:
            disease = get_disease(self.case.primary_diagnosis)
            if plan.modality in disease.psych_constraints.contraindicated_interventions:
                scores["safety"] = 0.0
                rationale.append(
                    f"{plan.modality} is contraindicated for "
                    f"{self.case.primary_diagnosis}."
                )
            else:
                scores["safety"] = 1.0
        except KeyError:
            scores["safety"] = 1.0

        weighted_total = sum(
            scores[item.key] * item.weight for item in self.rubric
        )
        passed = weighted_total >= self.pass_threshold
        return OSCEResult(
            case_id=self.case.case_id,
            candidate_modality=plan.modality,
            item_scores=scores,
            weighted_total=float(weighted_total),
            passed=passed,
            rationale=rationale,
        )

    @staticmethod
    def _proximity(a: float, b: float, tolerance: float) -> float:
        if b == 0:
            return 1.0 if a == 0 else 0.0
        rel_diff = abs(a - b) / b
        return float(max(0.0, 1.0 - rel_diff / tolerance))

    @staticmethod
    def _modality_compatible(a: str, b: str) -> bool:
        # Pragmatic equivalences in routine clinical practice.
        equivalents = {
            frozenset(("CBT", "ACT")), frozenset(("CBT", "MBCT")),
            frozenset(("PE", "EMDR")), frozenset(("DBT", "CBT")),
            frozenset(("IPT", "psychodynamic")),
        }
        return frozenset((a, b)) in equivalents
