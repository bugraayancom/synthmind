"""synthmind — Home page.

Run with::

    streamlit run app/streamlit_app.py
"""

from __future__ import annotations

import streamlit as st

from components import disclaimer, feature_grid, hero, inject_global_css


st.set_page_config(
    page_title="synthmind — synthetic patients & psychotherapy simulation",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_global_css()

hero(
    "synthmind",
    "Synthetic patients and psychotherapy-protocol simulation for "
    "clinical psychology research and teaching.",
)

st.write("")

feature_grid([
    {
        "pill": "patients",
        "title": "27 disorders, 31 instruments",
        "body": (
            "Generate clinically realistic synthetic patients across "
            "ten DSM-5 categories, with PHQ-9, GAD-7, HAMD-17, MADRS, "
            "PCL-5, Y-BOCS, PANSS and more."
        ),
    },
    {
        "pill": "therapies",
        "title": "Eight evidence-based protocols",
        "body": (
            "CBT, DBT, PE, EMDR, IPT, ACT, MBCT and short-term "
            "psychodynamic therapy — each calibrated to published "
            "trial effect sizes."
        ),
    },
    {
        "pill": "trials",
        "title": "Parallel, crossover & factorial RCTs",
        "body": (
            "ITT/PP/AT analyses, ANCOVA on baseline-adjusted change, "
            "CONSORT diagrams and forest plots — all in pure Python."
        ),
    },
    {
        "pill": "causal",
        "title": "Counterfactual & ATE estimators",
        "body": (
            "IPTW and g-formula estimators, conditional ATE by "
            "subgroup, and an E-value sensitivity analysis."
        ),
    },
    {
        "pill": "teaching",
        "title": "15 OSCE-style cases",
        "body": (
            "Built-in clinical vignettes graded against an evidence-"
            "based reference solution, including modality match and "
            "contraindication checks."
        ),
    },
    {
        "pill": "validation",
        "title": "Five landmark trials",
        "body": (
            "STAR\\*D, TADS-equivalent, CALM, CATIE-equivalent and "
            "PROSPECT-equivalent calibrations ship with the package."
        ),
    },
])

st.write("")
st.subheader("60-second tour")

st.markdown(
    """Use the navigation sidebar to:

1. **Build a cohort** — adjust sliders to match your inclusion criteria.
2. **Simulate an intervention** — pick one of eight presets and watch the trajectory animate.
3. **Run an RCT** — randomise, run ANCOVA, inspect CONSORT and forest plots.
4. **Browse case studies** — fifteen teaching vignettes graded by an OSCE rubric.
5. **About** — citation, deployment and license.
"""
)

st.code(
    """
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
print(result.intention_to_treat())  # ANCOVA on PHQ-9 change
""",
    language="python",
)

st.write("")
st.subheader("Resources")
st.markdown(
    "- [GitHub repository](https://github.com/bugraayancom/synthmind)\n"
    "- [Documentation (English)](../docs/en/index.md)\n"
    "- [Author website](https://bugraayan.com)"
)

st.write("")
disclaimer()
