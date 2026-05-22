"""Case Studies page with OSCE grader."""

from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from components import disclaimer, hero, inject_global_css  # noqa: E402

import synthmind as sm  # noqa: E402

st.set_page_config(page_title="Case Studies · synthmind", page_icon="📚", layout="wide")
inject_global_css()
hero("Teaching cases", "Fifteen synthetic vignettes graded against an OSCE rubric.")

cases = sm.built_in_cases()

with st.sidebar:
    st.markdown("### Filter")
    diagnoses = sorted({c.primary_diagnosis for c in cases})
    diagnosis = st.selectbox(
        "Primary diagnosis", options=["all"] + diagnoses, index=0,
    )

filtered = (cases if diagnosis == "all"
            else [c for c in cases if c.primary_diagnosis == diagnosis])

st.subheader(f"{len(filtered)} cases")
for case in filtered:
    with st.expander(f"{case.case_id} — {case.title}", expanded=False):
        st.markdown(case.as_markdown())

st.subheader("OSCE grader")
case_ids = [c.case_id for c in cases]
case_id = st.selectbox("Select a case", options=case_ids)
selected = next(c for c in cases if c.case_id == case_id)

c1, c2 = st.columns(2)
with c1:
    modality = st.selectbox("Candidate modality", options=sm.preset_names())
    sessions = st.slider("Sessions total", min_value=4, max_value=60, value=16)
    homework = st.slider("Homework (min/wk)", min_value=0, max_value=360, value=90, step=15)

with c2:
    if st.button("Grade"):
        plan = sm.preset_factory(modality)(
            sessions_total=int(sessions),
            homework_minutes_per_week=float(homework),
        )
        station = sm.OSCEStation(case=selected)
        result = station.grade(plan)
        st.metric("Weighted total", f"{result.weighted_total:.2f}")
        st.metric("Passed", "✅" if result.passed else "❌")
        st.json(result.item_scores)
        if result.rationale:
            st.warning("\n".join(result.rationale))

disclaimer()
