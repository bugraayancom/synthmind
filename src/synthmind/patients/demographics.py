"""Demographic, anthropometric and lifestyle sub-records of a patient."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Demographics:
    """Demographic profile.

    Attributes mirror minimum-viable fields used in mental-health
    research (age, sex assigned at birth, gender identity, ethnicity,
    education, marital status, country/region).
    """

    age_years: int
    sex_at_birth: str  # "female" | "male" | "intersex"
    gender_identity: str = "unspecified"
    ethnicity: str = "unspecified"
    education_years: int = 12
    marital_status: str = "unspecified"  # single | partnered | married | divorced | widowed
    country: str = "unspecified"

    def __post_init__(self) -> None:
        if self.age_years < 0 or self.age_years > 120:
            raise ValueError(f"age_years must be in [0, 120], got {self.age_years}")
        if self.sex_at_birth not in {"female", "male", "intersex"}:
            raise ValueError(
                "sex_at_birth must be 'female', 'male' or 'intersex'; "
                f"got {self.sex_at_birth!r}"
            )


@dataclass(frozen=True)
class Anthropometrics:
    """Body measurements relevant to psychotropic medication dosing
    and to physical-comorbidity modelling (e.g. metabolic syndrome
    risk under second-generation antipsychotics)."""

    height_cm: float
    weight_kg: float
    waist_circumference_cm: float | None = None

    @property
    def bmi(self) -> float:
        h = self.height_cm / 100.0
        return self.weight_kg / (h * h)


@dataclass(frozen=True)
class Lifestyle:
    """Lifestyle factors that moderate psychotherapy outcomes.

    The defaults are deliberately neutral; downstream generators set
    realistic distributions.
    """

    smoking_status: str = "never"  # never | former | current
    alcohol_units_per_week: float = 0.0
    cannabis_use: str = "never"  # never | occasional | regular
    physical_activity_minutes_per_week: int = 0
    sleep_hours_per_night: float = 7.0
    employment_status: str = "employed"  # employed | unemployed | student | retired
    socioeconomic_index: float = 0.5  # 0..1, 1 = highest
