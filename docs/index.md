# peptide-reconstitution-calc

Unit-safe arithmetic for reconstituting lyophilized research peptides, in Python and JavaScript, with **312 reference vectors** for checking any other calculator, spreadsheet or app.

Maintained by [Nexa Peptides](https://nexa-peptides.com/). The same arithmetic runs in the live calculator, in Spanish: **[nexa-peptides.com/calculadora](https://nexa-peptides.com/calculadora/)**.

!!! warning "Research use only"
    This project is laboratory arithmetic: unit conversion and concentration. It does not calculate doses and gives no administration, preparation or clinical guidance.

![U-100 syringe diagram: 5 units = 0.05 mL](img/syringe-5-units.svg)

## What is in the project

| Component | Python | JavaScript |
|---|---|---|
| Reconstitution arithmetic | `reconstitute()` | `reconstitute()` |
| U-100 syringe diagram (SVG) | `syringe_svg()` | `syringeSvg()` |
| Certificate-of-analysis schema and validator | `validate_coa()` | JSON Schema file |
| Verifier for CSV results | `python -m peptide_reconstitution_calc.verify` | — |
| Reference vectors | `data/reference_vectors.csv` | same file |
| CWL workflow | `workflows/verify-reference-vectors.cwl` | — |

## The arithmetic in one example

A 10 mg vial with 2 mL of diluent has a concentration of 10 / 2 = **5 mg/mL**. A target amount of 250 mcg is 0.25 mg, so the volume that contains it is 0.25 / 5 = **0.05 mL**. On a U-100 syringe (100 graduations = 1 mL) that is **5 units**, and the vial holds 10 / 0.25 = **40 aliquots** of that amount.

## Install

```
pip install peptide-reconstitution-calc
npm install peptide-reconstitution-calc
```

- PyPI: [pypi.org/project/peptide-reconstitution-calc](https://pypi.org/project/peptide-reconstitution-calc/)
- npm: [npmjs.com/package/peptide-reconstitution-calc](https://www.npmjs.com/package/peptide-reconstitution-calc)

## Links

- Source code: [github.com/nexa-peptides/peptide-reconstitution-calc](https://github.com/nexa-peptides/peptide-reconstitution-calc)
- Archived releases (DOI): [10.5281/zenodo.24614427](https://doi.org/10.5281/zenodo.24614427)
- Web calculator (Spanish): [nexa-peptides.com/calculadora](https://nexa-peptides.com/calculadora/)
