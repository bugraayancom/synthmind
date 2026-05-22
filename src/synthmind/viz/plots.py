"""Matplotlib plot helpers (optional dependency)."""

from __future__ import annotations

from collections.abc import Iterable, Mapping

import pandas as pd


def _import_mpl():
    try:
        import matplotlib.pyplot as plt
        return plt
    except ImportError as exc:  # pragma: no cover - environment dependent
        raise ImportError(
            "synthmind.viz needs matplotlib; install with synthmind[viz]"
        ) from exc


def trajectory_plot(
    df_long: pd.DataFrame,
    *,
    biomarker: str,
    arm_col: str = "arm",
    title: str | None = None,
):
    """Mean ± 95% CI symptom trajectory by arm."""
    plt = _import_mpl()
    fig, ax = plt.subplots(figsize=(7, 4.5))
    sub = df_long[df_long["biomarker"] == biomarker]
    if sub.empty:
        raise ValueError(f"no rows for biomarker {biomarker!r}")
    grouped = sub.groupby([arm_col, "week"])["value"].agg(["mean", "std", "count"]).reset_index()
    grouped["se"] = grouped["std"] / grouped["count"].pow(0.5)
    grouped["lo"] = grouped["mean"] - 1.96 * grouped["se"]
    grouped["hi"] = grouped["mean"] + 1.96 * grouped["se"]
    for arm, sub2 in grouped.groupby(arm_col):
        ax.plot(sub2["week"], sub2["mean"], marker="o", label=str(arm))
        ax.fill_between(sub2["week"], sub2["lo"], sub2["hi"], alpha=0.15)
    ax.set_xlabel("Week")
    ax.set_ylabel(biomarker)
    ax.set_title(title or f"{biomarker} trajectory")
    ax.legend(frameon=False)
    fig.tight_layout()
    return fig


def forest_plot(effects: Mapping[str, tuple[float, float, float]], title: str = ""):
    """Forest plot for effect sizes ``label -> (estimate, lo, hi)``."""
    plt = _import_mpl()
    fig, ax = plt.subplots(figsize=(7, 0.6 + 0.4 * len(effects)))
    labels = list(effects.keys())
    estimates = [effects[k][0] for k in labels]
    los = [effects[k][1] for k in labels]
    his = [effects[k][2] for k in labels]
    y_pos = list(range(len(labels)))[::-1]
    for y, est, lo, hi in zip(y_pos, estimates, los, his):
        ax.plot([lo, hi], [y, y], color="#0EA5E9")
        ax.plot(est, y, marker="s", color="#0F172A")
    ax.axvline(0, color="grey", linestyle=":")
    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels)
    ax.set_xlabel("Effect (with 95% CI)")
    if title:
        ax.set_title(title)
    fig.tight_layout()
    return fig


def consort_diagram(consort: Mapping[str, Mapping[str, int]], title: str = ""):
    """Render a CONSORT-style stage diagram via matplotlib text."""
    plt = _import_mpl()
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.axis("off")
    rows = []
    for arm, stages in consort.items():
        rows.append(arm)
        for k, v in stages.items():
            rows.append(f"  {k}: {v}")
        rows.append("")
    ax.text(0.02, 0.98, "\n".join(rows), va="top", ha="left",
            fontfamily="monospace", fontsize=10)
    if title:
        ax.set_title(title)
    fig.tight_layout()
    return fig


def table_one(df: pd.DataFrame, *, group: str | None = None,
              columns: Iterable[str] | None = None) -> pd.DataFrame:
    """Standard descriptive table (means / proportions by group)."""
    if columns is None:
        columns = [c for c in df.columns if c != group]
    if group is None:
        return df[list(columns)].agg(["mean", "std", "count"]).T
    out = df.groupby(group)[list(columns)].agg(["mean", "std"]).T
    return out
