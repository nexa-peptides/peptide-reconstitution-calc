# JavaScript

An ES module with no dependencies. It runs in Node.js 16+ and in the browser.

```js
import { reconstitute, toMg, syringeSvg } from "peptide-reconstitution-calc";

reconstitute(10, 2, 250, "mcg");
// { concentrationMgPerMl: 5, volumeMl: 0.05, u100Units: 5, aliquotsPerVial: 40 }

toMg(250, "mcg"); // 0.25
```

JavaScript numbers are binary floating point, so results are rounded to 6 decimals to absorb drift such as `0.1 + 0.2`. The test suite checks the module against all 312 reference vectors.

Invalid input throws `RangeError`, with the same rules as the Python version.

## In the browser without a bundler

```html
<div id="syringe"></div>
<script type="module">
  import { reconstitute, syringeSvg } from "https://cdn.jsdelivr.net/npm/peptide-reconstitution-calc/js/index.mjs";
  const r = reconstitute(10, 2, 250, "mcg");
  document.getElementById("syringe").innerHTML = syringeSvg(r.u100Units);
</script>
```

## Subpath exports

| Import | Contents |
|---|---|
| `peptide-reconstitution-calc` | Everything below |
| `peptide-reconstitution-calc/reconstitution` | `reconstitute`, `toMg`, `U100_UNITS_PER_ML` |
| `peptide-reconstitution-calc/syringe` | `syringeSvg`, `CAPACITIES` |
| `peptide-reconstitution-calc/coa.schema.json` | COA JSON Schema |
| `peptide-reconstitution-calc/reference_vectors.csv` | Reference vectors |
