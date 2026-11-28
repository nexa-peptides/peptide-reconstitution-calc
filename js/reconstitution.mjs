// Unit-safe reconstitution arithmetic (research use only).
// Results are rounded to 6 decimals to absorb binary floating-point drift.
const UNIT_TO_MG = { mg: 1, mcg: 0.001, ug: 0.001, "µg": 0.001, g: 1000 };
export const U100_UNITS_PER_ML = 100;

function positive(v, name) {
  const n = Number(v);
  if (!Number.isFinite(n) || n <= 0) throw new RangeError(`${name} must be greater than zero`);
  return n;
}
const round = (n, places = 6) => Number(Math.round(Number(n + "e" + places)) + "e-" + places);

export function toMg(amount, unit = "mg") {
  const k = String(unit).trim().toLowerCase();
  if (!(k in UNIT_TO_MG)) throw new RangeError(`unsupported mass unit: ${unit}`);
  return round(Number(amount) * UNIT_TO_MG[k], 9);
}

export function reconstitute(vialMg, diluentMl, amount, unit = "mg") {
  const vial = positive(vialMg, "vialMg");
  const water = positive(diluentMl, "diluentMl");
  const amountMg = toMg(positive(amount, "amount"), unit);
  if (amountMg > vial) throw new RangeError("amount exceeds the total content of the vial");
  const concentration = vial / water;
  const volumeMl = amountMg / concentration;
  return {
    concentrationMgPerMl: round(concentration),
    volumeMl: round(volumeMl),
    u100Units: round(volumeMl * U100_UNITS_PER_ML),
    aliquotsPerVial: round(vial / amountMg),
  };
}
