"""Sphinx configuration for the canonical English documentation."""

from __future__ import annotations

project = "synthmind"
author = "Buğra Ayan"
copyright = "2026, Buğra Ayan"  # noqa: A001
release = "0.1.0"

extensions = [
    "myst_parser",
]

source_suffix = {".md": "markdown", ".rst": "restructuredtext"}
templates_path = ["_templates"]
exclude_patterns = ["_build", "tr/**", "es/**", "fr/**", "de/**",
                    "pt/**", "it/**", "zh/**", "ja/**"]
master_doc = "index"
language = "en"

html_theme = "furo"
html_title = "synthmind — synthetic patients & psychotherapy simulation"
html_static_path: list[str] = []
