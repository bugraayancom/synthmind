"""Psychometric biomarker bundle.

Unlike physical medicine, in clinical psychology the "biomarkers"
that drive simulation are mostly self-report and clinician-rated
scales. We expose the canonical instruments used in efficacy trials.

Citations (validated cut-offs):
    PHQ-9 ........ Kroenke, Spitzer & Williams (2001), JGIM 16:606
    GAD-7 ........ Spitzer et al. (2006), Arch Intern Med 166:1092
    HAMD-17 ...... Hamilton (1960), J Neurol Neurosurg Psychiatry 23:56
    MADRS ........ Montgomery & Asberg (1979), Br J Psychiatry 134:382
    BDI-II ....... Beck, Steer & Brown (1996), Psychological Corp.
    PCL-5 ........ Weathers et al. (2013), DSM-5 PTSD Checklist
    Y-BOCS ....... Goodman et al. (1989), Arch Gen Psychiatry 46:1006
    PANSS ........ Kay, Fiszbein & Opler (1987), Schizophr Bull 13:261
    CGI-S/I ...... Guy (1976), ECDEU Assessment Manual
    WHOQoL-BREF .. WHO (1996)
    SDS .......... Sheehan (1983); 0..30
    WAI-SR ....... Tracey & Kokotovic (1989); 12..84
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class PsychometricBiomarkers:
    """Validated rating-scale scores plus a small biological panel.

    All numeric ranges are checked at construction time. Use
    :meth:`severity_label` for a human-readable summary.
    """

    phq9: float | None = None  # 0..27 depression
    gad7: float | None = None  # 0..21 anxiety
    hamd17: float | None = None  # 0..52 clinician-rated depression
    madrs: float | None = None  # 0..60 clinician-rated depression
    bdi_ii: float | None = None  # 0..63
    pcl5: float | None = None  # 0..80 PTSD
    ybocs: float | None = None  # 0..40 OCD
    panss_total: float | None = None  # 30..210 psychosis
    cgi_s: int | None = None  # 1..7 severity
    cgi_i: int | None = None  # 1..7 improvement
    whoqol_bref: float | None = None  # 0..100 quality of life
    sds: float | None = None  # 0..30 disability
    working_alliance: float | None = None  # 12..84 WAI-SR
    audit: float | None = None  # 0..40 alcohol-use disorder
    dast10: float | None = None  # 0..10 drug-use
    sleep_efficiency_pct: float | None = None  # 0..100
    cortisol_am_nmol_L: float | None = None  # ~140-700 morning
    extras: dict = field(default_factory=dict)

    _RANGES = {
        "phq9": (0, 27),
        "gad7": (0, 21),
        "hamd17": (0, 52),
        "madrs": (0, 60),
        "bdi_ii": (0, 63),
        "pcl5": (0, 80),
        "ybocs": (0, 40),
        "panss_total": (30, 210),
        "cgi_s": (1, 7),
        "cgi_i": (1, 7),
        "whoqol_bref": (0, 100),
        "sds": (0, 30),
        "working_alliance": (12, 84),
        "audit": (0, 40),
        "dast10": (0, 10),
        "sleep_efficiency_pct": (0, 100),
        "cortisol_am_nmol_L": (0, 2000),
    }

    def __post_init__(self) -> None:
        for name, bounds in self._RANGES.items():
            value = getattr(self, name)
            if value is None:
                continue
            lo, hi = bounds
            if not lo <= float(value) <= hi:
                raise ValueError(
                    f"{name} out of valid range [{lo}, {hi}]: got {value!r}"
                )

    def severity_label(self) -> str:
        """Return a coarse depression/anxiety severity tag using PHQ-9."""
        if self.phq9 is None:
            return "unrated"
        v = self.phq9
        if v < 5:
            return "minimal"
        if v < 10:
            return "mild"
        if v < 15:
            return "moderate"
        if v < 20:
            return "moderately severe"
        return "severe"

    def as_dict(self) -> dict:
        return {
            k: getattr(self, k)
            for k in self._RANGES
            if getattr(self, k) is not None
        } | dict(self.extras)
