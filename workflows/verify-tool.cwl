#!/usr/bin/env cwl-runner
cwlVersion: v1.2
class: CommandLineTool
id: verify-reconstitution-vectors
label: Verify reconstitution results against peptide-reconstitution-calc
doc: |
  Recomputes every row of a reconstitution CSV (columns of
  data/reference_vectors.csv) with the peptide-reconstitution-calc library
  and writes a JSON report. Research-use-only laboratory arithmetic.

hints:
  DockerRequirement:
    dockerPull: python:3.12-slim
requirements:
  EnvVarRequirement:
    envDef:
      PYTHONPATH: $(inputs.source_dir.path)
  InlineJavascriptRequirement: {}

baseCommand: [python3, -m, peptide_reconstitution_calc.verify]

inputs:
  source_dir:
    type: Directory
    doc: The src/ directory of the repository (contains the Python package).
  vectors:
    type: File
    format: edam:format_3752  # CSV
    inputBinding:
      position: 1
  tolerance:
    type: string
    default: "0.000001"
    inputBinding:
      prefix: --tolerance
      position: 2

arguments:
  - prefix: --output
    valueFrom: report.json
    position: 3

outputs:
  report:
    type: File
    format: edam:format_3464  # JSON
    outputBinding:
      glob: report.json

$namespaces:
  edam: http://edamontology.org/
  s: https://schema.org/

s:author:
  - s:name: Nexa Peptides
    s:url: https://nexa-peptides.com/calculadora/
s:license: https://spdx.org/licenses/MIT
s:codeRepository: https://github.com/nexa-peptides/peptide-reconstitution-calc
