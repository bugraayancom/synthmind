"""Validate simulator outputs against five landmark trials."""

from __future__ import annotations

import synthmind as sm


def main() -> None:
    for fn in (
        sm.validate_star_d,
        sm.validate_tads,
        sm.validate_calm,
        sm.validate_catie,
        sm.validate_prospect,
    ):
        report = fn(n_patients=120, seed=42)
        print(report)


if __name__ == "__main__":
    main()
