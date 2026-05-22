"""Reusable Streamlit UI components and the HTML emission helper."""

from __future__ import annotations

import textwrap
from pathlib import Path
from typing import Iterable

import streamlit as st

_STYLE_PATH = Path(__file__).resolve().parent / "style.css"


def render_html(html: str) -> None:
    """Emit *html* into the Streamlit app safely.

    Streamlit's Markdown parser interprets four-space indentation as a
    code block; we always strip and dedent before passing through
    ``unsafe_allow_html=True`` to bypass that.
    """
    cleaned = textwrap.dedent(html).strip()
    st.markdown(cleaned, unsafe_allow_html=True)


def inject_global_css() -> None:
    """Inject `style.css` once per session."""
    if st.session_state.get("_synthmind_css_injected"):
        return
    css = _STYLE_PATH.read_text(encoding="utf-8")
    render_html(f"<style>{css}</style>")
    st.session_state["_synthmind_css_injected"] = True


def hero(title: str, subtitle: str) -> None:
    render_html(
        f"""
        <div class="synthmind-hero">
          <h1>{title}</h1>
          <p>{subtitle}</p>
        </div>
        """
    )


def feature_card(title: str, body: str, pill: str | None = None) -> None:
    pill_html = f"<span class='synthmind-pill'>{pill}</span>" if pill else ""
    render_html(
        f"""
        <div class="synthmind-card">
          {pill_html}
          <h3>{title}</h3>
          <p>{body}</p>
        </div>
        """
    )


def feature_grid(cards: Iterable[dict]) -> None:
    cards = list(cards)
    cols = st.columns(min(3, len(cards)))
    for i, card in enumerate(cards):
        with cols[i % len(cols)]:
            feature_card(card["title"], card["body"], card.get("pill"))


def disclaimer() -> None:
    render_html(
        """
        <div class="synthmind-disclaimer">
          <strong>Disclaimer.</strong> synthmind is a research and teaching
          tool. The patients generated in this interface are <em>not real</em>;
          the numbers shown <em>cannot be used as clinical recommendations</em>.
          For patient care always consult a qualified registered specialist.
        </div>
        """
    )
