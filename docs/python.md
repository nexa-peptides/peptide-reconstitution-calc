# Python

Requires Python 3.9 or later. No dependencies.

```python
from peptide_reconstitution_calc import reconstitute

r = reconstitute(vial_mg=10, diluent_ml=2, amount=250, unit="mcg")
r.concentration_mg_per_ml  # Decimal('5')
r.volume_ml                # Decimal('0.05')
r.u100_units               # Decimal('5.00')
r.aliquots_per_vial        # Decimal('4E+1')  -> 40
r.rounded(4)               # same values quantized to 4 decimals
```

Every value is a `decimal.Decimal`, so unit conversions such as 250 mcg → 0.25 mg are exact.

## Functions

| Function | Returns |
|---|---|
| `to_mg(amount, unit="mg")` | Mass in mg. Units: `mg`, `mcg`, `ug`, `µg`, `g`. |
| `concentration_mg_per_ml(vial_mg, diluent_ml)` | Concentration after reconstitution. |
| `volume_for_amount_ml(vial_mg, diluent_ml, amount, unit="mg")` | Volume that contains `amount`. |
| `u100_units(volume_ml)` | Graduations on a U-100 syringe (100 per mL). |
| `reconstitute(vial_mg, diluent_ml, amount, unit="mg")` | All four results as a `Reconstitution`. |
| `syringe_svg(units, capacity=100)` | SVG diagram, see [Syringe diagram](syringe.md). |
| `validate_coa(document)` | List of errors, see [COA schema](coa-schema.md). |

## Input validation

Invalid input raises `ValueError` with a clear message:

- zero, negative, non-numeric or infinite values;
- an unknown mass unit;
- a target amount larger than the content of the vial.

```python
reconstitute(10, 2, 11)  # ValueError: amount exceeds the total content of the vial
```

## Command line

```
$ peptide-reconstitution-calc 10 2 250 --unit mcg
{
  "concentration_mg_per_ml": "5",
  "volume_ml": "0.05",
  "u100_units": "5",
  "aliquots_per_vial": "40"
}
```

`python -m peptide_reconstitution_calc` does the same.
