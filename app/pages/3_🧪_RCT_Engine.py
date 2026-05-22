"""RCT Engine page."""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from components import disclaimer, hero, inject_global_css  # noqa: E402

import synthmind as sm  # noqa: E402

st.set_page_config(page_title="RCT Engine · synthmind", page_icon="🧪", layout="wide")
inject_global_css()
hero("RCT Engine", "Run a parallel-arm randomised trial on a synthetic cohort.")


@st.cache_data(show_spinner=False)
def run_rct(
    n: int, diagnosis: str, modality_a: str, modality_b: str,
    duration: int, seed: int,
) -> dict:
    gen = sm.DistributionGenerator(primary_diagnosis=diagnosis, seed=seed)
    cohort = gen.sample(n)
    arm_a = sm.preset_factory(modality_a)()
    arm_b = sm.preset_factory(modality_b)(
        sessions_total=4, session_minutes=20, sessions_per_week=0.25,
        homework_minutes_per_week=0.0, expected_adherence=0.95,
        name=f"{modality_b} (sham)",
    ) if modality_b == "waitlist" else sm.preset_factory(modality_b)()

    sim = sm.Simulator(
        adherence=sm.WeibullDropout(), engine=sm.SymptomTrajectoryEngine(),
    )
    primary = sm.get_disease(diagnosis).primary_biomarker
    trial = sm.ParallelTrial(
        cohort=cohort, arms={"control": arm_a, "active": arm_b},
        simulator=sim, duration_weeks=duration, primary_biomarker=primary,
    )
    result = trial.run(seed=seed)
    return {
        "outcomes": result.outcomes,
        "itt": result.intention_to_treat(),
        "pp": result.per_protocol(),
        "at": result.as_treated(),
        "consort": result.consort_diagram(),
        "primary": primary,
        "arms": result.arm_names,
    }


with st.sidebar:
    st.markdown("### Trial setup")
    n = st.slider("Patients per trial", 40, 400, 120, step=20)
    diagnosis = st.selectbox(
        "Diagnosis",
        options=[d.name for d in sm.all_diseases()],
        index=[d.name for d in sm.all_diseases()].index("major_depressive_disorder"),
    )
    modalities = sm.preset_names()
    arm_a_name = st.selectbox("Control arm", options=modalities, index=modalities.index("CBT"))
    arm_b_name = st.selectbox("Active arm", options=modalities, index=modalities.index("IPT"))
    duration = st.slider("Duration (weeks)", 8, 26, 12)
    seed = st.number_input("Seed", value=42, step=1)

bundle = run_rct(int(n), diagnosis, arm_a_name, arm_b_name, int(duration), int(seed))
df = bundle["outcomes"]
primary = bundle["primary"]

c1, c2 = st.columns([1, 1])
with c1:
    st.subheader("Effect estimates")
    rows = []
    for label, est in [("ITT (ANCOVA)", bundle["itt"]),
                       ("Per-protocol", bundle["pp"]),
                       ("As-treated", bundle["at"])]:
        rows.append({
            "method": label,
            "diff": round(est.get("diff", float("nan")), 3) if isinstance(est.get("diff"), (int, float)) else None,
            "p_value": round(est.get("p_value", float("nan")), 4) if isinstance(est.get("p_value"), (int, float)) else None,
            "n": est.get("n") or est.get("n_a"),
        })
    st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

with c2:
    st.subheader("CONSORT")
    cons = pd.DataFrame(bundle["consort"]).T
    st.dataframe(cons, use_container_width=True)

st.subheader(f"Change in {primary} by arm")
chart_df = df.groupby("arm")[f"change_{primary}"].agg(["mean", "std", "count"]).reset_index()
st.dataframe(chart_df, use_container_width=True, hide_index=True)
st.bar_chart(df.groupby("arm")[f"change_{primary}"].mean())

st.subheader("Outcome data")
st.dataframe(df, use_container_width=True, hide_index=True)

disclaimer()
