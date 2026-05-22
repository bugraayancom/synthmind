"""Cohort Builder page."""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import streamlit as st

# Allow importing components.py from app/.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from components import disclaimer, hero, inject_global_css  # noqa: E402

import synthmind as sm  # noqa: E402

st.set_page_config(page_title="Cohort Builder · synthmind", page_icon="📋", layout="wide")
inject_global_css()
hero("Cohort Builder", "Generate a synthetic outpatient psychiatry cohort.")


@st.cache_data(show_spinner=False)
def build_cohort(n: int, primary: str, age_mean: float, female_frac: float,
                 phq_mean: float, seed: int) -> pd.DataFrame:
    gen = sm.DistributionGenerator(
        primary_diagnosis=primary,
        age_mean=age_mean,
        female_fraction=female_frac,
        severity_phq9_mean=phq_mean,
        seed=seed,
    )
    cohort = gen.sample(n)
    rows = []
    for p in cohort:
        rows.append({
            "patient_id": p.patient_id,
            "age": p.age,
            "sex": p.sex,
            "bmi": round(p.bmi, 1),
            "phq9": p.biomarkers.phq9,
            "gad7": p.biomarkers.gad7,
            "pcl5": p.biomarkers.pcl5,
            "ybocs": p.biomarkers.ybocs,
            "panss_total": p.biomarkers.panss_total,
            "working_alliance": p.biomarkers.working_alliance,
            "sleep_efficiency_pct": p.biomarkers.sleep_efficiency_pct,
            "sds": p.biomarkers.sds,
            "diseases": ", ".join(p.diseases),
        })
    return pd.DataFrame(rows)


with st.sidebar:
    st.markdown("### Cohort parameters")
    n = st.slider("Sample size", min_value=10, max_value=500, value=120, step=10)
    primary = st.selectbox(
        "Primary diagnosis",
        options=[d.name for d in sm.all_diseases()],
        index=[d.name for d in sm.all_diseases()].index("major_depressive_disorder"),
    )
    age_mean = st.slider("Mean age (years)", 18.0, 80.0, 42.0, step=0.5)
    female_frac = st.slider("Female proportion", 0.0, 1.0, 0.65, step=0.05)
    phq_mean = st.slider("Mean PHQ-9 baseline", 0.0, 27.0, 14.0, step=0.5)
    seed = st.number_input("Seed", value=42, step=1)

df = build_cohort(int(n), primary, float(age_mean), float(female_frac),
                  float(phq_mean), int(seed))

c1, c2 = st.columns([2, 1])
with c1:
    st.subheader(f"Cohort sample ({len(df)} patients)")
    st.dataframe(df, use_container_width=True, hide_index=True)
with c2:
    st.subheader("Distributions")
    st.bar_chart(df["phq9"].value_counts().sort_index())
    st.bar_chart(df["gad7"].value_counts().sort_index())

st.subheader("Summary statistics")
st.dataframe(
    df[["age", "phq9", "gad7", "pcl5", "ybocs", "panss_total",
        "working_alliance", "sleep_efficiency_pct"]].describe().T,
    use_container_width=True,
)

st.download_button(
    "Download as CSV",
    data=df.to_csv(index=False).encode("utf-8"),
    file_name="synthmind_cohort.csv",
    mime="text/csv",
)

disclaimer()
