# Syringe diagram

`syringe_svg()` (Python) and `syringeSvg()` (JavaScript) draw a U-100 syringe filled to a number of graduations, as a self-contained SVG string with no dependencies. Both produce byte-identical output for the same input; the test suite compares them.

```python
from peptide_reconstitution_calc import syringe_svg
svg = syringe_svg(12.5, capacity=30)
```

```js
import { syringeSvg } from "peptide-reconstitution-calc/syringe";
const svg = syringeSvg(12.5, { capacity: 30 });
```

![12.5 units on a 0.3 mL barrel](img/syringe-12.5-of-30.svg)

## Options

| Argument | Values |
|---|---|
| `units` | 0 to `capacity`; decimals allowed |
| `capacity` | `30` (0.3 mL), `50` (0.5 mL) or `100` (1 mL) graduations |

The 1 mL barrel has a tick every 2 units and a label every 10; the 0.3 and 0.5 mL barrels have a tick every unit and a label every 5. The SVG includes a `<title>` and `aria-label` with the reading in units and millilitres, so it is accessible to screen readers.

The diagram illustrates a volume reading. It is not an instruction to prepare or administer anything.
