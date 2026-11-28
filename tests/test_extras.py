import copy
import csv
import json
from decimal import Decimal
from pathlib import Path

import pytest

from peptide_reconstitution_calc import is_valid_coa, load_schema, syringe_svg, validate_coa
from peptide_reconstitution_calc.syringe import CAPACITIES
from peptide_reconstitution_calc.verify import verify_rows

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures"
SYRINGE_CASES = [(5, 100), (0, 100), (100, 100), (2.125, 30), (33.33, 50), (12.5, 30), (30, 30), (47.5, 50)]


def fixture_name(units, capacity):
    return f"syringe-{units}-of-{capacity}.svg"


# --- syringe -----------------------------------------------------------------

@pytest.mark.parametrize("units,capacity", SYRINGE_CASES)
def test_syringe_matches_fixture(units, capacity):
    assert syringe_svg(units, capacity) == (FIXTURES / fixture_name(units, capacity)).read_text(encoding="utf-8")


def test_syringe_label_and_fill():
    svg = syringe_svg(5)
    assert 'aria-label="5 units = 0.05 mL on a U-100 syringe (1 mL barrel)"' in svg
    assert '<rect x="440" y="32" width="20"' in svg  # 5 units x 4 px
    assert 'fill="#60a5fa"' not in syringe_svg(0)


@pytest.mark.parametrize("capacity", CAPACITIES)
def test_syringe_tick_count(capacity):
    minor = 2 if capacity == 100 else 1
    assert syringe_svg(1, capacity).count("<line") == capacity // minor + 1 + 1  # ticks + needle


@pytest.mark.parametrize("units,capacity", [(-1, 100), (101, 100), (31, 30), ("x", 100), (float("nan"), 100), (5, 40)])
def test_syringe_rejects_bad_input(units, capacity):
    with pytest.raises(ValueError):
        syringe_svg(units, capacity)


# --- COA schema ----------------------------------------------------------------

EXAMPLE = json.loads((ROOT / "examples" / "coa-example.json").read_text(encoding="utf-8"))


def mutate(path, value=None, delete=False):
    doc = copy.deepcopy(EXAMPLE)
    target = doc
    for key in path[:-1]:
        target = target[key]
    if delete:
        del target[path[-1]]
    else:
        target[path[-1]] = value
    return doc


INVALID = [
    mutate(["research_use_only"], False),
    mutate(["research_use_only"], 1),
    mutate(["schema_version"], "2.0"),
    mutate(["product"], delete=True),
    mutate(["product", "name"], ""),
    mutate(["product", "declared_content_mg"], 0),
    mutate(["product", "declared_content_mg"], "10"),
    mutate(["product", "cas_number"], "123"),
    mutate(["lot", "manufacture_date"], "2026-13-01"),
    mutate(["lot", "manufacture_date"], "15/09/2026"),
    mutate(["laboratory", "verification_url"], "http://example.org"),
    mutate(["results", "purity_percent"], 100.5),
    mutate(["results", "purity_method"], "GC"),
    mutate(["results", "identity_confirmed"], "yes"),
    mutate(["results", "unknown_field"], 1),
    mutate(["dose"], "not allowed"),
    [],
]


def test_example_is_valid():
    assert validate_coa(EXAMPLE) == []
    assert is_valid_coa(EXAMPLE)


@pytest.mark.parametrize("doc", INVALID)
def test_invalid_documents(doc):
    assert validate_coa(doc)


def test_validator_agrees_with_jsonschema():
    jsonschema = pytest.importorskip("jsonschema")
    schema = load_schema()
    jsonschema.Draft202012Validator.check_schema(schema)
    v = jsonschema.Draft202012Validator(schema, format_checker=jsonschema.Draft202012Validator.FORMAT_CHECKER)
    for doc in [EXAMPLE, *INVALID]:
        assert v.is_valid(doc) == is_valid_coa(doc), doc


# --- verify --------------------------------------------------------------------

def test_reference_vectors_verify():
    with open(ROOT / "data" / "reference_vectors.csv", newline="") as fh:
        report = verify_rows(csv.DictReader(fh))
    assert report["vectors"] == 312 and report["failed"] == 0


def test_verify_reports_wrong_row():
    row = {"vial_mg": "10", "diluent_ml": "2", "amount": "250", "unit": "mcg",
           "concentration_mg_per_ml": "5", "volume_ml": "0.5", "u100_units": "5", "aliquots_per_vial": "40"}
    report = verify_rows([row])
    assert report["failed"] == 1
    assert report["failures"][0]["field"] == "volume_ml"
    assert report["failures"][0]["computed"] == "0.05"


def test_verify_tolerance():
    row = {"vial_mg": "3", "diluent_ml": "1", "amount": "1", "unit": "mg",
           "concentration_mg_per_ml": "3", "volume_ml": "0.333333", "u100_units": "33.3333", "aliquots_per_vial": "3"}
    assert verify_rows([row])["failed"] == 1
    assert verify_rows([row], Decimal("0.0001"))["failed"] == 0
