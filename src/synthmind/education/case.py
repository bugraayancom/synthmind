"""Clinical-case data model used for OSCE-style teaching."""

from __future__ import annotations

import textwrap
from collections.abc import Mapping
from dataclasses import dataclass, field

from ..interventions.base import InterventionPlan
from ..patients import Patient


@dataclass(frozen=True)
class LearningObjective:
    """One Bloom-level-tagged learning objective."""

    text: str
    bloom_level: str = "apply"  # remember/understand/apply/analyse/evaluate/create


@dataclass
class ClinicalCase:
    """A teaching case wrapping a synthetic patient.

    Parameters
    ----------
    case_id:
        Stable short string used for citation in tutorials.
    title:
        Display title.
    vignette:
        Free-text history of presenting complaint.
    patient:
        :class:`Patient` to use in any simulation exercise.
    primary_diagnosis:
        Diagnosis driving the case formulation.
    differential_diagnoses:
        Differentials the trainee should consider.
    reference_solution:
        :class:`InterventionPlan` accepted as the model answer.
    learning_objectives:
        List of :class:`LearningObjective`.
    """

    case_id: str
    title: str
    vignette: str
    patient: Patient
    primary_diagnosis: str
    differential_diagnoses: tuple = ()
    reference_solution: InterventionPlan | None = None
    learning_objectives: tuple = ()
    metadata: Mapping[str, str] = field(default_factory=dict)

    def as_markdown(self) -> str:
        diff = (
            "\n".join(f"- {d}" for d in self.differential_diagnoses)
            or "- _none specified_"
        )
        objectives = (
            "\n".join(f"- ({lo.bloom_level}) {lo.text}" for lo in self.learning_objectives)
            or "- _none specified_"
        )
        return textwrap.dedent(
            f"""
            # Case {self.case_id}: {self.title}

            ## Vignette
            {self.vignette.strip()}

            ## Patient summary
            {self.patient.summary()}

            ## Primary working diagnosis
            **{self.primary_diagnosis}**

            ## Differential diagnoses
            {diff}

            ## Learning objectives
            {objectives}
            """
        ).strip()

    def as_html(self) -> str:
        from html import escape
        diffs = "".join(f"<li>{escape(d)}</li>" for d in self.differential_diagnoses)
        los = "".join(
            f"<li><em>{escape(lo.bloom_level)}</em>: {escape(lo.text)}</li>"
            for lo in self.learning_objectives
        )
        return textwrap.dedent(
            f"""
            <article class='synthmind-case'>
              <h2>Case {escape(self.case_id)}: {escape(self.title)}</h2>
              <h3>Vignette</h3>
              <p>{escape(self.vignette.strip())}</p>
              <h3>Primary working diagnosis</h3>
              <p><strong>{escape(self.primary_diagnosis)}</strong></p>
              <h3>Differentials</h3>
              <ul>{diffs}</ul>
              <h3>Learning objectives</h3>
              <ul>{los}</ul>
            </article>
            """
        ).strip()
