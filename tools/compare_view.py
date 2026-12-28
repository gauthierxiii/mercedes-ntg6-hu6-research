# SPDX-License-Identifier: MIT
"""Compare two flat, north-up map views using matching landmark spans."""
import argparse
from math import isfinite
from typing import NamedTuple
if __package__:
    from .viewport import coverage
else:
    from viewport import coverage


class View(NamedTuple):
    panel_w: float
    panel_h: float
    map_w: float
    map_h: float
    span_x: float
    span_y: float

    def metrics(self):
        if not all(isfinite(x) and x > 0 for x in self):
            raise ValueError("Use finite, positive lengths.")
        if self.span_x > self.map_w or self.span_y > self.map_h:
            raise ValueError("Landmarks must lie within the map.")
        area = coverage(*self[:4])[2]
        return area, self.map_w / self.span_x, self.map_h / self.span_y


def compare(before, after):
    """Return areas, relative geographic spans, and relative axis scaling."""
    a, x, y = before.metrics()
    b, u, v = after.metrics()
    shape = (after.span_x / after.span_y) / (before.span_x / before.span_y)
    return a, b, u / x, v / y, shape


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("before", "after"):
        parser.add_argument("--" + key, type=float, nargs=6, required=True,
                            metavar=("PW", "PH", "MW", "MH", "DX", "DY"))
    args = parser.parse_args()
    try:
        a, b, x, y, shape = compare(View(*args.before), View(*args.after))
    except ValueError as exc:
        parser.error(str(exc))
    print(f"Map area: {a:.1%} -> {b:.1%}")
    print(f"Visible span: horizontal {x:.3f}x, vertical {y:.3f}x")
    print(f"Relative X/Y scaling: {shape:.3f}x")
