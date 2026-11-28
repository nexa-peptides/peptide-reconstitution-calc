"""Unit-safe reconstitution arithmetic for lyophilized research peptides.

Research-use-only laboratory arithmetic. This package performs unit
conversion and concentration calculations. It does not provide dosing,
administration, or clinical guidance of any kind.
"""
from .core import (
    Reconstitution,
    concentration_mg_per_ml,
    volume_for_amount_ml,
    u100_units,
    to_mg,
    reconstitute,
)

__all__ = [
    "Reconstitution",
    "concentration_mg_per_ml",
    "volume_for_amount_ml",
    "u100_units",
    "to_mg",
    "reconstitute",
]
__version__ = "0.1.0"
