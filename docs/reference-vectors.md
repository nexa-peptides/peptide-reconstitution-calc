# Reference vectors

`data/reference_vectors.csv` holds **312 cases** with known-good results. Use them to check any other calculator, spreadsheet or app line by line.

## Coverage

- Vial content: 2 to 60 mg
- Diluent volume: 0.5 to 3 mL
- Target amount: 100 mcg to 5 mg (cases where the amount exceeds the vial are excluded)

## Columns

| Column | Meaning |
|---|---|
| `vial_mg` | Peptide content of the vial, mg |
| `diluent_ml` | Volume of diluent added, mL |
| `amount` | Target amount |
| `unit` | Unit of `amount`: `mcg` or `mg` |
| `concentration_mg_per_ml` | Expected concentration |
| `volume_ml` | Expected volume containing the target amount |
| `u100_units` | Expected U-100 graduations for that volume |
| `aliquots_per_vial` | Expected number of such aliquots in the vial |

Values have 6 decimal places. They are generated with decimal arithmetic by `data/generate_vectors.py`.

## Checking another calculator

Export your calculator's results to a CSV with the same columns and run:

```
python -m peptide_reconstitution_calc.verify my_results.csv --output report.json
```

The report lists every row and field that differs by more than the tolerance (default `0.000001`; use `--tolerance 0.01` for calculators that round to two decimals). The exit code is 0 when everything matches.

The same check is available as a [CWL workflow](workflow.md).
