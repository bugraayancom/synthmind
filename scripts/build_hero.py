"""Render a hero image and a sample RCT plot used in the README.

Outputs land in ``assets/``:

* ``assets/hero.png`` — gradient banner with package summary.
* ``assets/rct_trajectory.png`` — example mean PHQ-9 trajectory.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

import synthmind as sm

ASSETS = Path(__file__).resolve().parents[1] / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)


def render_hero() -> None:
    fig, ax = plt.subplots(figsize=(11.6, 4.0), dpi=160)
    ax.axis("off")
    # Gradient background
    gradient = np.linspace(0, 1, 256).reshape(1, -1)
    ax.imshow(
        np.vstack([gradient] * 4),
        extent=(0, 1, 0, 1), aspect="auto",
        cmap=plt.matplotlib.colors.LinearSegmentedColormap.from_list(
            "synthmind", ["#0EA5E9", "#10B981"]
        ),
        transform=ax.transAxes, zorder=0,
    )
    ax.text(0.04, 0.66, "synthmind",
            transform=ax.transAxes,
            fontsize=42, fontweight="bold", color="white")
    ax.text(0.04, 0.45,
            "Synthetic patients & psychotherapy-protocol simulation\n"
            "for clinical psychology research and teaching.",
            transform=ax.transAxes, fontsize=15, color="white", alpha=0.95)
    ax.text(0.04, 0.16,
            "27 disorders · 31 instruments · 8 evidence-based protocols · 5 landmark validations",
            transform=ax.transAxes, fontsize=11, color="white", alpha=0.85)
    fig.savefig(ASSETS / "hero.png", bbox_inches="tight", pad_inches=0,
                facecolor="white")
    plt.close(fig)


def render_rct_trajectory() -> None:
    cohort = sm.DistributionGenerator(
        primary_diagnosis="major_depressive_disorder", seed=42,
    ).sample(120)
    sim = sm.Simulator(
        adherence=sm.WeibullDropout(),
        engine=sm.SymptomTrajectoryEngine(),
    )
    arms = {
        "Waitlist (sham)": sm.cbt_intervention(
            sessions_total=4, session_minutes=20, sessions_per_week=0.25,
            homework_minutes_per_week=0.0, expected_adherence=0.95,
            name="Waitlist (sham)",
        ),
        "Active CBT": sm.cbt_intervention(),
    }
    trial = sm.ParallelTrial(
        cohort=cohort, arms=arms, simulator=sim,
        duration_weeks=12, primary_biomarker="phq9",
    )
    result = trial.run(seed=7)

    # Build mean ± SE trajectory by re-running the timeline manually.
    weeks = [0, 4, 8, 12]
    fig, ax = plt.subplots(figsize=(8.5, 4.4), dpi=160)
    for arm_name, plan in arms.items():
        means = []
        for w in weeks:
            traj = []
            for patient in cohort:
                if w == 0:
                    traj.append(patient.biomarkers.phq9)
                else:
                    sim_local = sm.Simulator(
                        adherence=sm.WeibullDropout(),
                        engine=sm.SymptomTrajectoryEngine(), seed=7,
                    )
                    res = sim_local.run(patient, plan, duration_weeks=w)
                    traj.append(res.final_biomarkers["phq9"])
            means.append(float(np.mean(traj)))
        ax.plot(weeks, means, marker="o", linewidth=2.5,
                label=arm_name,
                color="#94A3B8" if "Waitlist" in arm_name else "#0EA5E9")

    ax.set_xlabel("Week")
    ax.set_ylabel("Mean PHQ-9")
    ax.set_title("Synthetic CBT vs waitlist trial (n = 120)")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(ASSETS / "rct_trajectory.png", facecolor="white")
    plt.close(fig)
    print("Trial ITT:", result.intention_to_treat()["diff"])


def main() -> None:
    render_hero()
    render_rct_trajectory()
    print("Wrote assets to", ASSETS)


if __name__ == "__main__":
    main()
