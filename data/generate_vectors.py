"""Generate the reference vectors (CSV) from the Python implementation."""
import csv
import itertools
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from peptide_reconstitution_calc import reconstitute, to_mg  # noqa: E402

VIALS_MG = [2, 5, 10, 15, 20, 30, 40, 50, 60]
DILUENT_ML = ["0.5", 1, "1.5", 2, "2.5", 3]
AMOUNTS = [(100, "mcg"), (250, "mcg"), (500, "mcg"), (1, "mg"), ("2.5", "mg"), (5, "mg")]

rows = []
for vial, water, (amount, unit) in itertools.product(VIALS_MG, DILUENT_ML, AMOUNTS):
    if to_mg(amount, unit) > vial:
        continue  # amount larger than the vial content is not a valid case
    r = reconstitute(vial, water, amount, unit).rounded(6)
    rows.append({
        "vial_mg": str(vial), "diluent_ml": str(water), "amount": str(amount), "unit": unit,
        "concentration_mg_per_ml": str(r.concentration_mg_per_ml),
        "volume_ml": str(r.volume_ml), "u100_units": str(r.u100_units),
        "aliquots_per_vial": str(r.aliquots_per_vial),
    })

out = pathlib.Path(__file__).parent
with open(out / "reference_vectors.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(rows)
print(len(rows), "vectors")
