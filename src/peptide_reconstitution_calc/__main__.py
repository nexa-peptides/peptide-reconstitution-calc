"""JSON command line: python -m peptide_reconstitution_calc 10 2 250 --unit mcg"""
import argparse
import json

from .core import reconstitute


def main() -> None:
    p = argparse.ArgumentParser(description="Reconstitution arithmetic (research use only).")
    p.add_argument("vial_mg")
    p.add_argument("diluent_ml")
    p.add_argument("amount")
    p.add_argument("--unit", default="mg")
    a = p.parse_args()
    r = reconstitute(a.vial_mg, a.diluent_ml, a.amount, a.unit).rounded(6)
    print(json.dumps({k: format(v.normalize(), "f") for k, v in r.__dict__.items()}, indent=2))


if __name__ == "__main__":
    main()
