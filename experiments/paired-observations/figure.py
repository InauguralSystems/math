"""Render the two columns of the paired-observation replay as a static SVG."""

import csv
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent


def render(rows):
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 410" role="img" '
             'aria-labelledby="title desc">',
             '<title id="title">Pairing the same two sets of observations</title>',
             '<desc id="desc">The 62 intact prime pairs lie on Y = X squared minus one. '
             'After cycling the Y column, none satisfies the equality.</desc>',
             '<rect width="920" height="410" fill="#faf9f5"/>',
             '<g font-family="DejaVu Sans, sans-serif" font-size="14" fill="#152c3b">']
    for side, (key, label, color) in enumerate([
            ("y_exact", "Same prime", "#006c69"),
            ("shifted_y_exact", "Second column shifted", "#b44221")]):
        left = 62 + side * 450
        x = lambda a: left + 180 + 85 * a
        y = lambda b: 207 - 59 * (b - 1)
        count = sum(Fraction(r["residual" if not side else "shifted_residual"]) == 0
                    for r in rows)
        parts.append(f'<text x="{left}" y="36" font-size="19" font-weight="bold">{label}</text>')
        parts.append(f'<text x="{left}" y="60" fill="{color}">{count} of {len(rows)} exact matches</text>')
        for a in range(-1, 4):
            parts.append(f'<path d="M{left} {y(a)}h360" stroke="#d9dfdd"/>')
            parts.append(f'<text x="{left-10}" y="{y(a)+5}" text-anchor="end">{a}</text>')
        for b in range(-2, 3):
            parts.append(f'<path d="M{x(b)} 89v236" stroke="#d9dfdd"/>')
            parts.append(f'<text x="{x(b)}" y="351" text-anchor="middle">{b}</text>')
        parts.append(f'<text x="{left-32}" y="77" font-weight="bold">Y</text>')
        parts.append(f'<text x="{left+365}" y="351" font-weight="bold">X</text>')
        # Quadratic Bezier from (-2, 3) to (2, 3) through the vertex (0, -1).
        parts.append(f'<path d="M{x(-2)} {y(3)} Q{x(0)} {y(-5)} {x(2)} {y(3)}" '
                     'fill="none" stroke="#596e7b" stroke-width="2"/>')
        for row in rows:
            u, v = float(row["x_approx"]), float(Fraction(row[key]))
            if not (-2 <= u <= 2 and -1 <= v <= 3):
                raise ValueError("Point outside plot")
            parts.append(f'<circle cx="{x(u):.2f}" cy="{y(v):.2f}" r="4.1" '
                         f'fill="{color}" fill-opacity="0.8"/>')
    parts.append('<text x="460" y="392" text-anchor="middle">Curve in both panels   Y = X² − 1     ·     62 primes below 300</text>')
    parts.append('</g></svg>')
    return "\n".join(parts) + "\n"


if __name__ == "__main__":
    with (HERE / "observations.csv").open(encoding="utf-8", newline="") as source:
        drawing = render(list(csv.DictReader(source)))
    (HERE.parents[1] / "notes" / "paired-observations.svg").write_text(drawing, encoding="utf-8")
