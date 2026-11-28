import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { reconstitute, toMg } from "../js/reconstitution.mjs";

assert.equal(toMg(250, "mcg"), 0.25);
assert.deepEqual(reconstitute(10, 2, 250, "mcg"), {
  concentrationMgPerMl: 5, volumeMl: 0.05, u100Units: 5, aliquotsPerVial: 40,
});
assert.throws(() => reconstitute(10, 2, 11));
const [head, ...lines] = readFileSync(new URL("../data/reference_vectors.csv", import.meta.url), "utf8").trim().split(/\r?\n/);
const keys = head.split(",");
const rows = lines.map((l) => Object.fromEntries(l.split(",").map((v, i) => [keys[i], v])));
for (const r of rows) {
  const out = reconstitute(r.vial_mg, r.diluent_ml, r.amount, r.unit);
  assert.ok(Math.abs(out.volumeMl - Number(r.volume_ml)) < 1e-6, JSON.stringify(r));
  assert.ok(Math.abs(out.u100Units - Number(r.u100_units)) < 1e-4, JSON.stringify(r));
}
console.log("js ok:", rows.length, "vectors");
