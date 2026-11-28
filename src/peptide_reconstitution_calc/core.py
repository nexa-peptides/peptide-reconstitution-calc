"""Core arithmetic. All functions use decimal arithmetic to avoid binary
floating-point drift in unit conversions (e.g. 250 mcg -> 0.25 mg)."""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from typing import Union

Number = Union[int, float, str, Decimal]

#: A U-100 syringe is graduated so that 100 units correspond to 1 mL.
U100_UNITS_PER_ML = Decimal(100)

_UNIT_TO_MG = {
    "mg": Decimal(1),
    "mcg": Decimal("0.001"),
    "ug": Decimal("0.001"),
    "µg": Decimal("0.001"),
    "g": Decimal(1000),
}


def _d(value: Number, name: str) -> Decimal:
    try:
        d = value if isinstance(value, Decimal) else Decimal(str(value))
    except Exception as exc:  # noqa: BLE001
        raise ValueError(f"{name} must be a number, got {value!r}") from exc
    if not d.is_finite():
        raise ValueError(f"{name} must be finite, got {value!r}")
    return d


def _positive(value: Number, name: str) -> Decimal:
    d = _d(value, name)
    if d <= 0:
        raise ValueError(f"{name} must be greater than zero, got {value!r}")
    return d


def to_mg(amount: Number, unit: str = "mg") -> Decimal:
    """Convert a mass to milligrams. Supported units: mg, mcg, ug, µg, g."""
    key = unit.strip().lower() if unit.strip() != "µg" else "µg"
    if key not in _UNIT_TO_MG:
        raise ValueError(f"unsupported mass unit: {unit!r}")
    return _d(amount, "amount") * _UNIT_TO_MG[key]


def concentration_mg_per_ml(vial_mg: Number, diluent_ml: Number) -> Decimal:
    """Concentration after reconstitution, in mg/mL."""
    return _positive(vial_mg, "vial_mg") / _positive(diluent_ml, "diluent_ml")


def volume_for_amount_ml(
    vial_mg: Number, diluent_ml: Number, amount: Number, unit: str = "mg"
) -> Decimal:
    """Volume (mL) of reconstituted solution that contains ``amount``."""
    amount_mg = to_mg(_positive(amount, "amount"), unit)
    vial = _positive(vial_mg, "vial_mg")
    if amount_mg > vial:
        raise ValueError("amount exceeds the total content of the vial")
    return amount_mg / concentration_mg_per_ml(vial, diluent_ml)


def u100_units(volume_ml: Number) -> Decimal:
    """Convert a volume in mL to graduations on a U-100 syringe."""
    v = _d(volume_ml, "volume_ml")
    if v < 0:
        raise ValueError("volume_ml must not be negative")
    return v * U100_UNITS_PER_ML


@dataclass(frozen=True)
class Reconstitution:
    """Result of a reconstitution calculation."""

    concentration_mg_per_ml: Decimal
    volume_ml: Decimal
    u100_units: Decimal
    aliquots_per_vial: Decimal

    def rounded(self, places: int = 4) -> "Reconstitution":
        q = Decimal(1).scaleb(-places)
        r = lambda x: x.quantize(q, rounding=ROUND_HALF_UP)  # noqa: E731
        return Reconstitution(
            r(self.concentration_mg_per_ml),
            r(self.volume_ml),
            r(self.u100_units),
            r(self.aliquots_per_vial),
        )


def reconstitute(
    vial_mg: Number, diluent_ml: Number, amount: Number, unit: str = "mg"
) -> Reconstitution:
    """Full calculation: concentration, volume for ``amount``, U-100
    graduations for that volume, and number of such aliquots per vial."""
    conc = concentration_mg_per_ml(vial_mg, diluent_ml)
    vol = volume_for_amount_ml(vial_mg, diluent_ml, amount, unit)
    return Reconstitution(
        concentration_mg_per_ml=conc,
        volume_ml=vol,
        u100_units=u100_units(vol),
        aliquots_per_vial=_positive(vial_mg, "vial_mg") / to_mg(amount, unit),
    )
