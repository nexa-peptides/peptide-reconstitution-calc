// Dependency-free SVG diagram of a U-100 syringe (research use only).
// Mirrors src/peptide_reconstitution_calc/syringe.py byte for byte.
export const CAPACITIES = [30, 50, 100];

const BARREL_X = 60;
const BARREL_LEN = 400;
const ZERO_X = BARREL_X + BARREL_LEN; // graduation 0 is at the needle end

function fmt(x, places = 2) {
  let s = x.toFixed(places);
  if (s.includes(".")) s = s.replace(/0+$/, "").replace(/\.$/, "");
  return s === "-0" || s === "" ? "0" : s;
}

const steps = (capacity) => (capacity === 100 ? [2, 10] : [1, 5]);

/**
 * SVG string of a U-100 syringe with a `capacity` of 30, 50 or 100
 * graduations, filled to `units` graduations.
 */
export function syringeSvg(units, { capacity = 100 } = {}) {
  if (!CAPACITIES.includes(capacity)) throw new RangeError(`capacity must be one of ${CAPACITIES.join(", ")}`);
  const u = Number(units);
  if (!Number.isFinite(u) || u < 0 || u > capacity) throw new RangeError(`units must be between 0 and ${capacity}`);

  const scale = BARREL_LEN / capacity;
  const fillW = u * scale;
  const fillX = ZERO_X - fillW;
  const ml = u / 100;
  const label = `${fmt(u)} units = ${fmt(ml, 4)} mL on a U-100 syringe (${fmt(capacity / 100)} mL barrel)`;

  const out = [
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 130" width="520" height="130" ' +
      `role="img" aria-label="${label}" font-family="sans-serif">`,
    `<title>${label}</title>`,
    '<rect x="12" y="25" width="8" height="50" fill="#374151"/>',
    `<rect x="${BARREL_X}" y="30" width="${BARREL_LEN}" height="40" rx="4" fill="#ffffff" stroke="#1f2937" stroke-width="2"/>`,
    `<rect x="20" y="46" width="${fmt(Math.max(fillX - 8 - 20, 0))}" height="8" fill="#9ca3af"/>`,
    '<rect x="54" y="22" width="6" height="56" fill="#374151"/>',
  ];
  if (u > 0) {
    out.push(`<rect x="${fmt(fillX)}" y="32" width="${fmt(fillW)}" height="36" fill="#60a5fa" fill-opacity="0.6"/>`);
  }
  out.push(`<rect x="${fmt(Math.max(fillX - 8, BARREL_X))}" y="31" width="8" height="38" fill="#111827"/>`);
  out.push('<rect x="460" y="43" width="18" height="14" fill="#d1d5db" stroke="#1f2937" stroke-width="1"/>');
  out.push('<line x1="478" y1="50" x2="515" y2="50" stroke="#6b7280" stroke-width="2"/>');

  const [minor, major] = steps(capacity);
  for (let g = 0; g <= capacity; g += minor) {
    const x = fmt(ZERO_X - g * scale);
    const tick = g % major === 0 ? 14 : 8;
    out.push(`<line x1="${x}" y1="30" x2="${x}" y2="${30 + tick}" stroke="#1f2937" stroke-width="1"/>`);
    if (g % major === 0) {
      out.push(`<text x="${x}" y="92" font-size="11" text-anchor="middle" fill="#1f2937">${g}</text>`);
    }
  }
  out.push(`<text x="260" y="116" font-size="12" text-anchor="middle" fill="#1f2937">${label}</text>`);
  out.push("</svg>");
  return out.join("\n") + "\n";
}
