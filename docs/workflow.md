# CWL workflow: verify reference vectors

`workflows/verify-reference-vectors.cwl` (CWL v1.2) runs the library over a CSV of reconstitution cases and returns a JSON report. By default it reproduces the 312 published reference vectors; with another CSV it checks another calculator's results.

## Run

```
pip install cwltool
cwltool workflows/verify-reference-vectors.cwl workflows/test-params.json
```

The tool runs in the `python:3.12-slim` container when Docker is available. Add `--no-container` to use the local Python instead.

## Inputs

| Input | Type | Default |
|---|---|---|
| `source_dir` | Directory | the repository's `src/` |
| `vectors` | File (CSV) | `data/reference_vectors.csv` in the test parameters |
| `tolerance` | string | `0.000001` |

## Output

`report.json`:

```json
{
  "library": "peptide-reconstitution-calc",
  "version": "0.2.0",
  "tolerance": "0.000001",
  "vectors": 312,
  "failed": 0,
  "passed": 312,
  "failures": []
}
```

Research-use-only laboratory arithmetic. Maintained by [Nexa Peptides](https://nexa-peptides.com/calculadora/).
