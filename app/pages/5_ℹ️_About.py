"""About page."""

from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from components import disclaimer, hero, inject_global_css  # noqa: E402

import synthmind as sm  # noqa: E402

st.set_page_config(page_title="About · synthmind", page_icon="ℹ️", layout="wide")
inject_global_css()
hero("About synthmind", "Background, citation and deployment.")

st.subheader("Author")
st.markdown(
    """
**Buğra Ayan** · Ankara, Türkiye
[bugraayan.com](https://bugraayan.com) · [GitHub](https://github.com/bugraayancom)
"""
)

st.subheader("Citation")
st.code(
    """
Ayan, B. (2026). synthmind: synthetic patients and psychotherapy
simulation for clinical psychology (version 0.1.0).
https://github.com/bugraayancom/synthmind
""",
    language="text",
)

st.subheader("Library snapshot")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Diseases", len(sm.all_diseases()))
c2.metric("Instruments", len(sm.all_instruments()))
c3.metric("Interactions", len(sm.all_interactions()))
c4.metric("Cases", len(sm.built_in_cases()))

st.subheader("Deployment")
st.markdown(
    """
* Streamlit Community Cloud — deploy from `app/streamlit_app.py`,
  install dependencies from `app/requirements.txt`.
* Local — `pip install -e ".[app]"` then `streamlit run app/streamlit_app.py`.
"""
)

st.subheader("License")
st.markdown("MIT — see the `LICENSE` file in the repository.")

disclaimer()
