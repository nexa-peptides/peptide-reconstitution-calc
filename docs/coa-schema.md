# Certificate-of-analysis schema

A JSON Schema (draft 2020-12) for a machine-readable summary of a third-party certificate of analysis (COA) for a research-use-only peptide lot. It lets a supplier publish COA data that anyone can check automatically, next to the PDF issued by the laboratory.

Schema file: [`src/peptide_reconstitution_calc/schemas/coa.schema.json`](https://github.com/nexa-peptides/peptide-reconstitution-calc/blob/main/src/peptide_reconstitution_calc/schemas/coa.schema.json)

## Structure

| Section | Required fields | Optional fields |
|---|---|---|
| top level | `schema_version` (`"1.0"`), `research_use_only` (must be `true`) | `notes` |
| `product` | `name`, `declared_content_mg` | `sequence`, `cas_number`, `molecular_formula`, `molecular_weight_g_per_mol` |
| `lot` | `id` | `manufacture_date` |
| `laboratory` | `name`, `report_id` | `accreditation`, `verification_url` (https) |
| `report` | `issued` | `sample_received` |
| `results` | `purity_percent`, `purity_method`, `identity_confirmed`, `identity_method` | `measured_mass_da`, `measured_content_mg`, `water_content_percent`, `endotoxin_eu_per_mg` |

Dates use `YYYY-MM-DD`. Unknown fields are rejected so that typos do not pass silently.

## Validating

```python
import json
from peptide_reconstitution_calc import validate_coa

errors = validate_coa(json.load(open("coa.json")))
# [] when valid, otherwise messages such as "$.results.purity_percent: must be <= 100"
```

```
python -m peptide_reconstitution_calc.coa coa.json
```

The built-in validator uses only the standard library. Any JSON Schema validator gives the same verdict; the test suite checks this against the `jsonschema` package.

An example document is in [`examples/coa-example.json`](https://github.com/nexa-peptides/peptide-reconstitution-calc/blob/main/examples/coa-example.json). Its values are illustrative and do not describe a real lot.
