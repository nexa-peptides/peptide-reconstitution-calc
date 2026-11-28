"""Dependency-free SVG diagram of a U-100 syringe filled to a given number
of graduations. Research-use-only laboratory illustration.

The JavaScript module ``js/syringe.mjs`` produces byte-identical output for
the same arguments; the test suite checks this.
"""
from __future__ import annotations

import math
from decimal import ROUND_HALF_UP, Decimal
from typing import Union

Number = Union[int, float, str, Decimal]

#: Barrel capacities (in U-100 graduations) that the diagram can draw:
#: 0.3 mL, 0.5 mL and 1 mL barrels.
CAPACITIES = (30, 50, 100)

_BARREL_X = 60
_BARREL_LEN = 400
_ZERO_X = _BARREL_X + _BARREL_LEN  # graduation 0 is at the needle end


def _fmt(x: float, places: int = 2) -> str:
    # Exact binary value, ties away from zero: same rule as JS Number#toFixed.
    s = f"{Decimal(x).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP):f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def _steps(capacity: int) -> tuple[int, int]:
    """(minor tick step, labelled tick step) in graduations."""
    return (2, 10) if capacity == 100 else (1, 5)


def syringe_svg(units: Number, capacity: int = 100) -> str:
    """Return an SVG string showing a U-100 syringe of ``capacity``
    graduations (30, 50 or 100) filled to ``units`` graduations."""
    if capacity not in CAPACITIES:
        raise ValueError(f"capacity must be one of {CAPACITIES}, got {capacity!r}")
    try:
        u = float(units)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"units must be a number, got {units!r}") from exc
    if not math.isfinite(u) or u < 0 or u > capacity:
        raise ValueError(f"units must be between 0 and {capacity}, got {units!r}")

    scale = _BARREL_LEN / capacity
    fill_w = u * scale
    fill_x = _ZERO_X - fill_w
    ml = u / 100
    label = f"{_fmt(u)} units = {_fmt(ml, 4)} mL on a U-100 syringe ({_fmt(capacity / 100)} mL barrel)"

    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 130" width="520" height="130" '
        f'role="img" aria-label="{label}" font-family="sans-serif">',
        f"<title>{label}</title>",
        '<rect x="12" y="25" width="8" height="50" fill="#374151"/>',
        f'<rect x="{_BARREL_X}" y="30" width="{_BARREL_LEN}" height="40" rx="4" fill="#ffffff" stroke="#1f2937" stroke-width="2"/>',
        f'<rect x="20" y="46" width="{_fmt(max(fill_x - 8 - 20, 0))}" height="8" fill="#9ca3af"/>',
        '<rect x="54" y="22" width="6" height="56" fill="#374151"/>',
    ]
    if u > 0:
        out.append(
            f'<rect x="{_fmt(fill_x)}" y="32" width="{_fmt(fill_w)}" height="36" fill="#60a5fa" fill-opacity="0.6"/>'
        )
    out.append(f'<rect x="{_fmt(max(fill_x - 8, _BARREL_X))}" y="31" width="8" height="38" fill="#111827"/>')
    out.append('<rect x="460" y="43" width="18" height="14" fill="#d1d5db" stroke="#1f2937" stroke-width="1"/>')
    out.append('<line x1="478" y1="50" x2="515" y2="50" stroke="#6b7280" stroke-width="2"/>')

    minor, major = _steps(capacity)
    for g in range(0, capacity + 1, minor):
        x = _fmt(_ZERO_X - g * scale)
        tick = 14 if g % major == 0 else 8
        out.append(f'<line x1="{x}" y1="30" x2="{x}" y2="{30 + tick}" stroke="#1f2937" stroke-width="1"/>')
        if g % major == 0:
            out.append(f'<text x="{x}" y="92" font-size="11" text-anchor="middle" fill="#1f2937">{g}</text>')
    out.append(f'<text x="260" y="116" font-size="12" text-anchor="middle" fill="#1f2937">{label}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
