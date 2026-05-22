"""Therapy Simulator page."""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from components import disclaimer, feature_card, hero, inject_global_css  # noqa: E402

import synthmind as sm  # noqa: E402

st.set_page_config(page_title="Therapy Simulator · synthmind", page_icon="🧠", layout="wide")
inject_global_css()
hero("Therapy Simulator", "Deliver one of eight evidence-based protocols to a synthetic patient.")


@st.cache_resource(show_spinner=False)
def get_simulator(seed: int) -> sm.Simulator:
    return sm.Simulator(
        adherence=sm.WeibullDropout(), engine=sm.SymptomTrajectoryEngine(), seed=seed,
    )


@st.cache_data(show_spinner=False)
def sample_patient(diagnosis: str, seed: int):
    gen = sm.DistributionGenerator(primary_diagnosis=diagnosis, seed=seed)
    return gen.sample(1)[0]


with st.sidebar:
    st.markdown("### Patient")
    diagnosis = st.selectbox(
        "Primary diagnosis",
        options=[d.name for d in sm.all_diseases()],
        index=[d.name for d in sm.all_diseases()].index("major_depressive_disorder"),
    )
    patient_seed = st.number_input("Patient seed", value=42, step=1)
    st.markdown("### Therapy")
    modality = st.selectbox("Modality", options=sm.preset_names())
    sessions = st.slider("Sessions", min_value=4, max_value=60, value=16)
    sessions_per_week = st.slider("Sessions/week", 0.25, 3.0, 1.0, step=0.25)
    homework = st.slider("Homework (min/wk)", 0, 360, 90, step=15)
    duration = st.slider("Duration (weeks)", 4, 52, 12)
    sim_seed = st.number_input("Simulator seed", value=7, step=1)

patient = sample_patient(diagnosis, int(patient_seed))
factory = sm.preset_factory(modality)
plan = factory(
    sessions_total=int(sessions),
    sessions_per_week=float(sessions_per_week),
    homework_minutes_per_week=float(homework),
)
simulator = get_simulator(int(sim_seed))

c1, c2 = st.columns([1, 1])
with c1:
    feature_card(
        "Patient",
        patient.summary().replace(",", "<br>"),
        pill=diagnosis,
    )
with c2:
    feature_card(
        "Therapy plan",
        plan.summary().replace(",", "<br>"),
        pill=modality,
    )

st.write("")
result = simulator.run(patient, plan, duration_weeks=int(duration))

st.subheader("Trajectory")
df_long = result.as_dataframe()
primary = sm.get_disease(diagnosis).primary_biomarker
sub = df_long[df_long["biomarker"] == primary]
chart_df = sub.set_index("week")[["value"]].rename(columns={"value": primary})
st.line_chart(chart_df, height=380, use_container_width=True)

st.subheader("Outcome summary")
report = sm.evaluate_simulation(result, primary_biomarker=primary)
md = sm.format_evaluation_report(report)
st.markdown(md)

st.subheader("Δ on every biomarker")
deltas = []
baseline = patient.biomarkers.as_dict()
for k, v in result.final_biomarkers.items():
    base = baseline.get(k)
    if base is None:
        continue
    deltas.append({"biomarker": k, "baseline": base, "final": v, "delta": v - base})
st.dataframe(pd.DataFrame(deltas), use_container_width=True, hide_index=True)

disclaimer()
