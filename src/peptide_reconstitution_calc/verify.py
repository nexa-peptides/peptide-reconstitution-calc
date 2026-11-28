"""Check a CSV of reconstitution results against this library.

The CSV uses the columns of ``data/reference_vectors.csv``. Run it on the
bundled vectors to confirm the library, or on a CSV exported from another
calculator or spreadsheet to check that implementation::

    python -m peptide_reconstitution_calc.verify data/reference_vectors.csv --output report.json
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from decimal import Decimal

from . import __version__
from .core import reconstitute

FIELDS = ("concentration_mg_per_ml", "volume_ml", "u100_units", "aliquots_per_vial")


def verify_rows(rows, tolerance: Decimal = Decimal("0.000001")) -> dict:
    failures = []
    total = 0
    for line, row in enumerate(rows, start=2):
        total += 1
        try:
            r = reconstitute(row["vial_mg"], row["diluent_ml"], row["amount"], row["unit"])
        except (KeyError, ValueError) as exc:
            failures.append({"line": line, "error": str(exc)})
            continue
        for field in FIELDS:
            expected = Decimal(row[field])
            got = getattr(r, field)
            if abs(got - expected) > tolerance:
                failures.append(
                    {"line": line, "field": field, "expected": row[field], "computed": format(got.normalize(), "f")}
                )
    return {
        "library": "peptide-reconstitution-calc",
        "version": __version__,
        "tolerance": format(tolerance, "f"),
        "vectors": total,
        "failed": len({f["line"] for f in failures}),
        "passed": total - len({f["line"] for f in failures}),
        "failures": failures,
    }


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Verify reconstitution results (research use only).")
    p.add_argument("csv_file")
    p.add_argument("--output", help="write the JSON report to this file")
    p.add_argument("--tolerance", default="0.000001")
    a = p.parse_args(argv)
    with open(a.csv_file, newline="", encoding="utf-8") as fh:
        report = verify_rows(csv.DictReader(fh), Decimal(a.tolerance))
    text = json.dumps(report, indent=2)
    if a.output:
        with open(a.output, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(f"{report['passed']}/{report['vectors']} vectors match", file=sys.stderr)
    if not a.output:
        print(text)
    return 0 if report["failed"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
