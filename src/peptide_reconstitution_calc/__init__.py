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
from .syringe import syringe_svg

__all__ = [
    "Reconstitution",
    "concentration_mg_per_ml",
    "volume_for_amount_ml",
    "u100_units",
    "to_mg",
    "reconstitute",
    "syringe_svg",
    "validate_coa",
    "is_valid_coa",
    "load_schema",
]
__version__ = "0.2.1"


def __getattr__(name):
    # Loaded lazily so that ``python -m peptide_reconstitution_calc.coa`` runs cleanly.
    if name in ("validate_coa", "is_valid_coa", "load_schema"):
        from . import coa

        return getattr(coa, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
