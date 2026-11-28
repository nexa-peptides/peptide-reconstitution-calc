#!/usr/bin/env cwl-runner
cwlVersion: v1.2
class: Workflow
id: verify-reference-vectors
label: Reproduce the peptide-reconstitution-calc reference vectors
doc: |
  Runs the peptide-reconstitution-calc library over a CSV of reconstitution
  cases (by default the 312 bundled reference vectors) and returns a JSON
  report of matches and mismatches. Use it to reproduce the published
  vectors or to check another calculator's exported results.

  Research use only: unit conversion and concentration arithmetic. No dosing,
  administration or clinical guidance.

  Live calculator (Spanish): https://nexa-peptides.com/calculadora/

inputs:
  source_dir:
    type: Directory
    doc: The src/ directory of the repository.
  vectors:
    type: File
    format: edam:format_3752
    doc: CSV with the columns of data/reference_vectors.csv.
  tolerance:
    type: string
    default: "0.000001"

outputs:
  report:
    type: File
    format: edam:format_3464
    outputSource: verify/report

steps:
  verify:
    run: verify-tool.cwl
    in:
      source_dir: source_dir
      vectors: vectors
      tolerance: tolerance
    out: [report]

$namespaces:
  edam: http://edamontology.org/
  s: https://schema.org/

s:author:
  - s:name: Nexa Peptides
    s:url: https://nexa-peptides.com/calculadora/
s:license: https://spdx.org/licenses/MIT
s:codeRepository: https://github.com/nexa-peptides/peptide-reconstitution-calc
