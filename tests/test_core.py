import csv
import pathlib
from decimal import Decimal

import pytest

from peptide_reconstitution_calc import (
    concentration_mg_per_ml, reconstitute, to_mg, u100_units, volume_for_amount_ml,
)

DATA = pathlib.Path(__file__).resolve().parents[1] / "data" / "reference_vectors.csv"


def test_unit_conversion_is_exact():
    assert to_mg(250, "mcg") == Decimal("0.25")
    assert to_mg("0.1", "mg") + to_mg("0.2", "mg") == Decimal("0.3")
    assert to_mg(1, "g") == Decimal(1000)


def test_worked_example():
    r = reconstitute(10, 2, 250, "mcg")
    assert r.concentration_mg_per_ml == Decimal(5)
    assert r.volume_ml == Decimal("0.05")
    assert r.u100_units == Decimal(5)
    assert r.aliquots_per_vial == Decimal(40)


def test_mass_is_conserved():
    conc = concentration_mg_per_ml(30, "2.5")
    vol = volume_for_amount_ml(30, "2.5", 2, "mg")
    assert conc * vol == Decimal(2)


@pytest.mark.parametrize("args", [(0, 2, 1), (10, 0, 1), (10, 2, 0), (10, 2, -1), (10, 2, 11)])
def test_invalid_inputs(args):
    with pytest.raises(ValueError):
        reconstitute(*args)


def test_unknown_unit():
    with pytest.raises(ValueError):
        to_mg(1, "iu")


def test_negative_volume():
    with pytest.raises(ValueError):
        u100_units(-1)


def test_reference_vectors():
    rows = list(csv.DictReader(open(DATA)))
    assert len(rows) == 312
    for row in rows:
        r = reconstitute(row["vial_mg"], row["diluent_ml"], row["amount"], row["unit"]).rounded(6)
        assert str(r.volume_ml) == row["volume_ml"]
        assert str(r.u100_units) == row["u100_units"]
