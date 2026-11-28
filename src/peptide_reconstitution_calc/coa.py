"""Validator for the research-peptide certificate-of-analysis (COA) schema.

The JSON Schema lives in ``schemas/coa.schema.json`` (draft 2020-12). This
module checks a document against it using only the standard library, so it
works without installing ``jsonschema``. The test suite checks that both
give the same verdict.

Command line::

    python -m peptide_reconstitution_calc.coa my_coa.json
"""
from __future__ import annotations

import datetime as _dt
import json
import math
import re
import sys
from importlib import resources
from typing import Any


def load_schema() -> dict:
    """Return the COA JSON Schema as a dict."""
    text = resources.files(__package__).joinpath("schemas/coa.schema.json").read_text(encoding="utf-8")
    return json.loads(text)


def _is_number(v: Any) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _check(value: Any, schema: dict, path: str, errors: list[str]) -> None:
    if "const" in schema:
        if value != schema["const"] or type(value) is not type(schema["const"]):
            errors.append(f"{path}: must be {json.dumps(schema['const'])}")
        return
    if "enum" in schema:
        if value not in schema["enum"]:
            errors.append(f"{path}: must be one of {schema['enum']}")
        return
    t = schema.get("type")
    if t == "object":
        if not isinstance(value, dict):
            errors.append(f"{path}: must be an object")
            return
        props = schema.get("properties", {})
        for key in schema.get("required", []):
            if key not in value:
                errors.append(f"{path}: missing required field '{key}'")
        for key, v in value.items():
            if key in props:
                _check(v, props[key], f"{path}.{key}", errors)
            elif schema.get("additionalProperties") is False:
                errors.append(f"{path}: unknown field '{key}'")
    elif t == "string":
        if not isinstance(value, str):
            errors.append(f"{path}: must be a string")
            return
        if len(value) < schema.get("minLength", 0):
            errors.append(f"{path}: must not be empty")
        if "pattern" in schema and not re.search(schema["pattern"], value):
            errors.append(f"{path}: invalid format")
        if schema.get("format") == "date":
            try:
                _dt.date.fromisoformat(value)
            except ValueError:
                errors.append(f"{path}: not a valid date (YYYY-MM-DD)")
    elif t == "number":
        if not _is_number(value):
            errors.append(f"{path}: must be a number")
            return
        if "minimum" in schema and value < schema["minimum"]:
            errors.append(f"{path}: must be >= {schema['minimum']}")
        if "maximum" in schema and value > schema["maximum"]:
            errors.append(f"{path}: must be <= {schema['maximum']}")
        if "exclusiveMinimum" in schema and value <= schema["exclusiveMinimum"]:
            errors.append(f"{path}: must be > {schema['exclusiveMinimum']}")
    elif t == "boolean":
        if not isinstance(value, bool):
            errors.append(f"{path}: must be true or false")


def validate_coa(document: Any) -> list[str]:
    """Return a list of error messages; an empty list means the COA is valid."""
    errors: list[str] = []
    _check(document, load_schema(), "$", errors)
    return errors


def is_valid_coa(document: Any) -> bool:
    return not validate_coa(document)


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if not args:
        print("usage: python -m peptide_reconstitution_calc.coa FILE.json [FILE.json ...]", file=sys.stderr)
        return 2
    status = 0
    for name in args:
        with open(name, encoding="utf-8") as fh:
            errs = validate_coa(json.load(fh))
        if errs:
            status = 1
            print(f"{name}: INVALID")
            for e in errs:
                print(f"  {e}")
        else:
            print(f"{name}: OK")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
