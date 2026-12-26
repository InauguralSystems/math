"""Build a review PDF of A9–A11, A12–A18, A19–A25, A26–A33, A34–A41, A42–A44, A45–A50, A51–A53, A54–A59, A60–A67, A68–A75, A76–A80, A81–A88, A89–A96, A97–A105, A106–A107, A108–A111, A112–A116, A117–A120, A121–A124, A125–A127, A128, A129, A130, A131, A132, A133, A134, A135, A136, A137, A138, A139, A140, A141, A142, A143, A144, A145, A146, A147, A148, A149, A150, A151, A152, A153, A154, A155, A156, A157, A158, A159, A160, A161, A162, A163, A164, A165, A166, A167 or A168. Proof draft. Requires pandoc, pdflatex, reportlab and pypdf."""
import argparse
from io import BytesIO
from math import atan2, cos, sin, tau
from pathlib import Path
import re
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parent
CHAPTERS = (("recurrence", "Isolated winding"), ("radial", "Radial growth"),
            ("returns", "Controlled returns"))
CONTINUATION = (("crossings", "Inner passages"), ("summation", "Summing costs"),
                ("fibres", "Equal radii"), ("endpoint", "Endpoint winding"),
                ("circles", "Individual circles"), ("tails", "Fixed center"),
                ("modulus", "Harmonic measure"))
EMBED = {}
INK, TEAL, RUST = "#132F42", "#006C6C", "#AC4228"
TEX = r"""
\documentclass[11pt,letterpaper]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern,amsmath,amssymb,microtype,xcolor,titlesec}
\usepackage[left=0.92in,right=0.92in,top=0.94in,bottom=0.91in]{geometry}
\definecolor{teal}{HTML}{006C6C}
\definecolor{ink}{HTML}{132F42}
\usepackage[colorlinks,urlcolor=teal,linkcolor=teal]{hyperref}
\titleformat{\section}{\sffamily\bfseries\LARGE\color{ink}}{}{0pt}{}
\titleformat{\subsection}{\sffamily\bfseries\large\color{teal}}{}{0pt}{}
\titleformat{\subsubsection}{\sffamily\bfseries\color{ink}}{}{0pt}{}
\titlespacing*{\section}{0pt}{0pt}{10pt}
\titlespacing*{\subsection}{0pt}{9pt}{3pt}
\titlespacing*{\subsubsection}{0pt}{7pt}{2pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{5pt plus 1pt minus 1pt}
\setlength{\emergencystretch}{2em}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\pagestyle{empty}
\raggedbottom
\clubpenalty=10000
\widowpenalty=10000
\begin{document}
\setlength{\abovedisplayskip}{6pt}
\setlength{\belowdisplayskip}{6pt}
"""


def quarter_diagram(path):
    """A127. The two placements of a vertical chord on a unit circle."""
    from reportlab.pdfgen.canvas import Canvas

    c = Canvas(str(path), pagesize=(468, 210))
    for i, name in enumerate(("Inside completion", "Outside completion")):
        x, y, scale = (113 if not i else 375), 100, 68
        line(c, (22 if not i else 256), 190, name, 13.6, "Helvetica-Bold", TEAL)
        c.setLineWidth(1.45)
        c.setStrokeColor(INK)
        c.circle(x, y, scale)
        u = x+(-1 if i else 1)*scale*3**.5/2
        points = [(u-scale, y-scale/2), (u, y-scale/2),
                  (u, y+scale/2), (u-scale, y+scale/2)]
        c.setStrokeColor(RUST)
        c.setLineWidth(1.6)
        for p, q in zip(points, points[1:]+points[:1]):
            c.line(*p, *q)
        c.setStrokeColor(TEAL)
        c.setLineWidth(2.4)
        c.line(*points[1], *points[2])
        for j, (a, b) in enumerate(points):
            c.setFillColor(TEAL if j in (1, 2) else RUST)
            c.circle(a, b, 3.45, fill=1, stroke=0)
            dx = [6, 7, 7, 6][j] if not i else [-14, 6, 6, -14][j]
            dy = [-15, -12, 5, 6][j] if not i else [-12, -3, -3, 5][j]
            line(c, a+dx, b+dy, "ABCD"[j], 11.3, "Helvetica-Bold")
        line(c, (22 if not i else 256), 5, "One boundary pair, no triangle", 11.5, "Times-Roman")
    c.save()



def type_diagram(path):
    """A126. Draw an enumerated larger square in each of the three type orbits."""
    from fractions import Fraction as F
    from json import loads
    from reportlab.pdfgen.canvas import Canvas
    from typetable import _angles, _orbit
    from search import search

    data = loads((ROOT/"examples"/"typetable.json").read_text())
    poly = [tuple(map(F, z)) for z in data["polygon"]]
    n = len(poly)
    groups = {}
    for row in search(data)["squares"]:
        size = F(row["side_squared"])
        if size <= data["length"]**2:
            continue
        z = [(e+F(t)) % n for e, t in zip(row["segments"], row["parameters"])]
        key = _angles(poly+poly[:1], None, tuple(z[j] for j in (0, 3, 1, 2)))
        square = [tuple(map(F, row["vertices"][k])) for k in "XWYZ"]
        groups.setdefault(min(_orbit(key)), []).append((size, square))
    ordered = sorted(groups, key=lambda k: -len(groups[k]))
    assert [len(groups[k]) for k in ordered] == [7, 4, 1]
    c = Canvas(str(path), pagesize=(468, 294))
    c.setLineJoin(1)
    for i, key in enumerate(ordered):
        x = 78+156*i
        count = len(groups[key])
        color = TEAL if count % 2 else INK
        size, square = max(groups[key])
        left = x-65
        line(c, left, 276, f"{count} larger square"+("s" if count > 1 else ""),
             12.5, "Helvetica-Bold", color)
        line(c, left, 259, ("Odd, symmetric", "Even, noncyclic", "Odd, noncyclic")[i],
             11.1, "Helvetica", color)
        for shape, ink, width in ((poly, INK, 1.1), (square, RUST, 1.7)):
            c.setLineWidth(width)
            c.setStrokeColor(ink)
            pts = [(x+(float(u)-439)*.252, 30+(float(v)-38)*.252) for u, v in shape]
            for a, b in zip(pts, pts[1:]+pts[:1]):
                c.line(*a, *b)
            if shape == square:
                c.setFillColor(RUST)
                for a, b in pts:
                    c.circle(a, b, 2.15, stroke=0, fill=1)
        line(c, left, 8, f"Side length   {float(size)**.5:.2f}", 10.8, "Helvetica", RUST)
    c.save()



def sharp_diagram(path):
    """Proof draft A124. Only the arc from X to C is shown."""
    from json import loads
    from reportlab.pdfgen.canvas import Canvas
    from sharparc import check

    data = loads((ROOT/"examples"/"sharparc.json").read_text())
    c = Canvas(str(path), pagesize=(468, 271))
    c.setLineJoin(1)
    c.setLineCap(1)
    for i, key in enumerate(("trapezoid", "sweep")):
        example = data[key]
        r = check(example)
        assert r["kind"] == key
        origin, scale = ((30, 58), 1.51) if not i else ((306, 121), .825)

        def xy(p):
            return origin[0]+scale*float(p[0]), origin[1]+scale*float(p[1])

        def chain(vertices, color, lw, dash=False):
            c.setStrokeColor(color)
            c.setLineWidth(lw)
            c.setDash([3, 3] if dash else [])
            for a, b in zip(vertices, vertices[1:]):
                c.line(*xy(a), *xy(b))
            c.setDash([])

        x = 9+233*i
        line(c, x, 249, ("Right trapezoid", "Turn about A")[i], 13.2, "Helvetica-Bold")
        line(c, x, 231, ("X precedes A, B and C.", "The arc from B to C winds twice.")[i],
             11.8, "Times-Roman")
        square = list(r["corners"])
        chain(square+square[:1], INK, .8, True)
        chain(example["polygon"][:example["abc"][2]+1], TEAL, 2.5 if not i else 1.55)
        triple = r["triple"]
        chain(triple, RUST, 2)
        chain([triple[-1], triple[0]], RUST, 1.15, True)
        for j, (a, b) in enumerate(map(xy, square+[r["X"]])):
            dx, dy = ((-12, -12), (5, -11), (5, 3), (-12, 3), (-3, 7))[j]
            if i and j < 2:
                dx, dy = -3, -13
            line(c, a+dx, b+dy, "ABCDX"[j], 9.5, "Helvetica-Bold")
        for pt in triple:
            c.setStrokeColor("#FFFFFF")
            c.setLineWidth(.8)
            c.setFillColor(RUST)
            c.circle(*xy(pt), 3.1, fill=1, stroke=1)
        line(c, x, 13, f"Squared ratio      {r['ratio_squared']}", 11, "Helvetica-Bold", RUST)
    c.save()



def length_diagram(path):
    """Proof draft A123. Larger squares with different traversal orders."""
    from json import loads
    from reportlab.pdfgen.canvas import Canvas
    from lengthbins import check
    from itinerary import _at

    data = loads((ROOT/"examples"/"lengthbins.json").read_text())
    report = check(data, details=True, compare=True)
    assert report["degrees"] == [[0, 1], [-1, 0]] and report["comparison"]
    p = data["polygon"]+data["polygon"][:1]
    c = Canvas(str(path), pagesize=(462, 247))
    c.setLineJoin(1)
    for k, key in enumerate(("cyclic_odd", "noncyclic")):
        subset = [s for s in report["catalog"]["squares"] if s["kind"] == key]
        row = max(subset, key=lambda s: s["side_squared"])
        t = row["times"]
        order = "".join("ABCD"[i] for i in sorted(range(4), key=t.__getitem__))
        x0 = 9+229*k

        def xy(z):
            return x0+10+10.6*float(z[0]-5), 27+10.6*float(z[1])

        _closed_shape(c, list(map(xy, p)), "#DDF0ED", TEAL)
        pts = [xy(_at(p, v)) for v in t]
        c.setStrokeColor(RUST)
        c.setLineWidth(1.5)
        for a, b in zip(pts, pts[1:]+pts[:1]):
            c.line(*a, *b)
        mx, my = [sum(v)/4 for v in zip(*pts)]
        for (x, y), label in zip(pts, "ABCD"):
            c.setFillColor(RUST)
            c.circle(x, y, 2.5, fill=1, stroke=0)
            dx, dy = x+.45*(mx-x), y+.45*(my-y)
            c.setFillColor("#FFFFFF")
            c.circle(dx, dy, 5.2, fill=1, stroke=0)
            line(c, dx-3, dy-3, label, 8.6, "Helvetica-Bold", RUST)
        line(c, x0, 230, ("Cyclic order", "Noncyclic order")[k], 12.5, "Helvetica-Bold")
        line(c, x0+109, 150, "Traversal order", 10.2, "Helvetica-Bold", TEAL)
        line(c, x0+109, 131, order, 13, "Helvetica")
        line(c, x0+109, 101, "Side length", 10.2, "Helvetica-Bold", TEAL)
        line(c, x0+109, 82, f"{float(row['side_squared'])**.5:.4f}", 12)
        line(c, x0, 6, f"{len(subset)} larger squares in this class", 11, "Times-Italic")
    c.save()



def mixed_diagram(path):
    """Proof draft A122. Draw one exact witness from each assignment."""
    from json import loads
    from reportlab.pdfgen.canvas import Canvas
    from mixedpair import check
    from itinerary import _at

    data = loads((ROOT/"examples"/"mixedpair.json").read_text())
    report = check(data, True)
    p, q = [data[k]+data[k][:1] for k in ("outer", "inner")]
    c = Canvas(str(path), pagesize=(470, 263))
    c.setLineJoin(1)
    for k, (name, title, paths, expected) in enumerate((
            ("side", "Opposite sides", (p, p, q, q), 8),
            ("diagonal", "Opposite vertices", (p, q, p, q), 2),
            ("outer_three", "Three outer vertices", (p, p, p, q), 8),
            ("inner_three", "Three inner vertices", (q, q, q, p), 12))):
        panel = report[name]
        assert panel["geometric_squares"] == expected
        x0, y0 = 6+240*(k % 2), 166-130*(k//2)

        def xy(z):
            return x0+.108*float(z[0]), y0+.108*float(z[1])

        def square(v):
            return [_at(r, t*(len(r)-1)) for r, t in zip(paths, v["vertices"][0])]

        def size(v):
            a, b, _, _ = square(v)
            return sum((s-t)**2 for s, t in zip(a, b))

        line(c, x0, y0+78, title, 12, "Helvetica-Bold")
        _closed_shape(c, list(map(xy, p)), "#E4ECF0", INK)
        _closed_shape(c, list(map(xy, q)), "#DDF0ED", TEAL)
        hit = max(panel["cells"], key=size)
        points = list(map(xy, square(hit)))
        c.setStrokeColor(RUST)
        c.setLineWidth(1.6)
        for a, b in zip(points, points[1:]+points[:1]):
            c.line(*a, *b)
        for pt, curve in zip(points, paths):
            c.setFillColor(INK if curve is p else TEAL)
            c.setStrokeColor("#FFFFFF")
            c.setLineWidth(.7)
            c.circle(*pt, 3.2, fill=1, stroke=1)
        line(c, x0, y0-19, f"{expected} squares", 10, "Helvetica-Bold", TEAL)
        line(c, x0+75, y0-19, f"Degrees    {panel['degrees']}", 9.6)
    c.save()



def third_diagram(path):
    """A120. The same normalized triangle on three confocal levels."""
    from json import loads
    from reportlab.pdfgen.canvas import Canvas
    from thirdtime import check

    data = loads((ROOT/"examples"/"thirdtime.json").read_text())
    report = check(data)
    assert report["square_degree"] == 2 and report["exponent"] == -1
    a = complex(*report["side"])
    p, u = report["cuts"]
    c = Canvas(str(path), pagesize=(468, 263))
    c.setLineJoin(1)
    for k, b in enumerate((complex(*p["rotation"]), -1, complex(*u["rotation"]))):
        d = -(b-a-1j*(a-1))/(1/b-1/a-1j*(1/a-1))
        x0 = 42+156*k

        def xy(z):
            return x0+72*z.real, 106+72*z.imag

        def image(z):
            return xy((z+d/z-1-d)/(a+d/a-1-d))

        outline = [image(complex(cos(tau*j/480), sin(tau*j/480))) for j in range(480)]
        _closed_shape(c, outline, "#DDF0ED", TEAL)
        c.setStrokeColor(RUST)
        c.setLineWidth(1.5)
        c.rect(x0, 106, 72, 72, stroke=1, fill=0)
        for z, name, dx, dy in [(0, "R", -14, -6), (1, "X", 7, -6), (1+1j, "Y", 7, 2), (1j, "H", -14, 2)]:
            x, y = xy(z)
            c.setFillColor(RUST)
            c.circle(x, y, 2.8, fill=1, stroke=0)
            line(c, x+dx, y+dy, name, 10, "Helvetica-Bold", RUST)
        c.setFillColor(INK)
        c.setFont(EMBED.get("Helvetica-Bold", "Helvetica-Bold"), 11)
        c.drawCentredString(x0+36, 24, ("H inside", "H on the ellipse", "H outside")[k])
        c.setFillColor(TEAL)
        c.setFont(EMBED.get("Helvetica", "Helvetica"), 10)
        c.drawCentredString(x0+36, 8, ("Initial cut", "Half a lap", "Final cut")[k])
    c.save()



def sight_diagram(path):
    """A111. Two actual exterior contacts through the same observer."""
    from json import loads
    from math import sqrt
    from reportlab.pdfgen.canvas import Canvas
    from itinerary import _at
    import sight

    data = loads((ROOT/"examples"/"sight.json").read_text())
    hits = sight.check(data, details=True)["hits"]["H"]
    points = data["polygon"]
    c = Canvas(str(path), pagesize=(470, 226))
    c.setLineJoin(1)
    c.setLineCap(1)

    def approx(x):
        if isinstance(x, sight._Root):
            return float(x.a)+float(x.b)*sqrt(x.d)
        return float(x)

    def draw(x0, name, edges, expected, offsets):
        hit, = [h for h in hits if tuple(map(int, h["times"])) == edges]
        assert hit["passes"] == expected
        u, p, q = [_at(points+[points[0]], t) for t in hit["times"]]
        r = tuple(a+b-d for a, b, d in zip(u, q, p))

        def xy(z):
            return x0+71+14*approx(z[0]), 93+14*approx(z[1])

        line(c, x0+5, 210, name, 11.5, "Helvetica-Bold", TEAL)
        _closed_shape(c, list(map(xy, points)), "#DDF0ED", TEAL)
        square = list(map(xy, (u, p, q, r)))
        c.setStrokeColor(RUST)
        for i, (a, b) in enumerate(zip(square, square[1:]+square[:1])):
            c.setLineWidth(2.4 if i == 3 else 1.2)
            c.line(*a, *b)
        for (x, y), letter, (dx, dy) in zip(square, "UPQR", offsets):
            c.setFillColor(RUST)
            c.circle(x, y, 2.7, fill=1, stroke=0)
            line(c, x+dx, y+dy, letter, 10.5, "Helvetica-Bold", RUST)
        x, y = xy(data["observer"])
        c.setFillColor(INK)
        c.setStrokeColor("white")
        c.setLineWidth(1.1)
        c.circle(x, y, 4.1, fill=1, stroke=1)
        line(c, x-6, y+7, "O", 10.5, "Helvetica-Bold")

    draw(0, "01    /    Both tests pass", (0, 0, 1), (True, True),
         [(-13, 4), (-16, -4), (-4, -14), (7, 3)])
    draw(244, "02    /    Only the test at R passes", (7, 1, 4), (True, False),
         [(-14, -5), (-5, -15), (6, 0), (6, 3)])
    line(c, 5, 3, "Angle tuple    (0, 0, 0, 0)", 10.5, "Helvetica-Bold")
    line(c, 249, 3, "Angle tuple    (0, 0, 0, -1)", 10.5, "Helvetica-Bold")
    c.save()


def pole_diagram(path):
    """A110. Draw the two ends of one mixed interval in the exact polygon example."""
    from fractions import Fraction as F
    from json import loads
    from reportlab.pdfgen.canvas import Canvas
    from itinerary import _at
    import splitpole

    data = loads((ROOT/"examples"/"splitpole.json").read_text())
    report = splitpole.check(data, details=True)
    points = data["polygon"]
    c = Canvas(str(path), pagesize=(470, 226))
    c.setLineJoin(1)
    c.setLineCap(1)

    def draw(x0, name, key, times, labels, offsets):
        hit, = [v for v in report[key] if v["times"] == times]
        assert splitpole._key(hit, "y") == (1, -1, 1, 0)
        u, p, q = [_at(points+[points[0]], t) for t in times]
        r = tuple(a+b-d for a, b, d in zip(u, q, p))

        def xy(z):
            return x0+71+14*float(z[0]), 93+14*float(z[1])

        line(c, x0+5, 210, name, 11.5, "Helvetica-Bold", TEAL)
        _closed_shape(c, list(map(xy, points)), "#DDF0ED", TEAL)
        square = list(map(xy, (u, p, q, r)))
        c.setStrokeColor(INK)
        c.setLineWidth(0.9)
        c.setDash(3, 3)
        c.line(*square[0], *square[2])
        c.setDash()
        c.setStrokeColor(RUST)
        c.setLineWidth(1.6)
        for a, b in zip(square, square[1:]+square[:1]):
            c.line(*a, *b)
        for (x, y), letter, (dx, dy) in zip(square, labels, offsets):
            c.setFillColor(RUST)
            c.circle(x, y, 2.9, fill=1, stroke=0)
            line(c, x+dx, y+dy, letter, 11, "Helvetica-Bold", RUST)

    draw(0, "01    /    P enters the interior", "exterior_diagonal", [F(114, 13), F(57, 13), 0],
         "UPQR", [(-9, -13), (6, 1), (-14, 3), (-25, -7)])
    draw(244, "02    /    R reaches the boundary", "interior_diagonal", [0, F(15, 2), F(19, 2)],
         "QRUP", [(-14, 3), (-14, -4), (6, -5), (6, 4)])
    line(c, 5, 3, "Clock of U    114 / 13", 10.5, "Helvetica-Bold")
    line(c, 249, 3, "Clock of U    19 / 2", 10.5, "Helvetica-Bold")
    c.save()


def shell_diagram(path):
    """Draw the first A59 window from its exact example."""
    from json import loads
    from math import sqrt
    from reportlab.pdfgen.canvas import Canvas
    from shells import shells

    data = loads((ROOT/"examples"/"shells.json").read_text())
    result = shells(data)
    assert result["passes"] and result["side_lower_bound_squared"] == "1/26"
    assert data["windows"][0] == [0, 4, 8]
    polygon = data["polygon"]
    center = polygon[4]
    c = Canvas(str(path), pagesize=(470, 205))
    c.setLineJoin(1)
    c.setLineCap(1)

    def xy(p):
        return 110+9*(p[0]-center[0]), 102+9*(p[1]-center[1])

    c.setFillColor("#E4F2F0")
    c.setStrokeColor(TEAL)
    c.setLineWidth(1)
    c.circle(110, 102, 90, fill=1)
    c.setFillColor("white")
    c.setStrokeColor("#8ABCBA")
    c.circle(110, 102, (sqrt(2)-1)*90, fill=1)
    c.setStrokeColor(INK)
    c.setLineWidth(1.7)
    for i in range(8):
        c.line(*xy(polygon[i]), *xy(polygon[i+1]))
    for i in (0, 4, 8):
        c.setFillColor(RUST if i == 4 else INK)
        c.circle(*xy(polygon[i]), 3.2, fill=1, stroke=0)
    line(c, 230, 172, "A59    /    First window of eight", 12, "Helvetica-Bold", TEAL)
    for i, sentence in enumerate([
            "The two ends are ten units from the red point.",
            "Start there and follow each branch outward.",
            "",
            "In the shaded ring the radius never decreases.",
            "The left branch stays to the left of the center,",
            "and the right branch stays to its right.",
            "",
            "Both branches double back inside the white",
            "disk. Those turns are allowed."]):
        line(c, 230, 150-15*i, sentence, 11.7, "Times-Roman")
    c.save()



def render_chapter(work, name):
    source = (ROOT/"notes"/(name+".md")).read_text()
    # The final guide lists the companion tools. Drop isolated link captions.
    if name in {key for key, _ in SPIRALS+SECTORS+CONTACTS+ORDERS+DIAGONALS+ANGLES+MARKS+EXCHANGE+COLLAPSE}:
        source = re.sub(r"\n\n\[[^\]\n]+\]\(\.\./[A-Z]+\.md\)\s*\Z", "\n", source)
    # Standalone readers can use the section names without local file links.
    source = re.sub(r"\[([^\[\]\n]+)\]\((?!https:)[^)]+\.md(?:#[^)]+)?\)",r"\1",source)
    body = subprocess.check_output(
        ["pandoc","-f","markdown+tex_math_dollars","-t","latex","--wrap=none"],
        input=source, text=True)
    if name == "sidefan":
        start = r"\subsection{8. Exact comparisons at fixed gap}"
        body = body.replace(start, r"\clearpage " + start)
    if name == "clockbridge":
        start = r"\subsection{4. A check on one curve}"
        body = body.replace(start, r"\clearpage " + start)
    if name == "chordrise":
        start = r"\subsection{5. A square on a Cassini oval}"
        body = body.replace(start, r"\clearpage " + start)
    if name == "sideloops":
        start = r"\subsection{6. A finite check}"
        body = body.replace(start, r"\clearpage " + start)
    if name == "aperture":
        body += r"""
\subsection{Reproducing the tests}
\begin{verbatim}
python3 aperture.py examples/aperture.json
python3 outside.py examples/outside.json
python3 -m unittest -v test_aperture test_outside
\end{verbatim}
The gap from vertex 8 to vertex 29 on the nested octagons passes the
size and disk tests. Only the negative sign survives at all the tested
support vertices. Four alternate vertices of the outer octagon form
a square, so this example tests the geometry only.
"""
    if name == "outside":
        body = body.replace(r"\href{../examples/outside.json}{example polygon}", "example polygon")
        for start in (r"\subsection{4. Exact", "For a failure of triangle transfer"):
            body = body.replace(start, r"\clearpage " + start)
        body += r"""
\subsection{Reproducing the comparison}
Run from \texttt{experiments/square-peg/lab} in the math repository.
\begin{verbatim}
python3 outside.py examples/outside.json --details
python3 -m unittest -v test_outside test_route
\end{verbatim}
The first command checks both formal tables, then the first polygon.
At clocks $(0,15/2,19/2)$ look for the side exit and diagonal entry.
The second command checks the two polygons and compares the interior
output with the original L104 checker.

\subsection{What remains open}
Under the hypothesis of no inscribed square, give an independent proof
that $S=D$ modulo two for just one choice of three support points on
each such curve. By (9) this would require $H+K=T+J$ modulo two.
The two exterior counts alone do not supply this step.

\textbf{Inputs.} L104 (A81) gives the supported loop and the three-gap
argument. Its odd winding input is the part of L83 also supplied
directly by \href{https://arxiv.org/pdf/2301.01340\#page=3}{Hugelmeyer's Lemma 1}.
"""
    if name == "returns":
        body += r"""
\subsection{Points to check during review}
\textbf{A9.} Check the inward condition on the ordered simplex when adjacent
variables coincide. In the comparison between two partial solutions, the
allowance is charged to a single state plus one endpoint correction.
The step in the outer radius may have either sign.

\textbf{A10.} Check the width of each output interval against the
geometric condition for the inverse sine. The switch to the last two
intervals after each block is needed to preserve this inequality.

\textbf{A11.} Check that the projected fixed point gives ordered times
even when the radius reverses. The last step can incur the return error
once. In the primitive calculation, the measure on the first-hit levels
is signed before it is pushed forward.

\subsection{Sources and dependencies}
\textbf{T. Asano and Y. Ike.}
\href{https://arxiv.org/abs/2412.21057v5}{The rectifiable rectangular peg problem}.
Theorem 1.3 gives a rectangle of any specified shape for a Liouville
regular Jordan curve. We use the square case.

\textbf{T. Asano and Y. Ike.}
\href{https://arxiv.org/abs/2609.11598v3}{Liouville regular Jordan curves}.
See Definition 1.5 for arcs, Lemmas 2.1 and 2.3 for limits and
reparametrization, Propositions 2.6 and 2.7 for concatenation, and
Proposition 3.7 for an arc with a coordinate of bounded variation.

\textbf{V. Jandhyala.}
\href{https://hexagonmath.org/pdf/2612.02851v1}{Inscribed rectangles at
the quadratic variation threshold and on distorted spirals}.
The version dated 16 December 2026 gives the radial primitive
calculation in Proposition 1.12 and the power turning result in
Theorem 1.13. This is an AI-generated manuscript, cited for
context. The calculation needed here is included in A10.

\subsection{Reproducing the finite examples}
Run the following commands in the lab directory with Python 3.10 or later.
The JSON inputs use turns and squared radii.
\begin{verbatim}
python3 radial.py examples/burst.json
python3 radial.py examples/transport.json
python3 returns.py examples/returns.json
python3 -B -m unittest test_radial test_returns
\end{verbatim}

The examples check a threshold at equality, detect a violation on the
second outward step, and locate a maximum return between two knots.
They give no automated verification of the limiting arguments.
"""
    if name == "endpoint":
        body += r"""
\subsection{Review guide for the boundary arguments}
\textbf{A15.} In the first-hit formula check the sign of the half-turn.
The continuous arguments of the two chords must use the same lift on
the parameter triangle. The example on the cover gives winding five.
Reversing the traversal gives minus five. Green's formula enters only
after passing to smooth approximations.

\textbf{A16.} The new center is a point of the curve. Check the case
where the subarc begins at that point by taking a limit. On the
comb example a search restricted to vertices gives eight visits.
The midpoint of edge five gives ten.

\textbf{A17.} Compare the order of the supremum and the infinite
sum with A15. In the energy estimate the radial integral uses
separation by the preimage of the nearest segment, while the
angular integral uses intersection with each intermediate circle.

\textbf{A18.} Check the exterior argument correction around the
pole and the comparison through a remote boundary point. The
parametrization in the modulus condition is part of the hypothesis.

\subsection{Reproducing the polygonal controls}
Run from the square peg lab directory with Python 3.10 or later.
\begin{verbatim}
python3 endpoint.py examples/endpoint.json
python3 circles.py examples/circles.json
python3 tails.py examples/tails.json
python3 -B -m unittest test_endpoint test_circles test_tails
\end{verbatim}
The computations check the finite geometry. They do not verify
the conformal estimates or the conclusion for arbitrary curves.
"""
    if name == "signed":
        body += r"""
\subsection{Review guide for A19–A25}
\textbf{A19 and A23.} Check the sign in the mixed generating function,
then differentiate the four translated copies with respect to the
offset parameter. The displacement bound on the transported plane
matters for the degree computation on the lateral boundary.
In A23 the same random threshold is used for all contacts in one
mesh edge. Distinct edges use independent thresholds.

\textbf{A20.} A chord between the endpoints of the whole arc may have
many extra intersections. Close each excursion from its full line
separately. The sum of the areas need not equal the area of their
union. At complementary exponents the compactness step selects a
subsequence of primitives.

\textbf{A21 and A22.} Check the order of the first and last hits used
to choose the two windows. Every possible corner on each face
must lie within the charged time intervals. For moving ellipses
the normalizing map need not preserve squares. The actual
equations for the four points are imposed in physical coordinates.

\textbf{A24.} The cutoff function is fixed before constructing the
curve. The angular bound concerns a contiguous subarc remaining
inside one annulus. The argument does not bound the change
between two visits separated by excursions outside that annulus.

\textbf{A25.} Local primitives are needed only up to separate additive
constants. For each window check that both endpoints of every
limiting return are contained in the same retained subinterval.
The appendix uses two distinct estimates, one for the partial
signed integral and one for the sum of convex hull areas.

\subsection{Reproducing the finite checks}
Run these commands from the square peg lab with Python 3.10 or later.
\begin{verbatim}
python3 passages.py examples/passages.json
python3 variation.py examples/variation.json
python3 elliptic.py examples/elliptic.json
python3 nested.py examples/nested.json
python3 returncost.py examples/returncost.json
python3 thinspiral.py examples/thinspiral.json
python3 signed.py examples/signed.json
\end{verbatim}
The programs use rational inputs. The nested ellipse test checks
a finite list of snapshots. The thin spiral calculation checks
the prescribed blocks. No finite replay establishes a limiting argument.
"""
    if name == "width":
        body += r"""
\clearpage
\subsection{Review guide for A26–A33}

\textbf{A26 and A27.} First compare the integrals on a finite set of
parallel lines. Then check where the order of visits is preserved
under loop removal. In A27 the measure left on a level set can have
positive mass. Check the separate estimate on that part.

\textbf{A28.} Check that the approaching circular boundaries have the
right cyclic order and that the short connections form one simple
loop even when they land at a common point. The winding comparison
uses the whole collar just once. In the nesting argument multiplicity
matters, even when the innermost domains occupy very little area.

\textbf{A29 and A30.} Check the finite ray count before integrating in
height. In A30, check the sign in the closed loop calculation and the
short connection to a nearest boundary point. Mere density of the
chosen points would leave a gap in the continuity argument.

\textbf{A31.} Follow the left chain from a single upper point and
reverse the signs for the chain starting at the right. The bounds
on local vertical differences are used only after the three
horizontal equations with clipped offsets have been solved.

\textbf{A32 and A33.} Check the endpoint clamps separately from
the two face signs. At a taper, order the measurement intervals in
time on each row. In A33 the heights are measured relative to a
sloping chord and the square equations use the original ordinates.
Check both the cancellation of the chord slope and the equality
of the horizontal lengths. The final summability estimate charges
each diameter increase only once.

\subsection{Exact examples}
Run these commands from the square peg lab with Python 3.10 or later.
\begin{verbatim}
python3 slices.py examples/slices.json
python3 cancellation.py examples/cancellation.json
python3 depth.py examples/depth.json
python3 sections.py examples/sections.json
python3 crosscuts.py examples/crosscuts.json
python3 chains.py examples/chains.json
python3 localchains.py examples/localchains.json
python3 convex.py examples/convex.json
python3 width.py examples/width.json
\end{verbatim}
These programs check finite examples. In particular the last
command checks polygonal snapshots and gives no information about
an unspecified path between them.
"""
    if name == "lifts":
        body += r"""
\clearpage
\subsection{Review guide for A34–A41}

\textbf{A34.} In the picture on the cover, fix the direction of the
orange diagonal and check which sides support the four corners.
A single isolated direction between two gaps counts. In the
compactness argument, verify the lower bound for square size even
at a corner. In the last section check the equality case for
diameter divided by minimum width.

\textbf{A35 and A37.} Compare the integral on a radial tail with
one on a small crosscut. Check the bound for both discarded pieces.
In A37 separate the term with a continuous boundary limit before
using the energy estimate. The extension to positive trace area
appears later in A39.

\textbf{A36 and A40.} Track the two endpoint signs through the
clipping steps. The auxiliary horizontal compression in A36 must
disappear at the stated reach. In A40 the middle path may turn back
and its two times still have the required order. In the examples
check that the exclusion applies to every square in the union.

\textbf{A38 and A39.} Follow the same pair of endpoints on the two
sides of the boundary. For positive trace area, compare the open
area with the closed area of each complementary region. Check the
sign of the exterior contribution and the error of switching within
a mesh interval.

\textbf{A41.} Identify cyclic labellings to count each square
once. Then lift the first time to select just one representative.
Check the time faces of the eight equations separately from the
boundary of the selected region. In the last section verify how the
four lifts of a circuit give one closed family.

\subsection{Reproducing the finite examples}
Run these commands in the square peg lab directory.
\begin{verbatim}
python3 directions.py examples/directions.json
python3 geodesics.py examples/geodesics.json
python3 neck.py examples/neck.json --witness
python3 conjugate.py examples/conjugate.json
python3 gates.py examples/gates.json --summary
python3 primitives.py examples/primitives.json
python3 folds.py examples/folds.json --witness
python3 lifts.py examples/lifts.json --details
\end{verbatim}
These checks cover selected finite data. The arguments concerning
continuous paths and limiting processes require mathematical review.
"""
    if name == "occupancy":
        body += r"""
\clearpage
\subsection{Review guide for A42–A44}

\textbf{A42.} Compute each chord midpoint from the difference
of its squared endpoint radii. Check the positive radicands and
the signs of the remaining length equation at both values of the
half-side. In the last step the four angular intervals can be shifted
independently. For nested disks, check how the angle changes on
freezing the center at the midpoint radius.

\textbf{A43.} Follow one vertical gap while moving either endpoint
of the colored arc. The restriction to a fixed segment of a line
must be independent of the coloring for the additive formula to
hold. In the length estimate check where the path is forced to
cross even if it goes outside the annulus. In the two-arm example
compute the centered integral on each arm with the orientation of
the traversal, including the case of a passage through zero.

\textbf{A44.} Compare the two complementary closures outside the
shrinking neighborhoods of their endpoints. In particular, on a
trace of positive area only one of the two closures can contribute
at a given point away from the joins in the limit. In the converse
construction first approximate one fixed deformation, then shrink
its size. Compare the two limits of the synthetic binary example.

\subsection{Reproducing the finite examples}
Run the following commands in the square peg lab directory.
\begin{verbatim}
python3 offsets.py examples/offsets.json --witness
python3 anchored.py examples/anchored.json
python3 occupancy.py examples/occupancy.json
\end{verbatim}
The first command computes the square on the cover. Inspect both
the residual and the lower bound on its size. The second concerns
one finite polygon and restricted counts. The last examines binary
choices on finer partitions of a synthetic measure. It does not
assume a curve that carries this particular measure.
"""
    if name == "nowhere":
        body += r"""
\clearpage
\subsection{Review guide for A45–A50}

\textbf{A45 and A48.} Check the boundary of the four-parameter
box during the homotopy in A45. For A48 check the dependence
of the tolerance on the separation of levels. Why is a centered
disk exceptional? The finite tests use particular polygonal paths.

\textbf{A46 and A47.} Follow the vertex with largest radius.
Compare the two adjacent side lengths, including the straight
ray case. In A47 the scale is chosen before the turn count. Check
the limit tip against completions as well as old points.

\textbf{A49.} Separate the estimates for large and small squares.
At the last connector, check both chord slopes in the rotated
frame. Explain why the same two rays can be used for all turn counts.

\textbf{A50.} Keep the turn count fixed while refining an interpolant.
Check what a shrinking square would see at a corner. In passing to
the infinite construction distinguish the fixed auxiliary paths from
subarcs that change again. Verify the residual test away from the
original parameters, including the case of an empty square set.

\subsection{Reproducing the finite examples}
Run the following commands in the square peg lab directory.
\begin{verbatim}
python3 plateau.py examples/plateau.json --witness
python3 lacunary.py examples/lacunary.json
python3 attachment.py examples/attachment.json
python3 homothety.py examples/homothety.json --witness
python3 interleaved.py examples/interleaved.json
python3 nowhere.py examples/nowhere.json --inventory
python3 nowhere.py examples/obtuse.json --inventory
\end{verbatim}
The final example computes the square and cut interval on the cover.
The exact tests certify finite inequalities and square sets. The
arguments about infinite iteration require mathematical review.
"""
    if name == "sectors":
        body += r"""
\medskip
\subsection{Review guide for A51–A52}

\textbf{A51.} Work first on one interval of radii. Locate a
shortest interval carrying one and a half turns. Check the integral
bound on each side and the net angular comparison after changing
centers. Verify how the common baseline is chosen in the overlap
of consecutive cores, and how the argument treats a constant-radius
time interval.

For the primitive criterion check the determinant convention in
(8), the sign of the two mixed terms and uniqueness on a subarc.
Explain how a reversing peak might be invisible to an integral
against the radius variable.

\textbf{A52.} Compare the two large closures at a fixed diameter
cutoff. Only the large-square comparison permits self-intersections
during the deformation. Check the marked points when the endpoint
sectors have aperture exactly ninety degrees. In the final count,
track an ordered square meeting two open cells. Check also the
case of three global sectors, where every mark sees the whole curve.

In the relaxation of the angle test, examine the two neighbors of
a new ray point and the distance of the opposite vertex. Check the
order of the two approximation steps, first truncating at selected
circles and then interpolating a fixed truncation.

\subsection{Reproducing the finite examples}
From the square peg lab directory run
\begin{verbatim}
python3 envelope.py examples/envelope.json
python3 sectors.py examples/sectors.json --witness
python3 sweeps.py examples/sweeps.json --witness
\end{verbatim}
For the first example the net change is seven turns and both end
spans are zero. Avoiding a square would require strictly fewer than
$25/4$ turns. The second command gives the four marked vertices of
the polygon on the cover and the exact coordinates of an ordered
square. Compare the minimum separation with the distances obtained
by looking only at pairs of marked vertices. The last command checks
a cover that requires the order of the angular changes.
"""
    if name == "sweeps":
        body += r"""
\medskip
\subsection{Review guide for A53}
Compare the two endpoint orientations, keeping
chronological order even at the final endpoint. Check both the
single-ray case and the case where the supporting rays are parallel.
During the closure deformation check why configurations meeting
the open closing path cannot collapse.

"""
    if name == "treepath":
        body += r"""
\clearpage
\subsection{Review guide for A54–A57}
\textbf{A54.} The contact equation has two real components. Mark
its variables before adding the two further variables for a suffix
hit on a ray. On the prism boundary check which chart counts a
short square just once. Explain why the local weights in the product
calculation still make sense for an entire interval of contacts.

\textbf{A55.} Draw the three edges between the upper and lower
half-planes in the triple shape space. Check the action of cyclic
permutation on a reduced loop. During the deformation fixing the
three points, verify that the slit test stays open and closed on the
hit set, including the point of collinearity.

\textbf{A56.} Use the entire diagonal to fix the lift before splitting
the count at the missing corner. Explain why each signed partial
count has absolute value at most one and why an outward sum of two
has to use at least two classes. Check the homotopy relative to the
end embeddings in the argument for cyclic invariance.

\textbf{A57.} Draw the two cuts at the ends of a straight segment
and follow a positive loop around the segment from the side facing
the first vertex. Check the order of the two letters. Track a single
negative edge by translating the lifted line, then compare with the
sign from the free basis. In the collapse argument rotate each cut
while keeping it off the comparison diagonal. Verify the angular
intervals before applying the tangent disk inequality.

\subsection{Reproducing the examples}
Run these commands in the square peg lab directory.
\begin{verbatim}
python3 suffix.py examples/suffix.json --squares
python3 marked.py examples/marked.json --squares
python3 fiber.py examples/fiber.json
python3 treepath.py examples/treepath.json
\end{verbatim}
A54 has six contacts in two winding classes. A55 retains 29 of 30
short square labelings. At the first contact in A56 the ordinary
winding is two and just one of the two contributions has the empty
word. In A57 the first contact gives the cover figure. The crossing
words in path order are the identity, $d$, and $d^2$. Their three
steps lead from $dH$ to $d^{-2}H$.
"""
    if name == "observer":
        body += r"""
\clearpage
\subsection{Review guide for A60–A67}
\textbf{A60–A62.} Start with $D=A+i(B-A)$ and $C=B+i(B-A)$.
Check the orientation of the two signed-distance crossings. In
the mixed-degree prism, compare the time-coordinate signs before
and after inserting the fourth time in each slot. In the second
matrix of A62, see how the off-diagonal entries and the three-end
sum eliminate all noncyclic terms under the convex hypotheses.
For a single four-point lift, which deletion leaves each gap uncut?

\textbf{A63–A64.} Verify the three limiting integers in A64 (3),
then check each of the six substitutions. Why must the degree be
pulled back before imposing the integer test? Repeat the argument
for an even, nonzero winding. For the cover example the inside
circuit with negative sign has squared clearance $81/784$. Compare
that number with the error radius for the perturbed traversal.

\textbf{A65.} Check the open angular intervals at each boundary
target. Verify the two affine rotations on the five integers by
following the directions through a change of the first vertex.
In the exceptional negative orbit count the origin exactly once.
The example leaves just the common index three.

\textbf{A66.} In each of the two gap charts record which open arms
contain $A,B,D$ after omitting $C$. Identify the two assignments
ruled out by a height maximum. Check the height iteration and
the strict inequalities that follow from interior membership in
the suffix hull.

\textbf{A67.} Compare the intersection sign in the open solid
torus with the degree on a component of ordered pairs. Explain
why a separating surface has degree zero and why a nonseparating
one has degree of absolute value one. Check the angular balance
using a single interior point.

\subsection{Reproducing the examples}
Run the following commands in the square peg lab directory.
\begin{verbatim}
python3 orders.py examples/orders.json --all --squares
python3 supportarc.py examples/supportarc.json
python3 insertions.py examples/insertions.json
python3 transfer.py examples/transfer.json
python3 circuit.py examples/circuit.json
python3 common.py examples/common.json
python3 tips.py examples/tips.json --witness
python3 observer.py examples/observer.json
\end{verbatim}
"""

    if name == "secant":
        body += r"""
\clearpage
\subsection{Review guide for A68–A75}
\textbf{A68 and A71.} Check the orientation of entry through the
two-sided observer surface. On the product of two solid tori,
verify that the two hit conditions cannot coincide along a sufficiently
small inward perturbation of a compact square-free homotopy.
Distinguish the cancellations allowed in the combined list from
those in either projection. For the balance matrix, follow one
crossing through the two coordinate systems. Why does changing
the diagonal order reverse one degree sign?

\textbf{A72.} In the cover example, keep the six components separate.
Compare a signed entry at each red pair with its degree using the
two indicated time variables. Check compactness on the truncated
chronological simplex and the order of the limits. The label for
a strict component is assigned at positive collar width.

\textbf{A69 and A74.} At a single contact compare the floor of the
real strip direction with the integer in A65. Verify both angle
tables under transposition, including the turn added when a time
wraps. For the zero-defect parity identity, separate the two kinds
of nonzero supported tuple. Determine which sign the maximum
test has at each of the three kinds of single contact.

\textbf{A70, A73 and A75.} Follow the two exits from a rectangle
of prefixes. What changes if the third vertex is only in the
appropriate convex hull? In the oscillatory example check both
chords bracketing the added point. In A75 verify why the ray
cannot hit the closing segment and why the opposite step has
exactly the prescribed width. Check the strict excess at the
threshold in the tests.

\subsection{Reproducing the examples}
Run these commands from the square peg lab directory.
\begin{verbatim}
python3 itinerary.py examples/itinerary.json
python3 strip.py examples/strip.json
python3 tandem.py examples/tandem.json --witness
python3 balance.py examples/balance.json
python3 prism.py examples/prism.json
python3 stagger.py examples/stagger.json --witness
python3 bridge.py examples/bridge.json
python3 secant.py examples/secant.json --witness
\end{verbatim}
"""

    if name == "formal":
        body += r"""
\subsection{Reproducing the examples}
Run from the square peg lab directory.
\begin{verbatim}
python3 rightloop.py examples/rightloop.json
python3 packing.py examples/packing.json --witness
python3 localize.py examples/localize.json
python3 charged.py examples/charged.json
python3 formal.py examples/formal.json
\end{verbatim}
"""
    if name == "farthest":
        body += r"""
\subsection{Reproducing the examples}
Run from the square peg lab directory.
\begin{verbatim}
python3 route.py examples/route.json
python3 split.py examples/split.json
python3 confined.py examples/confined.json
python3 arcindex.py examples/arcindex.json
python3 faces.py examples/faces.json --witness
python3 three.py examples/three.json
python3 buried.py examples/buried.json
python3 farthest.py examples/farthest.json --witness
\end{verbatim}
"""

    if name == "threeinside":
        body += r"""
\subsection{Reproducing the examples}
Run from the square peg lab directory.
\begin{verbatim}
python3 crossarms.py examples/crossarms.json --witness
python3 color.py examples/color.json --witness
python3 onearm.py examples/onearm.json --witness
python3 shear.py examples/shear.json
python3 limitmap.py examples/limitmap.json
python3 armdegree.py examples/armdegree.json --witness
python3 onegap.py examples/onegap.json
python3 threeinside.py examples/threeinside.json
\end{verbatim}
"""

    if name == "arcends":
        body += r"""
\subsection{Reproducing the examples}
Run from the square peg lab directory.
\begin{verbatim}
python3 seam.py examples/seam.json
python3 potential.py examples/potential.json
python3 diagtimes.py examples/diagtimes.json
python3 outward.py examples/outward.json
python3 slitmarks.py examples/slitmarks.json --audit 3
python3 halfturn.py examples/halfturn.json
python3 shapearcs.py examples/shapearcs.json
python3 forbidden.py examples/forbidden.json
python3 arcends.py examples/arcends.json
\end{verbatim}
"""

    if name == "armmatch":
        body += r"""
\subsection{Run from the square peg lab directory}

\begin{verbatim}
python3 shortside.py examples/shortside.json --squares
python3 armmatch.py examples/armmatch.json --squares
\end{verbatim}
"""

    tex = work/(name+".tex")
    preamble = TEX
    if name == "raypair":
        preamble = preamble.replace(r"\begin{document}", r"\linespread{0.94}\begin{document}")
    if name == "quartercut":
        preamble = preamble.replace(r"\begin{document}", r"\usepackage{graphicx}\begin{document}")
        quarter_diagram(work/"chord.pdf")
        body += r"""
\subsection{The pair term on a circle}
On a unit circle take $\ell=1$ and $\theta_0=0$. The vertical side
$BC$ has horizontal coordinate $\pm\sqrt3/2$. Translate it one unit
to the left to get $AD$. Each picture contributes one to its own pair
count. The inscribed square side is $\sqrt2$, above the cut.

\noindent\includegraphics[width=\linewidth]{chord.pdf}
"""
    if name == "typetable":
        preamble = preamble.replace(r"\begin{document}", r"\usepackage{graphicx}\begin{document}")
        type_diagram(work/"type-orbits.pdf")
        body = body.replace(r"\subsection{7. An exact", r"\clearpage\subsection{7. An exact")
        body += r"""
\subsection{What cancels at this length?}
The twelve larger squares fall in three orbits of angular types.
The largest square in each group is drawn below. The seven in the first group
all have type $T_0$. In the middle group the representative with bits $0011$
has $\alpha=(-1,0,0,0)$ and $\beta=(0,0,0,0)$. The lone square in the last group
gives the signed entry above. Side lengths in the drawing are rounded.

\noindent\includegraphics[width=\linewidth]{type-orbits.pdf}
"""
    if name == "sharparc":
        preamble = preamble.replace(r"\begin{document}", r"\usepackage{graphicx}\begin{document}")
        sharp_diagram(work/"sharp-example.pdf")
        body += r"""
\newpage
\subsection{5. Two local checks}
Both pictures use $A=(0,0)$, $B=(100,0)$, $C=(100,100)$,
$D=(0,100)$ and $X=(25,100)$. The interior point is $(50,950)$.
Only the arc from $X$ to $C$ is drawn. The red triple has solid legs
and a dashed base. The exact squared ratios lie between $2$ and $9/4$.

\noindent\includegraphics[width=\linewidth]{sharp-example.pdf}

The trapezoid has exterior defects $(-1,-1)$. The adjusted first
point is $(225/16,225/4)$ and the other two are $A,C$. In the turn
example the defects are $(-3,1)$. The opposite ray at $A$ meets the
arc at $(-16,0)$. The selected triple is $A,B,(26,-251/4)$.
To keep endpoints rational the computation can move a short base
into $(s/k,s/\sqrt2)$ and take the lesser of $kb$ and the maximum
leg reached at $Y$. Both choices exceed $\sqrt2 b$ and are at least $s$.

\begin{verbatim}
python3 sharparc.py examples/sharparc.json --case trapezoid
python3 sharparc.py examples/sharparc.json --case sweep
python3 -m unittest -v test_sharparc
\end{verbatim}
"""
    if name == "lengthbins":
        preamble = preamble.replace(r"\begin{document}", r"\usepackage{graphicx}\begin{document}")
        length_diagram(work/"length-example.pdf")
        body += r"""
\subsection{7. An independent check on the six-vertex polygon}
Use the polygon on the cover with $o=(7,9)$ and $\ell=6/5$.
The squared clearance is $196/85$. The sixteen exterior contacts give
\[
 n=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
 (P_{-1}/2,Q_{-1})=(-1,0),\quad (P_0/2,Q_0)=(1,-1).
\]
The first entry is even and the first row has odd sum. The prediction
is at least one larger square in each of the two classes in (3).
An independent search gives the following examples, with lengths rounded.

\noindent\includegraphics[width=\linewidth]{length-example.pdf}

The twelve-vertex example from A118 at length $1/2$ tests the converse.
Its diagonal entries are $+1$ and the other two are $-1$. All the signed
rows in (4) vanish. The search still finds 76 larger squares.
Run the following from the lab directory.
\begin{verbatim}
python3 lengthbins.py examples/lengthbins.json --compare --details
python3 lengthbins.py examples/smallturn.json --compare
python3 -m unittest -v test_lengthbins
\end{verbatim}
"""
    if name == "mixedpair":
        preamble = preamble.replace(r"\begin{document}", r"\usepackage{graphicx}\begin{document}")
        mixed_diagram(work/"mixed-example.pdf")
        body += r"""
\subsection{7. A finite check of all four assignments}
The same nested triangles are used in all four drawings. The dark
vertices lie on the outer triangle and the teal vertices on the inner.
Each picture shows one largest square in its assignment. The signed
tables count all solutions in geometric clock order, with the two
diagonal labelings counted separately.

\noindent\includegraphics[width=\linewidth]{mixed-example.pdf}

The lab example splits the base of each triangle into four edges.
Use equal time per edge and cut at half a lap. The side windings are
both $+1$. With $o=(460,160)$, the two exterior classes in the
short-short side sector each give $-1$. The four exterior classes
for three inner vertices have degrees $+1,-1,-1,+1$ in row order.
Moving the point to $(800,200)$ changes these tables. The example
tests the computations on a fixed pair. It cannot test the assumed
absence of squares on the limiting Jordan curve.

\begin{verbatim}
python3 mixedpair.py examples/mixedpair.json --details
python3 -m unittest -v test_mixedpair
\end{verbatim}
"""
    if name == "graphends":
        preamble = preamble.replace(r"\begin{document}", r"\linespread{0.96}\begin{document}")
        preamble = preamble.replace(r"\parskip}{5pt", r"\parskip}{3pt")
        body += r"""
\subsection{6. An exact check with two controls}
The example uses the six vertices of A81 in order
\[
 (9,11),\ (9,4),\ (12,18),\ (5,9),\ (7,0),\ (7,2).
\]
The clock assigns one unit to each edge and six units to a lap.
Use $h=53/913344$ laps for the first test. Both side contacts have
forward windings $(1,1)$ and fail the test at $U$. Each of the ten
diagonal contacts has both changes at $P$ equal to $+\pi/4$.

At $h=8/29$ the diagonal count still vanishes. Two selected contacts
give opposite signs, each with lifted changes $\pi/4,-7\pi/4$.
At $h=13/29$ there is one selected side contact of sign $+1$.
The original support loop gives $S=0,D=1$. This polygon has squares,
so the counts need not transfer between loops.

Run these checks from the lab directory.
\begin{verbatim}
python3 graphends.py examples/graphends.json --details
python3 graphends.py examples/graphends.json --gap 8/29
python3 graphends.py examples/graphends.json --gap 13/29
python3 -m unittest -v test_graphends
\end{verbatim}
"""
    if name == "thirdtime":
        preamble = preamble.replace(r"\begin{document}", r"\usepackage{graphicx}\begin{document}")
        third_diagram(work/"third-example.pdf")
        body += r"""
\subsection{5. Crossing a square between two time cuts}
Use the exterior map $f(z)=z+1/(2z)$. Fix $A=E_q=(-3+4i)/5$.
Let $B=E_s$ move from $(-99+20i)/101$ to $(-99-20i)/101$
through $-1$. The equation $Y=f(Bz)$ gives
\[
           \frac{1}{2z^2}=
      -\frac{B-A-i(A-1)}{B^{-1}-A^{-1}-i(A^{-1}-1)} .
\]
The right side has modulus strictly between zero and $1/2$ throughout.
Thus every third time in this strip has two exterior roots and there are
no entries on the original boundary.

\noindent\includegraphics[width=\linewidth]{third-example.pdf}

Each picture uses a direct similarity taking $R$ to zero and $X$ to one.
The two roots are related by central symmetry and have identical normalized
pictures. At the middle time $|z|^2=3/2$. The two cuts give $N^+=2$ and
$N^+=0$. Equation (2) counts $+2$ labelled squares, both from the same
geometric square. The tool uses rational bounds over the whole time strip
and verifies the two endpoint windings by certified chord replacements.

\begin{verbatim}
python3 thirdtime.py examples/thirdtime.json
python3 -m unittest -v test_thirdtime
\end{verbatim}
"""
    if name == "levelgap":
        body += r"""
\subsection{6. Check on a polygonal annulus}
The polygon on the cover is the inner boundary. The outer boundary has
the same number of vertices. Triangulate each strip of edge time $t$ and
height $a$ along $a=t$. Extend the vertex positions affinely in each triangle.
At fixed gap $13/29$ the two residual signs on each choice of triangles
come from two affine functions. The tool solves for their common zeros
and reads the sign of the determinant. Heights below are rounded.
\[
\begin{array}{rcrcc}
 a &\text{order}&\text{sign}&\text{nonzero defects}&(n,j,c)\\\hline
 0.08521&RXYH&-1&\text{none}&(0,0,0)\\
 0.30494&RHXY&+1&A_0=-1&(0,-1,0)\\
 0.53098&RYXH&-1&A_2=-1&(0,0,0)\\
 0.60925&RXYH&+1&\text{none}&(0,0,0)\\
 0.78585&RXYH&+1&\text{none}&(0,0,0)
\end{array}
\]
The boundary tables from A117 give the same difference.
\[
\begin{array}{crrr}
 (n,j,c)&\text{inner}&\text{outer}&\text{level sum}\\\hline
 (-1,0,0)&1&1&0\\
 (0,-1,0)&0&-1&1\\
 (0,0,0)&-2&-2&0
\end{array}
\]
\begin{verbatim}
python3 levelgap.py examples/levelgap.json --details
python3 -m unittest -v test_levelgap
\end{verbatim}
"""
    if name == "smallturn":
        body += r"""
\subsection{6. Two lengths on the cover polygon}
Use $O=(3,1)$, of depth $4/5$. At length $1/10$, all six exterior contacts
have radial reading zero. Formula (5) gives side at least $1/10$.
At length $1/2$, fifteen contacts at $(0,0,0)$ have signed sum $+1$.
One contact at $(1,0,0)$ has sign $-1$. The weighted sum is $-1$.

An independent enumeration finds one geometric square between the
two lengths. Its four labellings give $-1$ at $(0,0,0)$ and $+1$ at
$(1,0,0)$ in (6). The short clock rule gives weighted sum $-2$ at
length $1/2$, so it cannot be substituted in the radial size test.

\begin{verbatim}
python3 smallturn.py examples/smallturn.json --from-length 1/10
python3 -m unittest -v test_smallturn
\end{verbatim}
"""
    if name == "phasevolume":
        preamble = preamble.replace(r"\begin{document}", r"\linespread{0.95}\begin{document}")
        preamble = preamble.replace(r"\parskip}{5pt", r"\parskip}{3pt")
    if name == "fourdepth":
        preamble = preamble.replace(r"\begin{document}", r"\linespread{0.95}\begin{document}")
        preamble = preamble.replace(r"\parskip}{5pt", r"\parskip}{3pt")
        preamble = preamble.replace(r"\begin{document}", r"\usepackage{graphicx}\begin{document}")
        depth_diagram(work/"distances.pdf")
        body += r"""
\subsection{8. An exact check of the volume element}
\noindent\includegraphics[width=\linewidth]{distances.pdf}

The polygon has width two at the observer.
Near the displayed square the four distances in order are
\[
 -tz_2-1,\quad 5+z_2-tz_1,\quad 5+z_2+(1-t)z_1,\quad -(1-t)z_2-1 .
\]
Differentiating the normalized first three gives determinant $-3/64$.
This checks one local sign. The global integer needs every preimage.

The lab example uses the polygon from A115. It recovers the square
from its nearest edges and four squared distances. Two examples with
the same angle tuple have opposite Jacobian signs.

\begin{verbatim}
python3 fourdepth.py examples/fourdepth.json --details
python3 -m unittest -v test_fourdepth
\end{verbatim}
"""
    if name == "sideflux":
        preamble = preamble.replace(r"\begin{document}", r"\usepackage{graphicx}\begin{document}")
        sideflux_diagram(work/"sideflux-example.pdf")
        body += r"""
\subsection{7. One polygon, two checks}
\noindent\includegraphics[width=\linewidth]{sideflux-example.pdf}

The box of width $1/100$ about $O$ has one selected root over every
observer in it. Its balance remains between $1/2$ and $2/3$.
The 16 terms of (6) sum to $1/10000$, giving degree $+1$.

Independently, over all slider times at $O$, the signed counts on
each face are $+1$ for $(0,0,0,-1)$ and zero for $(0,0,0,0)$.
Moving the slider to $1/2$ empties the gate and leaves these two
counts unchanged. A single term need not give the full sum (3).

\begin{verbatim}
python3 sideflux.py examples/sideflux.json --details --faces
python3 -m unittest -v test_sideflux
\end{verbatim}
"""
    if name == "twogreen":
        preamble = preamble.replace(r"\begin{document}", r"\linespread{0.965}\begin{document}")
        preamble = preamble.replace(r"\parskip}{5pt", r"\parskip}{3pt")
        body += r"""
\subsection{5. Three exact calculations on a polygon}
Take the polygon $(0,0),(8,0),(8,6),(5,3),(0,6)$ and the diagonal
test with
\[
 B=(13/4,15/4)\times(9/4,11/4),\qquad G=(2,5)\times(-4,-1).
\]
The following calculations give the same signed area.
\begin{itemize}
\item At $P=(11/3,23/9)$ the only selected pair of clocks in edge
units is $(7/9,5/36)$. It contributes $-1$, giving $-|B|=-1/4$.
\item Integrating on the clipped original edge pairs gives $-1/4$.
\item On the box boundaries the nonzero terms in (5) are
$5/8,-1/16,-3/4,-1/16$, with sum $-1/4$.
\end{itemize}
Changing $G$ to $(6,9)\times(0,4)$ gives degree $+1$.
\begin{verbatim}
python3 twogreen.py examples/twogreen.json --details
python3 -m unittest -v test_twogreen
\end{verbatim}
"""
    if name == "squareflux":
        flux_diagram(work/"translations.pdf")
        body = body.replace("There is also a formula involving", r"\newpage There is also a formula involving")
        preamble = preamble.replace(r"\begin{document}", r"\usepackage{graphicx}\begin{document}")
        body += r"""
\subsection{5. Comparing two exact calculations}
Take the polygon with vertices $(0,0),(7,0),(7,2),(4,2),(4,5),(0,5)$
in that order. The direction is $(3/5,4/5)$ and the side has length
one. Each outline is the region of translations $p$ for which one
particular corner lies in the polygon. The original polygon is
outlined in dark blue.

\includegraphics[width=\linewidth]{translations.pdf}

The two boundary fluxes are $291/25$ and $841/50$. Their difference
is $259/50$, exactly half the shaded area on the right.
At cutoff zero both fluxes equal the whole polygon area, $26$.

\begin{verbatim}
python3 squareflux.py examples/squareflux.json --details
python3 -m unittest -v test_squareflux
\end{verbatim}
"""
    if name == "areaprofile":
        body += r"""
\subsection{Reproducing the recursion}
\begin{verbatim}
python3 areaprofile.py examples/areaprofile.json --details
python3 -m unittest -v test_areaprofile
\end{verbatim}
The inputs are the closed area divided by $\pi$ and rational upper
bounds on squared circumradius on twelve equal angular cells.
The missing cells cover angles from 75 to 105 degrees.
The output is a conditional bound somewhere in this interval.
"""
    if name == "sight":
        sight_diagram(work/"observer-sides.pdf")
        preamble = preamble.replace(r"\begin{document}", r"\usepackage{graphicx}\begin{document}")
        body += r"""
\subsection{7. The same observer on two exterior sides}
Keep $O=(3,1)$ fixed. Each red square has three vertices on the
boundary and its fourth vertex $R$ outside. The darker red side
from $U$ to $R$ passes through $O$.

\includegraphics[width=\linewidth]{observer-sides.pdf}

Both contacts have zero consecutive windings about $R$. In the second
panel the direction to $O$ at $U$ differs from its principal reading
relative to $UP$ by one negative turn.

The checker finds nine exterior hits. Four pass both tests, five pass
just one. It also finds nine hits on the interior face. Moving $O$ to
$(2,0)$ gives six exterior and four interior hits. Only the two face
degrees at the same observer are being checked here. This polygon
has squares elsewhere.

\subsection{Reproducing the observer test}
\begin{verbatim}
python3 sight.py examples/sight.json --details
python3 -m unittest -v test_sight
\end{verbatim}
"""
    if name == "splitpole":
        pole_diagram(work/"pole.pdf")
        preamble = preamble.replace(r"\begin{document}", r"\usepackage{graphicx}\begin{document}")
        body += r"""
\subsection{6. One interval with cancelling windings}
Keep the original names in both panels. On the fourth leg fix $Q=(0,4)$.
The clock of $U$ increases from $114/13$ to $19/2$. At the left endpoint
$P$ enters the shaded domain. At the right endpoint $R$ enters it.
Between them $P$ stays strictly inside and $R$ strictly outside.

\includegraphics[width=\linewidth]{pole.pdf}

At the first hit the windings about $R$ are $(1,-1)$. At the second hit,
read the boundary triangle in order $Q,R,U$ with $P$ inside. At the
new right vertex $R$ the two boundary rays alone pass the test. The
intervening ray to $P$ has an extra turn. The same pair $(1,-1)$
therefore contributes to the correction on both sides of (3).

The example has two exterior hits with nonzero winding pair, the
other one carrying $(0,-1)$. Both have positive sign. Counting the
sum alone gives one, and retaining both windings gives $D=2$.
Squares elsewhere on the polygon do not affect this local comparison.

\subsection{Reproducing the comparison}
\begin{verbatim}
python3 splitpole.py examples/splitpole.json --details
python3 -m unittest -v test_splitpole test_outside test_route
\end{verbatim}
"""
    if name == "arcends":
        preamble = preamble.replace(r"\begin{document}", r"\linespread{0.96}\begin{document}")
        for start in ("By the definition of", "Some component of", r"\subsection{5. Removing", "For example suppose"):
            body = body.replace(start, r"\clearpage " + start)
    if name == "shapearcs":
        preamble = preamble.replace(r"\begin{document}", r"\linespread{0.96}\begin{document}")
        for start in ("It is real and greater", "Each shape arc without", "In fact, in each"):
            body = body.replace(start, r"\clearpage " + start)
    if name == "halfturn":
        preamble = preamble.replace(r"\begin{document}", r"\linespread{0.965}\begin{document}")
        for start in (r"\subsection{2. A clock", "The full preimage of such",
                      r"\subsection{4. One family", r"\subsection{5. Three gaps"):
            body = body.replace(start, r"\clearpage " + start)
    if name == "slitmarks":
        for start in (r"\subsection{1. A slit", r"\subsection{3. Additional",
                      r"\subsection{4. Rotation", r"\subsection{5. From"):
            body = body.replace(start, r"\clearpage " + start)
    if name == "outward":
        preamble = preamble.replace(r"\begin{document}", r"\linespread{0.975}\begin{document}")
        for start in (r"\subsection{1. Two words", "Here is the continuation detail",
                      r"\subsection{4. Keeping", "The remaining point", "Any nonzero endpoint"):
            body = body.replace(start, r"\clearpage " + start)
    if name == "diagtimes":
        body = body.replace("In fact the signed degrees balance",
                            r"\clearpage In fact the signed degrees balance")
    if name == "potential":
        for start in (r"\subsection{1. The potential", "Use the support", r"\subsection{3. When",
                      r"\subsection{4. Consequences", r"\subsection{6. Two times"):
            body = body.replace(start, r"\clearpage " + start)
    if name == "seam":
        for start in ("Consequently two readings", "For each component use the readings",
                      r"\subsection{8. All intervals", r"\subsection{9. When"):
            body = body.replace(start, r"\clearpage " + start)
    if name == "onegap":
        preamble = preamble.replace(r"\begin{document}", r"\linespread{0.975}\begin{document}")
        for start in (r"\subsection{1. Empty", r"\subsection{3. A single",
                      "Suppose two gaps", r"\subsection{6. Where"):
            body = body.replace(start, r"\clearpage " + start)
    if name == "armdegree":
        body = body.replace("If (2) fails", r"\clearpage If (2) fails")
        body = body.replace("Close each long leg", r"\clearpage Close each long leg")
        body = body.replace(r"\subsection{5. A cycle", r"\clearpage\subsection{5. A cycle")
    if name == "onearm":
        body = body.replace(r"\subsection{4. A graph", r"\clearpage\subsection{4. A graph")
    if name == "shear":
        body = body.replace(r"\subsection{5. A slope", r"\clearpage\subsection{5. A slope")
    if name == "formal":
        body = body.replace(r"\subsection{7. Scope", r"\clearpage\subsection{7. Scope")
        body = body.replace(r". The \(z\) subsequence", r".\par The \(z\) subsequence")
    if name in {"packing", "confined", "faces"}:
        preamble = preamble.replace(r"\begin{document}", r"\linespread{0.945}\begin{document}")
        preamble = preamble.replace(r"\parskip}{5pt", r"\parskip}{3pt")
    if name == "buried":
        body = body.replace(r"\subsection{7. Same-arc", r"\clearpage\subsection{7. Same-arc")
    if name == "farthest":
        body = body.replace(r"\subsection{5. Quantitative", r"\clearpage\subsection{5. Quantitative")
    if name == "orders":
        preamble = preamble.replace(r"\begin{document}", r"\linespread{0.965}\begin{document}")
    if name == "common":
        body = body.replace(r"\subsection{7. A geometric", r"\clearpage\subsection{7. A geometric")
    if name == "shells":
        shell_diagram(work/"annulus.pdf")
        preamble = preamble.replace(r"\begin{document}", r"\usepackage{graphicx}\begin{document}")
        body += r"""
\clearpage
\subsection{Review guide for A58–A59}
\textbf{A58.} Check the side of each of the three lifted lines
containing the tail of the outward probe. Why does the preferred
suffix hit have to be farther out than the side hit? In the
four-state table, which entry guarantees that the missing corner
lies in the Jordan interior? Check why the converse can fail in
the example.

\textbf{A59.} In the incoming case, draw the two ends of the
passage beyond the corner. Check how comparing each radius with
that of the last point locates the center inside the hull. Follow
the loop in the space of intervals as one endpoint moves at a time.
Why does one short labeling per orbit still contribute at gap $1/2$
when the limiting curve has some small distinguished squares?

\includegraphics[width=\linewidth]{annulus.pdf}

\subsection{Reproducing the examples}
\begin{verbatim}
python3 chambers.py examples/chambers.json
python3 shells.py examples/shells.json --witness
\end{verbatim}
In the first example the preferred side hit and suffix hit on the
diagonal have parameters $3/10$ and $31/100$. A suffix hit at $1/5$
belongs to a different lift.

The second example gives a squared side bound of $1/26$. The
minimizing times in the chord calculation are $34/13$ and $47/13$
in edge units. The search gives a square of side $20$. At gap $13/16$
the independent A56 test confirms its word is empty.
"""
    if r"\begin{longtable}" in body:
        preamble = preamble.replace(r"\begin{document}", r"""
\usepackage{array,booktabs,calc,longtable}
\begin{document}""")
    tex.write_text(preamble+body+"\n"+r"\end{document}")
    job = subprocess.run(["pdflatex","-no-shell-escape","-interaction=nonstopmode",
                          "-halt-on-error",tex.name], cwd=work, stdout=subprocess.PIPE, text=True)
    if job.returncode:
        raise RuntimeError(job.stdout[-1800:])
    for line in job.stdout.splitlines():
        if "Overfull" in line:
            print(name,line)
    return tex.with_suffix(".pdf")


def line(c, x, y, text, size, font="Helvetica", color=INK):
    c.setFont(EMBED.get(font,font), size)
    c.setFillColor(color)
    c.drawString(x,y,text)


def rule(c, y):
    c.setLineWidth(.65)
    c.setStrokeColor("#B6CAC9")
    c.line(66,y,546,y)


def frame(c, id_, title, number):
    line(c,66,753,"SQUARE PEG LAB     /     "+id_,9,"Helvetica-Bold",TEAL)
    line(c,401,753,"RESEARCH    /    PROOF DRAFT",9,"Helvetica-Bold",RUST)
    rule(c,741)
    rule(c,48)
    line(c,66,31,title,9)
    line(c,523,31,f"{number:02d}",10,"Helvetica-Bold",TEAL)


def example(c):
    # Interpolate an increasing lift through the exact square in squared radius.
    pts = [(.98,.14),(.30,.82),(-.38,.14),(.30,-.54)]
    knots = [(0,-.65)]
    for j,(x,y) in enumerate(sorted(pts,key=lambda p:p[0]**2+p[1]**2)):
        angle = atan2(y,x)/tau
        knots.append((x*x+y*y,angle+int(knots[-1][1]-angle+2)))
    knots.append((1.17,knots[-1][1]+.64))
    def xy(x,y):
        return 417+104*x,475+104*y
    path = c.beginPath()
    path.moveTo(*xy(0,0))
    for (u,a),(v,b) in zip(knots,knots[1:]):
        for k in range(1,451):
            t = k/450
            r = (u+(v-u)*t)**.5
            theta = tau*(a+(b-a)*t)
            path.lineTo(*xy(r*cos(theta),r*sin(theta)))
    c.setLineWidth(1.2)
    c.setStrokeColor(TEAL)
    c.drawPath(path)
    c.setStrokeColor(RUST)
    c.setLineWidth(1.7)
    c.setFillColor("white")
    for a,b in zip(pts,pts[1:]+pts[:1]):
        c.line(*xy(*a),*xy(*b))
    for p in pts:
        c.circle(*xy(*p),3.4,fill=1)
    c.setFillColor(INK)
    c.circle(*xy(0,0),2.1,fill=1,stroke=0)


def cover(c, starts):
    frame(c,"A9 – A11","InauguralSystems / math     ·     For mathematical review",1)
    line(c,65,691,"When does winding",34,"Helvetica-Bold")
    line(c,65,651,"force a square?",34,"Helvetica-Bold")
    line(c,67,620,"Three arguments about inscribed squares on plane curves",14,"Times-Italic",TEAL)
    example(c)
    line(c,66,563,"PROPOSED RESULT",9,"Helvetica-Bold",TEAL)
    lines = [
        "Consider a simple closed curve built",
        "from finitely many radial arms and",
        "Liouville regular arcs. A radial arm",
        "meets each circle about its endpoint",
        "once within its radius range.",
        "",
        "The draft argues that such curves",
        "contain a square, even if the angle",
        "reverses arbitrarily. A11 lets the",
        "radius reverse under extra bounds."]
    for j,t in enumerate(lines):
        line(c,66,540-16*j,t,12.5,"Times-Roman")
    line(c,303,346,"An example constructed through four vertices.",9,"Times-Italic")
    line(c,303,333,"Its center is (0.30, 0.14) and its circumradius is 0.68.",8,"Times-Italic")
    rule(c,312)
    for j,(title,subtitle) in enumerate([
        ("An isolated burst of winding","Compare two neighboring ranges of squared radius."),
        ("Growth on a radial arm","Iterate the comparison and bound the accumulated angle."),
        ("Controlled returns","Match times when several points share the same radius.")]):
        y=282-j*52
        line(c,66,y,f"A{j+9}",12,"Helvetica-Bold",TEAL)
        line(c,112,y,title,12,"Helvetica-Bold")
        line(c,112,y-16,subtitle,11,"Times-Roman")
        line(c,520,y,f"{starts[j]:02d}",11,"Helvetica-Bold",TEAL)
    rule(c,138)
    line(c,66,115,"WHAT REMAINS OPEN",9,"Helvetica-Bold",RUST)
    line(c,66,94,"The drafts need independent review. They give no reduction of an arbitrary Jordan curve",12,"Times-Roman")
    line(c,66,78,"to the pieces treated here. Computations in the lab check only finite examples.",12,"Times-Roman")


def continuation_cover(c, starts):
    from fractions import Fraction
    from json import loads
    from endpoint import check
    frame(c, "A12 – A18", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 65, 691, "Winding and inscribed squares", 31, "Helvetica-Bold")
    line(c, 67, 662, "Radial returns and boundary angles on Jordan curves", 15, "Times-Italic", TEAL)
    line(c, 66, 618, "TWO APPROACHES", 9, "Helvetica-Bold", TEAL)
    for j, t in enumerate([
        "A12–A14 follow the curve as it returns",
        "to a circle. They give conditions on",
        "arcs that can be joined to form a curve",
        "containing an inscribed square.",
        "",
        "A15–A18 work on the whole curve.",
        "They use winding at boundary points",
        "to control the area integrals of smooth",
        "approximations. These conditions also",
        "give rectangles of every shape."]):
        line(c, 66, 596-16*j, t, 12.5, "Times-Roman")
    data = loads((ROOT/"examples"/"endpoint.json").read_text())
    result = check(data)
    p = list(map(Fraction, result["first_hit"]["point"]))

    def xy(q):
        return 431+15.5*float(q[0]), 545+15.5*float(q[1])

    c.setStrokeColor(TEAL)
    c.setLineWidth(1.35)
    for a, b in zip(data["arc"], data["arc"][1:]):
        c.line(*xy(a), *xy(b))
    c.setStrokeColor(INK)
    c.setDash(3, 2)
    c.line(*xy(data["arc"][-1]), *xy(data["arc"][0]))
    c.setDash()
    c.setStrokeColor(RUST)
    c.setLineWidth(1.9)
    c.line(*xy(data["z"]), *xy(p))
    c.setFillColor(RUST)
    for q in [data["z"], p]:
        c.circle(*xy(q), 3, stroke=0, fill=1)
    line(c, 322, 445, "A15   /   Winding number "+str(result["endpoint_winding"]), 10, "Helvetica-Bold", TEAL)
    line(c, 322, 429, "The ray from the observer stops at the first hit.", 10, "Times-Italic")
    rule(c, 406)
    for j, (title, subtitle) in enumerate([
            ("Count inner passages", "Two starting radii give disjoint time intervals."),
            ("Sum the passage costs", "Use bounded variation across shrinking bands."),
            ("Compare equal radii", "Order target radii independently of visit times."),
            ("Read winding at two ends", "Transfer lifted angles to interior approximations."),
            ("Test individual circles", "Shift the center to the first visit."),
            ("Keep one center fixed", "Sum the small scales at one boundary point."),
            ("Estimate harmonic measure", "Relate large winding to short parameter arcs.")]):
        y = 382-37*j
        line(c, 66, y, f"A{j+12}", 11, "Helvetica-Bold", TEAL)
        line(c, 107, y, title, 11.5, "Helvetica-Bold")
        line(c, 107, y-14, subtitle, 11, "Times-Roman")
        line(c, 520, y, f"{starts[j]:02d}", 11, "Helvetica-Bold", TEAL)
    rule(c, 124)
    line(c, 66, 104, "SCOPE", 9, "Helvetica-Bold", RUST)
    line(c, 66, 85, "Each argument has additional hypotheses and awaits independent review. The general", 12, "Times-Roman")
    line(c, 66, 69, "square peg problem remains open here. A12–A14 build on the earlier volume A9–A11.", 12, "Times-Roman")



PASSAGES = (("passages", "Squares between two passages"),
            ("variation", "Signed area and variation"),
            ("elliptic", "Thin elliptical turns"),
            ("nested", "Nested ellipses"),
            ("returncost", "Areas of returns"),
            ("thinspiral", "A limit to annular extraction"),
            ("signed", "Signed returns on selected subarcs"))


def passage_cover(c, starts):
    """Proof draft. Use the exact A19 data and a direct four-segment witness."""
    from fractions import Fraction as F
    from json import loads
    from passages import check
    from search import search

    frame(c, "A19 – A25", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 65, 691, "Squares between winding arcs", 31, "Helvetica-Bold")
    line(c, 67, 660, "Area estimates, moving ellipses and a limit to annular tests", 15, "Times-Italic", TEAL)
    data = loads((ROOT/"examples"/"passages.json").read_text(), parse_float=F)
    lower, upper = data["lower"], data["upper"]
    report = check(data)
    found = search(dict(Q=lower, T=upper, P1=upper, P2=lower))
    square = next(item["vertices"] for item in found["squares"]
                  if F(item["vertices"]["X"][0])+F(item["vertices"]["Y"][0]) == 2*F(12099, 707))

    def xy(pt):
        return 66+15*float(F(pt[0])), 523+15*float(F(pt[1]))

    for slab in report["slabs"]:
        a, b = slab["slab"]
        c.setFillColor("#E8F3F1")
        c.rect(xy((a, 0))[0], 494, 15*float(b-a), 125, stroke=0, fill=1)
        line(c, xy((slab["x"], 0))[0]-4, 478, str(slab["x"]), 9, "Helvetica-Bold", TEAL)
    for path, color in [(upper, TEAL), (lower, INK)]:
        c.setLineWidth(1.6)
        c.setStrokeColor(color)
        for a, b in zip(path, path[1:]):
            c.line(*xy(a), *xy(b))
    c.setStrokeColor(RUST)
    c.setLineWidth(1.55)
    c.setFillColor("white")
    for a, b in zip("XWYZ", "WYZX"):
        c.line(*xy(square[a]), *xy(square[b]))
    for p in square.values():
        c.circle(*xy(p), 3.2, stroke=1, fill=1)
    line(c, 66, 446, "A19   /   Exact polygonal example", 10, "Helvetica-Bold", TEAL)
    line(c, 66, 427, "The shaded slabs mark the three tests. The middle gap exceeds both end bounds by at least", 11, "Times-Roman")
    line(c, 66, 412, "19/8. An independent search found the orange square at horizontal center 12099/707.", 11, "Times-Roman")
    rule(c, 393)
    for j, ((_, name), summary) in enumerate(zip(PASSAGES, [
            "Transport a plane of zero action and use Brouwer degree.",
            "Close each excursion from a line and sum the individual areas.",
            "Select two short windows while allowing the phase to reverse.",
            "Use area growth to bound motion of the centers and axes.",
            "Allow multiple visits to each possible corner line in A19.",
            "Build a thin spiral with large signed areas and squares on every tail.",
            "Use cancellation when the absolute area bound in A23 is infinite."])):
        y = 369-35*j
        line(c, 66, y, f"A{j+19}", 11, "Helvetica-Bold", TEAL)
        line(c, 107, y, name, 11.5, "Helvetica-Bold")
        line(c, 107, y-15, summary, 11, "Times-Roman")
        line(c, 520, y, f"{starts[j]:02d}", 11, "Helvetica-Bold", TEAL)
    rule(c, 123)
    line(c, 66, 103, "SCOPE", 9, "Helvetica-Bold", RUST)
    line(c, 66, 84, "These drafts give sufficient conditions and test one proposed implication. They await", 12, "Times-Roman")
    line(c, 66, 68, "independent review. The square peg problem for arbitrary Jordan curves remains open here.", 12, "Times-Roman")


SECTIONS = (("slices", "Variation on parallel lines"),
            ("cancellation", "Cancellation on each side"),
            ("depth", "Deeply nested excursions"),
            ("sections", "Counting jumps at each height"),
            ("crosscuts", "A countable test for regularity"),
            ("chains", "Finite chains on two paths"),
            ("convex", "Symmetric convex bodies"),
            ("width", "Thin convex bodies in moving frames"))


def sections_cover(c, starts):
    """Proof draft. Compare three interior paths in the same notched polygon."""
    from fractions import Fraction as F
    from json import loads
    from crosscuts import check

    frame(c, "A26 – A33", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 65, 694, "Signed area and inscribed squares", 28, "Helvetica-Bold")
    line(c, 66, 664, "Parallel sections, interior paths and turns on thin convex boundaries", 15, "Times-Italic", TEAL)
    data = loads((ROOT/"examples"/"crosscuts.json").read_text(), parse_float=F)
    result = check(data)
    assert result["verified"] and result["same_increment"]
    c.setLineJoin(1)
    c.setLineCap(1)

    def draw(path, color, thickness):
        c.setLineWidth(thickness)
        c.setStrokeColor(color)
        for a, b in zip(path, path[1:]):
            c.line(*xy(a), *xy(b))

    for i, (beta, row) in enumerate(zip(data["crosscuts"], result["crosscuts"], strict=True)):
        def xy(pt):
            return 80+170*i+19*float(F(pt[0])), 521+19*float(F(pt[1]))
        arc = [beta[0], *data["polygon"][4:6], beta[-1]]
        patch = c.beginPath()
        patch.moveTo(*xy(arc[0]))
        for pt in arc[1:]+beta[-2::-1]:
            patch.lineTo(*xy(pt))
        patch.close()
        c.setFillColor("#FAE0D1")
        c.drawPath(patch, stroke=0, fill=1)
        draw(data["polygon"]+data["polygon"][:1], INK, 1.3)
        draw(arc, TEAL, 2.6)
        draw(beta, RUST, 1.7)
        for pt in (beta[0], beta[-1]):
            c.setFillColor("white")
            c.setStrokeColor(TEAL)
            c.circle(*xy(pt), 2.7, stroke=1, fill=1)
        formula = f'{row["crosscut_integral"]}  -  {row["signed_area"]}  =  {row["increment"]}'
        c.setFont(EMBED.get("Helvetica-Bold", "Helvetica-Bold"), 11)
        c.setFillColor(INK)
        c.drawCentredString(137+170*i, 498, formula.replace("-", "−"))

    line(c, 66, 469, "A30   /   Three paths, one boundary increment", 10, "Helvetica-Bold", TEAL)
    line(c, 66, 451, "Follow the teal arc from right to left. The same two endpoints can be joined by each orange path.", 11, "Times-Roman")
    line(c, 66, 436, "Subtracting the shaded area from its integral of y dx gives the same value for the arc each time.", 11, "Times-Roman")
    rule(c, 417)
    for j, ((_, name), summary) in enumerate(zip(SECTIONS, [
            "Sum height differences between successive visits to a line.",
            "Allow opposite jumps to offset one another before taking a bound.",
            "Locate an obstruction in every direction near one boundary point.",
            "Keep only jumps that straddle the observer, then integrate.",
            "Read an increment using a path inside the Jordan domain.",
            "Force a square by comparing heights after finitely many steps.",
            "Handle both a vertical end face and a long taper.",
            "Use the whole section height when the two slopes differ."], strict=True)):
        y = 393-33*j
        line(c, 66, y, f"A{j+26}", 11, "Helvetica-Bold", TEAL)
        line(c, 106, y, name, 11.5, "Helvetica-Bold")
        line(c, 106, y-14, summary, 11, "Times-Roman")
        line(c, 520, y, f"{starts[j]:02d}", 11, "Helvetica-Bold", TEAL)
    rule(c, 129)
    line(c, 66, 107, "SCOPE", 9, "Helvetica-Bold", RUST)
    line(c, 66, 88, "These arguments require independent review. The last two assume a path follows the", 12, "Times-Roman")
    line(c, 66, 72, "boundaries of nested convex bodies. The general square peg problem remains open here.", 12, "Times-Roman")


LIMITS = (("directions", "Square directions on limiting bodies"),
          ("geodesics", "Signed integrals on radial tails"),
          ("neck", "Four paths through a neck"),
          ("conjugate", "Squared distances and harmonic conjugates"),
          ("gates", "Long paths on both sides"),
          ("primitives", "All limiting primitives"),
          ("folds", "Three crossings of a strip"),
          ("lifts", "Winding near a nonconvex loop"))


def limits_cover(c, starts):
    """Proof draft. Plot three exact endpoint witnesses from the clipped square."""
    from fractions import Fraction as F
    from json import loads
    from directions import check

    frame(c, "A34 – A41", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 65, 694, "Squares near a limiting curve", 28, "Helvetica-Bold")
    line(c, 66, 664, "Winding paths, sharp angle bounds and signed area along rough curves", 15, "Times-Italic", TEAL)
    data = loads((ROOT/"examples"/"directions.json").read_text(), parse_float=F)
    result = check(data)
    assert result["covered"] == [[0, F(1, 3)], [F(1, 2)]*2, [F(2, 3), 1]]
    c.setLineJoin(1)
    c.setLineCap(1)
    for j, piece in enumerate(result["cover"]):
        def xy(p):
            return 85+169*j+26*float(p[0]), 525+26*float(p[1])

        endpoint = piece["endpoints"][int(j == 0)]
        x, y = endpoint["center"]
        u, v = endpoint["diagonal"]
        vertices = [(x+u, y+v), (x-v, y+u), (x-u, y-v), (x+v, y-u)]
        for pts, color, weight in ((result["polygon"], INK, 1.4), (vertices, TEAL, 2.1)):
            c.setLineWidth(weight)
            c.setStrokeColor(color)
            for a, b in zip(pts, pts[1:]+pts[:1]):
                c.line(*xy(a), *xy(b))
        c.setStrokeColor(RUST)
        c.setLineWidth(1.25)
        c.line(*xy(vertices[2]), *xy(vertices[0]))
        for p in vertices:
            c.setFillColor("white")
            c.setStrokeColor(TEAL)
            c.circle(*xy(p), 2.6, stroke=1, fill=1)
        c.setFont(EMBED.get("Helvetica-Bold", "Helvetica-Bold"), 10)
        c.setFillColor(INK)
        c.drawCentredString(137+169*j, 501, f"t = {v/(u+v)}")

    line(c, 66, 469, "A34   /   A gap in the directions of inscribed squares", 10, "Helvetica-Bold", TEAL)
    line(c, 66, 451, "The orange diagonal is parallel to (1 − t, t). Clip one corner of the outer square as shown.", 11, "Times-Roman")
    line(c, 66, 436, "All three directions shown occur, but no inscribed square has t strictly between 1/3 and 1/2.", 11, "Times-Roman")
    rule(c, 417)
    for j, ((_, name), summary) in enumerate(zip(LIMITS, [
            "Use a missing direction to force a square along two turns.",
            "Compare geodesic subarcs with short paths to the boundary.",
            "Compute the least horizontal reach that guarantees a square.",
            "Test a boundary integral using a continuous harmonic conjugate.",
            "Measure how far a detour must travel between nearby endpoints.",
            "Classify the choices by the area carried on the trace.",
            "Find the sharp angle sum and construct square-free graphs.",
            "Transfer an odd count from a closed curve to an open path."], strict=True)):
        y = 393-33*j
        line(c, 66, y, f"A{j+34}", 11, "Helvetica-Bold", TEAL)
        line(c, 106, y, name, 11.5, "Helvetica-Bold")
        line(c, 106, y-14, summary, 11, "Times-Roman")
        line(c, 520, y, f"{starts[j]:02d}", 11, "Helvetica-Bold", TEAL)
    rule(c, 129)
    line(c, 66, 107, "SCOPE", 9, "Helvetica-Bold", RUST)
    line(c, 66, 88, "The proofs need independent review. The winding arguments leave open the case of", 12, "Times-Roman")
    line(c, 66, 72, "a limiting loop with a family of squares moving all the way around it.", 12, "Times-Roman")


LEVELS = (("offsets", "Winding around two different centers"),
          ("anchored", "Detours in disjoint annuli"),
          ("occupancy", "Trace area and closed integrals"))


def levels_cover(c, starts):
    """Proof draft. Draw the exact square found on the two offset paths."""
    from fractions import Fraction as F
    from json import loads
    from math import sqrt
    from offsets import check

    frame(c, "A42 – A44", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 65, 694, "Winding, distance and trace area", 28, "Helvetica-Bold")
    line(c, 66, 664, "Three arguments on the geometry of a Jordan curve", 15, "Times-Italic", TEAL)
    data = loads((ROOT/"examples"/"offsets.json").read_text(), parse_float=F)
    result = check(data, witness=True)
    witness = result["witness"]
    assert result["status"] == "certified" and witness["meets_bound"]

    def xy(pt):
        return 193+54*float(F(pt[0])), 475+54*float(F(pt[1]))
    c.setLineJoin(1)
    c.setLineCap(1)
    for level, color in zip(data["levels"], [TEAL, INK], strict=True):
        c.setLineWidth(1.55)
        c.setStrokeColor(color)
        for a, b in zip(level["path"], level["path"][1:]):
            c.line(*xy(a), *xy(b))
        c.setFillColor(color)
        c.circle(*xy(level["center"]), 2.6, stroke=0, fill=1)
    c.setLineWidth(2.1)
    c.setStrokeColor(RUST)
    vertices = [witness["vertices"][j] for j in "ABCD"]
    for p, q in zip(vertices, vertices[1:]+vertices[:1]):
        c.line(*xy(p), *xy(q))
    c.setFillColor("white")
    for p in vertices:
        c.circle(*xy(p), 3.2, stroke=1, fill=1)
    side = sqrt(float(F(witness["side_squared"])))
    line(c, 328, 597, "A42    /    Two winding paths", 12, "Helvetica-Bold", TEAL)
    for i, sentence in enumerate([
            "Each path turns one and a half times.",
            "The dots mark centers 0.9 apart.",
            "The paths stay within 0.045 of circles",
            "with radii 1 and 2 respectively.",
            "",
            "The orange square uses two adjacent",
            "corners on each path. Exact arithmetic",
            "gives zero residual in all four equations."]):
        line(c, 328, 571-16*i, sentence, 12, "Times-Roman")
    line(c, 328, 421, f"Side length    {side:.4f}   (rounded)", 11, "Helvetica-Bold", RUST)
    rule(c, 381)
    for j, ((_, name), lines) in enumerate(zip(LEVELS, [
        ("Construct two parallel chords using the center displacement.",
         "Bound the angular range of an arc following nested disks."),
        ("Select two boundary points that force long paths to every outside point.",
         "Check the example where a single starting point fails."),
        ("Determine the fraction of boundary area captured by smooth approximations.",
         "Compare convergence of closed integrals with convergence along subarcs.")], strict=True)):
        y = 349-71*j
        line(c, 66, y, f"A{42+j}", 11, "Helvetica-Bold", TEAL)
        line(c, 106, y, name, 12.5, "Helvetica-Bold")
        for k, sentence in enumerate(lines):
            line(c, 106, y-19-15*k, sentence, 11.5, "Times-Roman")
        line(c, 520, y, f"{starts[j]:02d}", 11, "Helvetica-Bold", TEAL)
    rule(c, 144)
    line(c, 66, 120, "SCOPE", 9, "Helvetica-Bold", RUST)
    line(c, 66, 98, "These proofs need independent review. The length bounds in A43 have yet to yield", 12, "Times-Roman")
    line(c, 66, 82, "the two circular passages required in A42, or a square by another argument.", 12, "Times-Roman")


SPIRALS = (("plateau", "Winding between two radial changes"),
           ("lacunary", "A square-free spiral with large signed area"),
           ("attachment", "Attaching spirals at a straight tip"),
           ("homothety", "Two homothetic convex levels"),
           ("interleaved", "Two interleaved spirals with opposite exits"),
           ("nowhere", "Preserving the squares on a perturbed curve"))


def spirals_cover(c, starts):
    """Proof draft. Draw the initial triangle and its unique square in A50."""
    from fractions import Fraction as F
    from json import loads
    from nowhere import check

    frame(c, "A45 – A50", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 65, 699, "Spirals and inscribed squares", 30, "Helvetica-Bold")
    line(c, 66, 670, "When winding forces a square and when a spiral can avoid one", 15, "Times-Italic", TEAL)
    data = loads((ROOT/"examples"/"obtuse.json").read_text(), parse_float=F)
    result = check(data, inventory=True)
    square, = result["inventory"]["squares"]
    assert result["status"] == "certified" and result["inventory"]["finite_list_complete"]

    def xy(pt):
        return 306+114*float(F(pt[0])), 518+114*float(F(pt[1]))
    c.setLineJoin(1)
    c.setLineCap(1)
    corners = [square["vertices"][j] for j in "XZYW"]
    for points, color in [(data["polygon"], INK), (corners, RUST)]:
        c.setStrokeColor(color)
        c.setLineWidth(1.9)
        for a, b in zip(points, points[1:]+points[:1]):
            c.line(*xy(a), *xy(b))
    c.setFillColor("white")
    for p in corners:
        c.circle(*xy(p), 3.1, stroke=1, fill=1)
    left, right = result["slot"]["cuts"]
    c.setLineWidth(4)
    c.setStrokeColor(TEAL)
    c.line(*xy(left), *xy(right))
    line(c, 66, 484, "A50    /    Exactly one square", 11, "Helvetica-Bold", RUST)
    line(c, 66, 462, "The triangle has base 4 and height 1. Its only square has side 4/5. The short green interval", 12, "Times-Roman")
    turns = result["slot"]["turns"]
    line(c, 66, 446, f"marks a place for a {turns:,}-turn spiral pair. The four square vertices stay fixed.", 12, "Times-Roman")
    rule(c, 420)
    for j, ((_, name), sentence) in enumerate(zip(SPIRALS, [
        "Separate four angular windows by controlling the two end portions.",
        "Compare the distances from the largest radius to its two neighbors.",
        "Keep the new tip away from every old triple that completes a square.",
        "Identify the exceptional role of a disk centered at the origin of scaling.",
        "Use the time shift to separate heights, then check the final connector.",
        "Protect a large integral on every open interval through an infinite sequence of edits."
    ], strict=True)):
        y = 395-45*j
        line(c, 66, y, f"A{45+j}", 11, "Helvetica-Bold", TEAL)
        line(c, 106, y, name, 12, "Helvetica-Bold")
        line(c, 106, y-16, sentence, 11, "Times-Roman")
        line(c, 520, y, f"{starts[j]:02d}", 11, "Helvetica-Bold", TEAL)
    rule(c, 132)
    line(c, 66, 111, "SCOPE", 9, "Helvetica-Bold", RUST)
    line(c, 66, 92, "These drafts need independent review. The square-free examples are open arcs.", 12, "Times-Roman")
    line(c, 66, 76, "Whether every Jordan curve inscribes a square remains open.", 12, "Times-Roman")


SECTORS = (("envelope", "Winding around moving centers"),
           ("sectors", "Endpoint sectors and square parity"),
           ("sweeps", "Endpoint directions with large clockwise sweeps"))


def sectors_cover(c, starts):
    """Proof draft. Plot an exact square on the example with four marks."""
    from fractions import Fraction as F
    from json import loads
    from sectors import sectors

    frame(c, "A51 – A53", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 65, 698, "Two ways to force a square", 30, "Helvetica-Bold")
    line(c, 66, 669, "Moving disks and a parity argument for closed curves", 15, "Times-Italic", TEAL)
    data = loads((ROOT/"examples"/"sectors.json").read_text(), parse_float=F)
    result = sectors(data, witness=True)
    assert result["passes"] and result["square"]
    polygon = data["polygon"]
    corners = [result["square"]["vertices"][j] for j in "XZYW"]

    def xy(pt):
        return 76+24*float(F(pt[0])), 425+24*float(F(pt[1]))
    c.setLineJoin(1)
    c.setLineCap(1)
    for points, color in [(polygon, INK), (corners, RUST)]:
        c.setStrokeColor(color)
        c.setLineWidth(1.9)
        for a, b in zip(points, points[1:]+points[:1]):
            c.line(*xy(a), *xy(b))
    c.setFillColor("white")
    for p in corners:
        c.circle(*xy(p), 3.1, stroke=1, fill=1)
    c.setFillColor(TEAL)
    for j in result["marks"]:
        c.circle(*xy(polygon[j]), 4, stroke=0, fill=1)

    line(c, 349, 613, "A52    /    Four marks", 12, "Helvetica-Bold", TEAL)
    for k, sentence in enumerate([
            "Seen from any green mark, the",
            "whole polygon fits in a right angle.",
            "Each edge takes one unit of time.",
            "",
            "The least gap between marks is two.",
            "At that separation the closest pair",
            "lies inside two edges.",
            "",
            "The orange square comes from an",
            "independent search on the polygon."]):
        line(c, 349, 588-15*k, sentence, 12, "Times-Roman")
    line(c, 349, 427, "Squared side bound     "+result["side_lower_bound_squared"],
         11, "Helvetica-Bold", RUST)
    rule(c, 385)
    for j, ((_, name), lines) in enumerate(zip(SECTORS, [
            ("Compare the two sides of a radius interval with concentrated winding.",
             "Freezing the center bounds the net change in angle."),
            ("Combine even local counts on overlapping arcs to force an ordered",
             "square with vertices separated in traversal time."),
            ("Allow a larger sweep in one direction by following the points in order.",
             "The two supporting rays may now point in different directions.")], strict=True)):
        y = 359-71*j
        line(c, 66, y, f"A{51+j}", 11, "Helvetica-Bold", TEAL)
        line(c, 106, y, name, 12.5, "Helvetica-Bold")
        for k, sentence in enumerate(lines):
            line(c, 106, y-19-15*k, sentence, 11.5, "Times-Roman")
        line(c, 520, y, f"{starts[j]:02d}", 11, "Helvetica-Bold", TEAL)
    rule(c, 151)
    line(c, 66, 130, "SCOPE", 9, "Helvetica-Bold", RUST)
    line(c, 66, 110, "These drafts require geometric hypotheses. The exact computations support the", 12, "Times-Roman")
    line(c, 66, 94, "examples. The proofs need independent review and the general question remains open.", 12, "Times-Roman")


CONTACTS = (("suffix", "Right triangles with prescribed suffix winding"),
            ("marked", "Marking the four triples of a square"),
            ("fiber", "The whole diagonal fixes a four-point lift"),
            ("treepath", "The crossing words form a path in a tree"),
            ("chambers", "Where is the missing corner relative to the lifted disk?"),
            ("shells", "A square from tests on outer annuli"))


def contacts_cover(c, starts):
    """Proof draft. Show the three outward crossings at the first A57 contact."""
    from fractions import Fraction as F
    from json import loads
    from fiber import check
    from variation import restrict

    frame(c, "A54 – A59", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 65, 697, "Tracking the missing corner", 31, "Helvetica-Bold")
    line(c, 66, 670, "Winding, crossing order and the square peg problem", 16, "Times-Italic", TEAL)
    data = loads((ROOT/"examples"/"treepath.json").read_text(), parse_float=F)
    row = check(data)["contacts"][0]
    polygon = [tuple(map(F, p)) for p in data["polygon"]]
    n = len(polygon)
    s, t = row["time_pairs"][0]
    arc = [p for _, p in restrict(polygon*2, [n*t, n*(s+F(data["gap"]))])]
    a, b, x, d = [row["sample"][i] for i in "abcd"]
    assert (a, b, x, d) == ((0, 0), (10, 0), (10, 10), (0, 10))
    hits = [h for h in row["hits"] if h["probe"] == "A" and h["zone"] == "outward"]
    assert [h["word"] for h in hits] == ["", "d", "dd"]

    def xy(p):
        return 153+9*float(p[0]), 435+9*float(p[1])

    c.setLineJoin(1)
    c.setLineCap(1)
    for points, color, width in [(polygon+[polygon[0]], "#899EA6", 1.1),
                                 (arc, TEAL, 2.2), ([a, b, x, d, a], INK, 1.25)]:
        c.setStrokeColor(color)
        c.setLineWidth(width)
        for start, end in zip(points, points[1:]):
            c.line(*xy(start), *xy(end))
    c.setStrokeColor(RUST)
    c.setLineWidth(1)
    c.setDash([3, 3])
    c.line(*xy(x), *xy((22, 22)))
    c.setDash()
    c.setFillColor(RUST)
    for h in hits:
        p = 10*(1+h["t_endpoints"][0])
        c.circle(*xy((p, p)), 3.1, fill=1, stroke=0)
    for letter, p, dx, dy in [("A", a, -6, -16), ("B", b, -4, -16),
                              ("C", x, -13, -12), ("D", d, -14, -2)]:
        color = RUST if letter == "C" else INK
        c.setFillColor("white" if letter == "C" else INK)
        c.setStrokeColor(color)
        c.setLineWidth(1.6)
        c.circle(*xy(p), 3.5, fill=1, stroke=1)
        u, v = xy(p)
        line(c, u+dx, v+dy, letter, 10, "Helvetica-Bold", color)

    line(c, 366, 609, "A57    /    Three crossings", 12, "Helvetica-Bold", TEAL)
    for k, sentence in enumerate([
            "A, B and D lie on the polygon.",
            "The open circle at C completes",
            "their square.",
            "",
            "Follow the green arc from B to D.",
            "It crosses the ray from C three",
            "times, all in the same direction.",
            "",
            "The tree records each crossing",
            "as a separate step. Their signs",
            "sum to the winding number."]):
        line(c, 366, 587-15*k, sentence, 12, "Times-Roman")
    rule(c, 396)
    for j, ((_, name), sentence) in enumerate(zip(CONTACTS, [
            "Count contacts at a fixed gap and compare with short square labelings.",
            "Follow the order of turns around each pair of vertices.",
            "Determine the reference crossing from the arc between B and D.",
            "Order the nonzero counts and constrain their behavior near collapse.",
            "Test all three arcs for a second passage inside the hull of the first.",
            "Obtain a side bound while allowing arbitrary turns in each central disk."], strict=True)):
        y = 373-44*j
        line(c, 66, y, f"A{54+j}", 10.5, "Helvetica-Bold", TEAL)
        line(c, 106, y, name, 13, "Helvetica-Bold")
        line(c, 106, y-16, sentence, 11.5, "Times-Roman")
        line(c, 520, y, f"{starts[j]:02d}", 11, "Helvetica-Bold", TEAL)
    rule(c, 116)
    line(c, 66, 93, "A59 gives a sufficient condition for an ordered square. The general question remains open.",
         11.5, "Times-Roman")
    line(c, 66, 76, "All six drafts need independent mathematical review.", 11.5, "Times-Italic", RUST)


ORDERS = (("orders", "Interior contacts in a fixed traversal order"),
          ("supportarc", "Convex constraints on interior contact degrees"),
          ("insertions", "Signed square counts by insertion arc"),
          ("transfer", "Transferring a contact degree between gaps"),
          ("circuit", "A square from a circuit of comparison points"),
          ("common", "A common winding index for two completed corners"),
          ("tips", "A square from height reversals at two tips"),
          ("observer", "Two components covering the whole interior"))


def orders_cover(c, starts):
    """Proof draft. Draw three stages of the A64 comparison circuit."""
    from fractions import Fraction as F
    from json import loads
    from circuit import check

    frame(c, "A60 – A67", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 65, 698, "Circuits and inscribed squares", 30, "Helvetica-Bold")
    line(c, 66, 671, "From signed contact counts to tests on the Jordan interior", 16,
         "Times-Italic", TEAL)
    data = loads((ROOT/"examples"/"circuit.json").read_text())
    row = check(data)["tests"][1]
    polygon = data["polygon"]
    assert row["clearance_squared"] == F(81, 784)
    line(c, 66, 633, "A64    /    Three stages of one comparison circuit", 11, "Helvetica-Bold", TEAL)

    c.setLineJoin(1)
    c.setLineCap(1)
    for j, step in enumerate((0, 4, 10)):
        t, a, b, x, y = row["sample"][step]
        clock = (t % 1)*len(polygon)
        assert clock.denominator == 1
        u = polygon[int(clock)]
        pts = [u, (a, b), (x, y)]

        def xy(z):
            return 72+166*j+17.2*float(z[0]), 501+17.2*float(z[1])

        for shape, border, color in [(polygon, INK, "#F1F5F5"), (pts, TEAL, "#B8DEDA")]:
            path = c.beginPath()
            path.moveTo(*xy(shape[0]))
            for p in shape[1:]:
                path.lineTo(*xy(p))
            path.close()
            c.setStrokeColor(border)
            c.setFillColor(color)
            c.setLineWidth(1.3)
            c.drawPath(path, fill=1, stroke=1)
        for k, point in enumerate(pts):
            c.setFillColor([RUST, TEAL, TEAL][k])
            c.circle(*xy(point), 3.3, fill=1, stroke=0)
    line(c, 66, 473, "The red point follows the boundary. The two green points stay inside and form a",
         12.5, "Times-Roman")
    line(c, 66, 457, "right isosceles triangle with it. The circuit tolerates a uniform error below 9/56.",
         12.5, "Times-Roman")
    rule(c, 436)
    for j, ((_, name), sentence) in enumerate(zip(ORDERS, [
            "Compare six orders of squares with the two ways to reach the boundary.",
            "Identify a vertex that must stay off every supporting line.",
            "Recover signed contributions that cancel in the interior count.",
            "Move two comparison points to isolate one of the three gaps.",
            "Turn a closed path of comparison points into a square and a size bound.",
            "Follow a family of chords whose added corners have equal winding.",
            "Estimate the reversals each arm would need near a pointed end.",
            "Evaluate component degrees at a single interior observer."], strict=True)):
        y = 414-39*j
        line(c, 66, y, f"A{60+j}", 10.5, "Helvetica-Bold", TEAL)
        line(c, 106, y, name, 12.5, "Helvetica-Bold")
        line(c, 106, y-15, sentence, 11.3, "Times-Roman")
        line(c, 520, y, f"{starts[j]:02d}", 11, "Helvetica-Bold", TEAL)
    rule(c, 110)
    line(c, 66, 89, "These eight arguments need independent review. The general question remains open.",
         12, "Times-Italic", RUST)


DIAGONALS = (("itinerary", "Reading the observer cycles along a moving side"),
             ("strip", "Equal harmonic measures in a prescribed order"),
             ("tandem", "Simultaneous prefix comparisons at two pointed ends"),
             ("balance", "A balance law on strict diagonals"),
             ("prism", "Three contact counts on one strict diagonal component"),
             ("stagger", "Staggered peaks and the need for an actual third contact"),
             ("bridge", "Reading the side cut on diagonal components"),
             ("secant", "Equal horizontal steps on opposite arms"))


def diagonals_cover(c, starts):
    """Proof draft. One transposition pair in A72's exact pentagon."""
    from json import loads
    import prism

    frame(c, "A68 – A75", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 65, 697, "Sides and diagonals", 31, "Helvetica-Bold")
    line(c, 66, 669, "Contact counts and geometric tests for inscribed squares", 16,
         "Times-Italic", TEAL)
    data = loads((ROOT/"examples"/"prism.json").read_text())
    result = prism.check(data)
    poly = data["polygon"] + data["polygon"][:1]
    hits = [h for h in result["hits"] if h["component"] == 0]
    assert [(h["gap"], h["entry"]) for h in hits] == [("x", 1), ("z", -1), ("y", 1)]
    line(c, 66, 634, "A72    /    One component, three half-lap tests", 11, "Helvetica-Bold", TEAL)
    c.setLineCap(1)
    c.setLineJoin(1)
    for j, hit in enumerate(hits):
        u, _, q = hit["times"]
        pts = [prism._at(poly,t) for t in hit["times"]] + [prism._right(poly,(u,q),-1)]

        def xy(p):
            return 78+167*j+15.2*float(p[0]), 506+15.2*float(p[1])

        for shape, border, color in [(poly, INK, "#F2F5F6"), (pts, TEAL, "#CDE9E6")]:
            path = c.beginPath()
            path.moveTo(*xy(shape[0]))
            for p in shape[1:]:
                path.lineTo(*xy(p))
            path.close()
            c.setStrokeColor(border)
            c.setFillColor(color)
            c.setLineWidth(1.3)
            c.drawPath(path, fill=1, stroke=1)
        a,b = [(0,1), (1,2), (0,2)][j]
        c.setStrokeColor(RUST)
        c.setLineWidth(2.3)
        c.line(*xy(pts[a]), *xy(pts[b]))
        for i, p in enumerate(pts):
            c.setFillColor(RUST if i in (a,b) else TEAL)
            c.circle(*xy(p), 3.2, fill=1, stroke=0)
        label = ["Side UP    /    +1", "Side PQ    /    –1", "Diagonal UQ    /    +1"][j]
        line(c, 90+164*j, 482, label, 10.5, "Helvetica-Bold", RUST)
    line(c, 66, 456, "The red endpoints are half a lap apart. The signed counts add to +1 here and to –1",
         12, "Times-Roman")
    line(c, 66, 441, "on the component with reversed diagonals. Combining the two hides the obstruction.",
         12, "Times-Roman")
    rule(c, 425)
    for j, ((_, title), desc) in enumerate(zip(DIAGONALS, [
            "Retain the order of two lists of boundary crossings on every side loop.",
            "Find a strict family with both interior points on one arc of a disk chart.",
            "Compare the two initial portions of the arms at a common level.",
            "Use an interior loop to constrain the signed counts at a single observer.",
            "Track three prescriptions as a right vertex approaches the boundary.",
            "Separate exact contacts from conditions on convex hulls.",
            "Relate the parity on sides to a test on diagonals.",
            "Compare secants with the same horizontal width on two folded arms."], strict=True)):
        y = 403-38*j
        line(c, 66, y, f"A{68+j}", 10.5, "Helvetica-Bold", TEAL)
        line(c, 106, y, title, 12.5, "Helvetica-Bold")
        line(c, 106, y-15, desc, 11.4, "Times-Roman")
        line(c, 520, y, f"{starts[j]:02d}", 11, "Helvetica-Bold", TEAL)
    rule(c, 105)
    line(c, 66, 83, "These arguments need independent review. The general question remains open.",
         12, "Times-Italic", RUST)



ANGLES = (("rightloop", "A quarter turn pairs the two leg counts"),
          ("packing", "Packing opposing falls across an entire interval"),
          ("localize", "The obstruction to crossing a boundary arc"),
          ("charged", "Only two angular sheets can carry observer degree"),
          ("formal", "A signed control for the diagonal parity"))

MARKS = (("route", "The parity question on one loop of chords"),
         ("split", "Three fixed right angles and a diameter"),
         ("confined", "One charged component over two buried arcs"),
         ("arcindex", "Locating a square from the split counts"),
         ("faces", "Sweeping opposite faces of the hull"),
         ("three", "Three squares from three acute sectors"),
         ("buried", "Both arms at the support separating two buried vertices"),
         ("farthest", "Two winding counts at changes of farthest point"))


def _index_rows(c, starts, selection, first, descriptions):
    rule(c, 425)
    step = 308/len(selection)
    for j, ((_, title), desc) in enumerate(zip(selection, descriptions, strict=True)):
        y = 402-step*j
        line(c, 66, y, f"A{first+j}", 10.5, "Helvetica-Bold", TEAL)
        line(c, 106, y, title, 12, "Helvetica-Bold")
        line(c, 106, y-15, desc, 11.4, "Times-Roman")
        line(c, 520, y, f"{starts[j]:02d}", 11, "Helvetica-Bold", TEAL)
    rule(c, 102)
    line(c, 66, 81, "The general square peg problem remains open. These drafts need independent review.",
         12, "Times-Italic", RUST)


def _closed_shape(c, points, color, border):
    path = c.beginPath()
    path.moveTo(*points[0])
    for p in points[1:]:
        path.lineTo(*p)
    path.close()
    c.setStrokeColor(border)
    c.setFillColor(color)
    c.setLineWidth(1.4)
    c.drawPath(path, fill=1, stroke=1)


def angles_cover(c, starts):
    """Proof draft. Three positions on A76's verified interior loop."""
    from fractions import Fraction
    from json import loads
    import rightloop

    frame(c, "A76 – A80", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 65, 696, "Interior turns and boundary arcs", 27, "Helvetica-Bold")
    line(c, 66, 666, "Which contacts can carry nonzero degree?", 16, "Times-Italic", TEAL)
    data = loads((ROOT/"examples"/"rightloop.json").read_text())
    report = rightloop.check(data)
    points = data["polygon"]
    loop = report["loop"]["sample"]
    line(c, 66, 626, "A76    /    Perpendicular segments with equal lengths", 11, "Helvetica-Bold", TEAL)
    c.setLineJoin(1)
    for j in range(3):
        time, a, b, u, v = loop[len(loop)*j//3]
        clock = (time % 1)*len(points)
        i = int(clock)
        pivot = tuple(Fraction(x)+(clock-i)*(y-x) for x, y in
                      zip(points[i], points[(i+1) % len(points)]))

        def xy(p):
            return 91+j*165+15.5*float(p[0]), 485+15.5*float(p[1])

        _closed_shape(c, [xy(p) for p in points], "#EDF5F4", INK)
        c.setLineWidth(2)
        c.setStrokeColor(TEAL)
        for target in [(a, b), (u, v)]:
            c.line(*xy(pivot), *xy(target))
            c.setFillColor(TEAL)
            c.circle(*xy(target), 3, fill=1, stroke=0)
        c.setFillColor(RUST)
        c.circle(*xy(pivot), 3.8, fill=1, stroke=0)

    line(c, 66, 457, "The red point travels along the boundary. Both green points stay inside throughout", 12, "Times-Roman")
    line(c, 66, 442, "the circuit. The example uses a rational polygon and exact straight segments.", 12, "Times-Roman")
    _index_rows(c, starts, ANGLES, 76, [
        "Use an interior loop to separate the two leg counts from the diagonal count.",
        "Add the drops on disjoint intervals of an opposing arm.",
        "Decide when two comparison points can travel across a prescribed arc.",
        "Restrict the winding numbers of components with nonzero degree.",
        "Check a formal example where the diagonal term is odd."])


def marks_cover(c, starts):
    """Proof draft. Each of A86's assignments on the same nonconvex polygon."""
    from fractions import Fraction
    from json import loads
    import three

    frame(c, "A81 – A88", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 65, 697, "Locating inscribed squares", 30, "Helvetica-Bold")
    line(c, 66, 666, "Parity, supporting lines and three marked arcs", 16, "Times-Italic", TEAL)
    data = loads((ROOT/"examples"/"three.json").read_text())
    report = three.check(data)["triples"][0]
    poly = data["polygon"]
    line(c, 66, 630, "A86    /    Three different squares on one curve", 11, "Helvetica-Bold", TEAL)
    c.setLineJoin(1)
    c.setLineCap(1)
    for j, row in enumerate(report["assignments"]):
        assert row["degree"] == -1
        pts = [tuple(map(Fraction, pair)) for pair in row["points"]]

        def xy(p):
            return 74+j*165+11.2*float(p[0]), 490+11.2*float(p[1])

        _closed_shape(c, [xy(p) for p in poly], "#F2F5F6", INK)

        _closed_shape(c, [xy(p) for p in pts], "#CDE9E6", TEAL)
        outline = [xy(p) for p in poly]
        c.setLineWidth(1.3)
        for i, point in enumerate(outline):
            c.setStrokeColor(RUST if i//3 == j else INK)
            c.line(*point, *outline[(i+1) % len(poly)])
        for i, p in enumerate(pts):
            c.setFillColor(RUST if i < 2 else TEAL)
            c.circle(*xy(p), 3.1, fill=1, stroke=0)
    line(c, 66, 456, "Each red arc contains two consecutive vertices of the indicated square. The other", 12, "Times-Roman")
    line(c, 66, 441, "two vertices lie on separate arcs. The general theorem allows irregular arcs.", 12, "Times-Roman")
    _index_rows(c, starts, MARKS, 81, [
        "Read the open statement and the short argument that makes it sufficient.",
        "Use a diameter and a third point to separate right-angle contacts.",
        "Restrict two projections when two angular tests fail.",
        "Test the order of the marked arcs hit by a square.",
        "Detect switches during a sweep across the faces of the convex hull.",
        "Prove one square for each arc assignment under an angle condition.",
        "Bound the length and variation of two arms at a common support.",
        "Compare signed counts as the farthest point changes."])



EXCHANGE = (("crossarms", "Exchanging two endpoints along complementary arcs"),
            ("color", "Changing color on each arm of a diameter"),
            ("onearm", "Two marks with information on just one arm"),
            ("shear", "A square from one graph at each of two marks"),
            ("limitmap", "Graph arms at the closed 45-degree bound"),
            ("armdegree", "Counting right angles on each arm separately"),
            ("onegap", "One gap for all bad diagonal counts"),
            ("threeinside", "One arc for all three bad vertices"))


def exchange_cover(c, starts):
    """Proof draft. Two regions with opposite windings in A89."""
    from fractions import Fraction
    from json import loads
    import crossarms

    frame(c, "A89 – A96", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 65, 696, "Exchanging the ends of a chord", 27, "Helvetica-Bold")
    line(c, 66, 666, "Two marked points and the bad diagonal count", 16, "Times-Italic", TEAL)
    data = loads((ROOT/"examples"/"crossarms.json").read_text())
    report = crossarms.check(data, witness=True)
    assert [r["difference"] for r in report["differences"]] == [-1, 1]
    c.setLineJoin(1)
    c.setLineCap(1)
    line(c, 66, 632, "A89    /    The local contributions cancel", 11, "Helvetica-Bold", TEAL)

    def chart(p):
        return 87 + 104*float(p[0]), 498 + 104*float(p[1])

    c.setLineWidth(0.6)
    c.setStrokeColor("#A2B4BC")
    c.rect(87, 498, 104, 104)
    for row, color in zip(report["schedules"], (TEAL, RUST)):
        pts = [chart(p) for p in row["nodes"]]
        c.setLineWidth(1.8)
        c.setStrokeColor(color)
        for a, b in zip(pts, pts[1:]):
            c.line(*a, *b)
    line(c, 74, 550, "t", 12, "Times-Italic")
    line(c, 137, 484, "s", 12, "Times-Italic")
    for j, (row, color) in enumerate(zip(report["differences"], (TEAL, RUST))):
        sample = row["witness"]
        c.setFillColor(color)
        c.circle(*chart(sample["pair"]), 3.3, fill=1, stroke=0)
        line(c, 115+j*50, 511+j*55, "−1" if j == 0 else "+1", 11, "Helvetica-Bold", color)

        def xy(p):
            return 266+166*j+8*float(p[0]), 562+8*float(p[1])

        _closed_shape(c, [xy(p) for p in data["polygon"]], "#F2F5F6", INK)
        corners = sample["square"]["vertices"]
        pts = [xy(tuple(map(Fraction, corners[k]))) for k in "XZYW"]
        _closed_shape(c, pts, "#D3EDE9" if j == 0 else "#F9E0D0", color)
        outline = [xy(p) for p in data["polygon"]]
        c.setStrokeColor(INK)
        c.setLineWidth(1.1)
        for a, b in zip(outline, outline[1:] + outline[:1]):
            c.line(*a, *b)
        c.setFillColor(color)
        for pt in pts:
            c.circle(*pt, 2.8, fill=1, stroke=0)
        line(c, 255+166*j, 481, "Winding −1" if j == 0 else "Winding +1", 11,
             "Helvetica-Bold", color)

    line(c, 66, 457, "Two paths in the square of arc times give the same total. The dots locate two pairs",
         12, "Times-Roman")
    line(c, 66, 442, "of times in different regions. Each pair determines a side of the square shown in its color.",
         12, "Times-Roman")
    _index_rows(c, starts, EXCHANGE, 89, [
        "Find a connected family that every exchange path must meet.",
        "Compare the signed counts on the two arms and on cycles of marked chords.",
        "Use limiting directions or a straight segment at each of two marks.",
        "Use an area-preserving map for a Lipschitz graph on one arm at each mark.",
        "Extend the graph argument to equality when inverse images can be intervals.",
        "Count the contacts on each arm and cancel those between different arms.",
        "Confine the bad diagonal contribution to a single open arc.",
        "Test all three opposite counts by moving two contacts inside."])


COLLAPSE = (("seam", "The order of collapse times"),
            ("potential", "The angular labels of a required charge"),
            ("diagtimes", "Where the charged components meet the diagonal"),
            ("outward", "Outward hits above a strict side"),
            ("slitmarks", "Pure powers on the two boundary arcs"),
            ("halfturn", "A balanced family of inscribed parallelograms"),
            ("shapearcs", "Paths of shapes from the square"),
            ("forbidden", "Unavailable angles at marked points"),
            ("arcends", "Where the shape tests concentrate"))


def collapse_cover(c, starts):
    """Proof draft. The two UP readings in the A97 example."""
    from json import loads
    import seam

    frame(c, "A97 – A105", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 65, 696, "Where the contacts collapse", 27, "Helvetica-Bold")
    line(c, 66, 667, "Boundary arcs, angular labels and families of inscribed parallelograms", 16, "Times-Italic", TEAL)
    data = loads((ROOT/"examples"/"seam.json").read_text())
    r = seam.check(data)["reversal"]
    assert r["shift_second"] == 0
    line(c, 66, 623, "A97    /    Two incompatible side readings", 11, "Helvetica-Bold", TEAL)
    for y, label in [(460, "Gap 0"), (568, "Gap 1")]:
        line(c, 70, y-4, label, 12, "Helvetica-Bold")
        c.setStrokeColor("#8EA9AD")
        c.setLineWidth(.75)
        c.line(133, y, 531, y)
    for key, color in [("first", TEAL), ("second", RUST)]:
        entry = r[key]
        assert entry["pair"] == "UP"
        lo, hi = entry["lower"], entry["upper"]
        x, y = 161+840*float(lo-1), 161+840*float(hi-1)
        c.setStrokeColor(color)
        c.setLineWidth(2)
        c.line(x, 460, y, 568)
        for u, v, t, offset in [(x, 460, lo, -19), (y, 568, hi, 11)]:
            c.setFillColor(color)
            c.circle(u, v, 3, fill=1, stroke=0)
            line(c, u-10, v+offset, str(t), 11, "Helvetica-Bold", color)
    rule(c, 416)
    for i, txt in enumerate([
            "The horizontal coordinate is the time of P, lifted to the real line. Each segment joins the",
            "limits of a proposed component as the gap from U to P approaches zero and one.",
            "The endpoints reverse order. Any two connections must meet, yet the same ordered side",
            "would determine the same square and put both contacts in a single component."]):
        line(c, 66, 388-i*16, txt, 12, "Times-Roman")
    rule(c, 306)
    for j, (_, title) in enumerate(COLLAPSE):
        y = 288-21*j
        line(c, 66, y, f"A{97+j}", 10.5, "Helvetica-Bold", TEAL)
        line(c, 106, y, title, 12, "Helvetica-Bold")
        line(c, 520, y, f"{starts[j]:02d}", 11, "Helvetica-Bold", TEAL)
    rule(c, 102)
    line(c, 66, 81, "The general square peg problem remains open. These drafts need independent review.",
         12, "Times-Italic", RUST)



TIPS = (("shortside", "One radius at each tip"),
        ("armmatch", "Matching opposite arms at one tip"))


def tips_cover(c, starts):
    """Draw the exact two-arm square from the A106 example."""
    from fractions import Fraction as F
    from json import loads
    import shortside

    frame(c, "A106 – A107", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 65, 696, "Squares with two vertices on each arm", 24, "Helvetica-Bold")
    line(c, 66, 667, "Testing a circle or a marked point at each tip", 16, "Times-Italic", TEAL)
    data = loads((ROOT/"examples"/"shortside.json").read_text())
    report = shortside.check(data, squares=True)
    assert report["verified"]
    square, = report["squares"]["witnesses"]
    assert square["localized"]

    def xy(p):
        return 111+390*float(F(p[0])), 483+390*float(F(p[1]))

    poly = [xy(p) for p in data["polygon"]]
    tips = [poly[j] for j in data["tips"]]
    c.setStrokeColor("#92AAAA")
    c.setLineWidth(.7)
    c.line(111, 483, 501, 483)
    c.setDash(3, 2)
    for (x, y), r in zip(tips, data["radii"]):
        c.circle(x, y, float(F(r))*390, stroke=1, fill=0)
    c.setDash()
    _closed_shape(c, poly, "#E5F2F1", TEAL)
    pts = [xy(p) for p in square["points"]]
    _closed_shape(c, pts, "#FAE8DD", RUST)
    c.setFillColor(RUST)
    for x, y in pts:
        c.circle(x, y, 2.75, stroke=0, fill=1)
    for (x, y), label, dx, dy in zip(pts, "ABYZ", [-11, 3, 6, -10], [-15, -15, 5, 6]):
        line(c, x+dx, y+dy, label, 10, "Helvetica-Bold", RUST)
    for (x, y), label in zip(tips, "PQ"):
        c.setFillColor(TEAL)
        c.circle(x, y, 3, stroke=0, fill=1)
        line(c, x-3, y-18, label, 11, "Helvetica-Bold", TEAL)
    line(c, 66, 610, "A106    /    The prescribed order on a nine-vertex polygon", 11, "Helvetica-Bold", TEAL)
    rule(c, 417)
    for j, text in enumerate([
            "The two open arms lie above the line through P and Q. The lower arm doubles back",
            "near P. Each dashed circle has radius one tenth of the distance between the tips.",
            "The exact search finds three squares. Only the orange one has its first two corners",
            "on the lower arm and its next two on the upper arm in the required order."]):
        line(c, 66, 395-16*j, text, 12, "Times-Roman")
    rule(c, 313)
    for j, (_, title) in enumerate(TIPS):
        y = 289-23*j
        line(c, 66, y, f"A{106+j}", 10.5, "Helvetica-Bold", TEAL)
        line(c, 111, y, title, 12, "Helvetica-Bold")
        line(c, 520, y, f"{starts[j]:02d}", 11, "Helvetica-Bold", TEAL)
    rule(c, 102)
    line(c, 66, 81, "The general square peg problem remains open. These drafts need independent review.",
         12, "Times-Italic", RUST)




OUTSIDE = (("outside", "The fourth corner outside"),
           ("aperture", "When the exterior determines both parities"),
           ("splitpole", "Reading both parities from the exterior diagonal"),
           ("sight", "Exterior sides through every interior point"))


def outside_cover(c, starts):
    """Proof draft. The two local contacts of A108 section 6."""
    from fractions import Fraction as F
    from json import loads
    import outside

    frame(c, "A108 – A111", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 65, 694, "The fourth corner outside", 26, "Helvetica-Bold")
    line(c, 66, 664, "What the two counts tell us about S and D", 17, "Times-Italic", TEAL)
    line(c, 66, 628, "Moving R outside preserves the odd side count. On the diagonal, two windings", 13,
         "Times-Roman")
    line(c, 66, 610, "about R recover the interior count D, even when they cancel each other.", 13, "Times-Roman")
    rule(c, 589)
    line(c, 66, 565, "01    /    R strictly inside", 11, "Helvetica-Bold", TEAL)
    line(c, 318, 565, "02    /    R strictly outside", 11, "Helvetica-Bold", TEAL)
    inner = loads((ROOT/"examples"/"outside.json").read_text())
    outer = dict(polygon=[[0, 0], [1, -1], [3, 2], [3, -2], [7, 6]], supports=[0, 1, 4])

    def draw(data, gap, times, x0, y0, scale, offsets):
        report = outside.check(data, details=True)
        hit, = [r for r in report["hits"] if r["times"] == times and r["gap"] == gap]
        assert hit["inside"] == (gap == "x")
        points = data["polygon"]

        def xy(p):
            return x0 + scale*float(p[0]), y0 + scale*float(p[1])

        def at(t):
            i = int(t)
            return tuple(a+(b-a)*(t-i) for a, b in zip(points[i], points[(i+1) % len(points)]))

        u, p, q = map(at, times)
        r = tuple(a+b-d for a, b, d in zip(u, q, p))
        _closed_shape(c, list(map(xy, points)), "#DDF0ED", TEAL)
        square = list(map(xy, (u, p, q, r)))
        c.setStrokeColor(RUST)
        c.setLineWidth(1.5)
        for a, b in zip(square, square[1:]+square[:1]):
            c.line(*a, *b)
        for (x, y), name, (dx, dy) in zip(square, "UPQR", offsets):
            c.setFillColor(RUST)
            c.circle(x, y, 2.6, fill=1, stroke=0)
            line(c, x+dx, y+dy, name, 10, "Helvetica-Bold", RUST)

    draw(inner, "x", [0, F(15, 2), F(19, 2)], 126, 441, 14,
         [(-13, 2), (-12, -4), (5, -5), (6, 0)])
    draw(outer, "z", [F(37, 12), F(5, 3), 0], 352, 412, 21,
         [(6, -9), (-9, 6), (-13, -3), (-9, -13)])
    for j, (left, right) in enumerate([
            ("At P, the angle between the two boundary", "The winding pair stays fixed between two"),
            ("rays passes the test. The lifted direction", "contacts. The angle at P changes by a"),
            ("to R makes one extra turn.", "full turn, so the triangle test switches.")]):
        for x, phrase in ((66, left), (318, right)):
            line(c, x, 321-15*j, phrase, 11.8, "Times-Roman")
    rule(c, 267)
    line(c, 66, 243, "Two formal answers before the comparison in A110", 13, "Helvetica-Bold")
    for y, row in [(211, ("Formal table", "Exterior parities", "Interior (S, D)")),
                   (184, ("0", "(1, 0)", "(1, 0)")), (160, ("1", "(1, 0)", "(0, 1)"))]:
        for x, value in zip((72, 214, 400), row):
            line(c, x, y, value, 11.5, "Helvetica-Bold" if y == 211 else "Helvetica",
                 TEAL if y == 211 else INK)
    rule(c, 202)
    rule(c, 145)
    line(c, 66, 123, "The tables satisfy the balances of A108 §5. No geometric realization is claimed.",
         12, "Times-Roman")
    line(c, 66, 104, "The two polygons above illustrate local contacts and have squares elsewhere.",
         12, "Times-Roman")
    line(c, 66, 75, f"Page {starts[2]} excludes table 1. Page {starts[3]} tests sides through any interior point.",
         13, "Times-Italic", RUST)


AREA = (("areaprofile", "An area bound from angles away from the square"),
        ("squareflux", "The same disk at four corners"),
        ("twogreen", "Recovering a boundary degree from area"),
        ("sideflux", "Counting strict inside and outside pairs by area"),
        ("fourdepth", "Four distances determined by the same curve"))


def depth_diagram(path):
    """A116. An exact equal-depth example and its four nearest edges."""
    from fractions import Fraction as F
    from reportlab.pdfgen.canvas import Canvas
    import fourdepth

    points = [(-4, -5), (4, -5), (4, -2), (1, -2), (1, 2), (-1, 2), (-1, -2), (-4, -2)]
    data = dict(polygon=points, observer=[0, 0], t="1/2", z=[0, -4])
    sample = fourdepth.check(data)["sample"]
    assert sample["xi"] == [F(1, 4)]*4 and sample["determinant"] == F(-3, 64)
    c = Canvas(str(path), pagesize=(470, 200))
    c.setLineJoin(1)
    c.setLineCap(1)

    def xy(z):
        return 114+24*float(z[0]), 136+24*float(z[1])

    _closed_shape(c, list(map(xy, points)), "#DDF0ED", TEAL)
    square = [xy(sample["corners"][key]) for key in "XYHR"]
    c.setStrokeColor(RUST)
    for i, (a, b) in enumerate(zip(square, square[1:]+square[:1])):
        c.setLineWidth(2.1 if i == 3 else 1.3)
        c.line(*a, *b)
    feet = [(-1, 0), (-2, -5), (2, -5), (1, 0)]
    c.setLineWidth(1.4)
    c.setStrokeColor(INK)
    for (x, y), foot, key in zip(square, feet, "XYHR"):
        c.setDash(3, 2)
        c.line(x, y, *xy(foot))
        c.setDash()
        c.setFillColor(INK)
        c.circle(*xy(foot), 1.9, fill=1, stroke=0)
        c.setFillColor(RUST)
        c.circle(x, y, 3, fill=1, stroke=0)
        line(c, x+(-14 if key in "XY" else 6), y+3, key, 11, "Helvetica-Bold", RUST)
    c.setFillColor(INK)
    c.setStrokeColor("white")
    c.circle(*xy((0, 0)), 4, fill=1, stroke=1)
    line(c, 110, 144, "O", 11, "Helvetica-Bold")
    line(c, 246, 168, "Four equal distances", 15, "Helvetica-Bold")
    line(c, 246, 143, "X, R outside    /    Y, H inside", 11, "Helvetica-Bold", TEAL)
    line(c, 246, 112, "O = (0, 0)    /    z = (0, -4)    /    t = 1/2", 11)
    line(c, 246, 88, "Each dashed segment has length 1.", 11)
    line(c, 246, 64, "All four fractions equal 1/4.", 11)
    line(c, 246, 30, "Local Jacobian     -3/64", 12, "Helvetica-Bold", RUST)
    c.save()



def sideflux_diagram(path):
    """A115. The fixed-time root, with one failed angle test."""
    from json import loads
    from reportlab.pdfgen.canvas import Canvas
    import sideflux

    data = loads((ROOT/"examples"/"sideflux.json").read_text())
    example = sideflux.check(data)
    hit, = example["hits"]
    assert example["localized"] and hit["passes"] == (True, False)
    c = Canvas(str(path), pagesize=(470, 214))
    c.setLineJoin(1)
    c.setLineCap(1)

    def xy(z):
        return 65+15*float(z[0]), 94+15*float(z[1])

    _closed_shape(c, list(map(xy, data["polygon"])), "#DDF0ED", TEAL)
    square = [xy(hit[k]) for k in "XYHR"]
    c.setStrokeColor(RUST)
    for i, (a, b) in enumerate(zip(square, square[1:]+square[:1])):
        c.setLineWidth(2.3 if i == 3 else 1.3)
        c.line(*a, *b)
    shifts = [(-15, -7), (-3, -15), (6, -3), (6, 4)]
    for (x, y), letter, (dx, dy) in zip(square, "XYHR", shifts):
        c.setFillColor(RUST)
        c.circle(x, y, 2.5, fill=1, stroke=0)
        line(c, x+dx, y+dy, letter, 10, "Helvetica-Bold", RUST)
    x, y = xy(data["observer"])
    c.setStrokeColor("white")
    c.setFillColor(INK)
    c.setLineWidth(1.1)
    c.circle(x, y, 3.8, fill=1, stroke=1)
    line(c, x-6, y+7, "O", 10, "Helvetica-Bold")

    line(c, 245, 183, "Only the test at R passes", 14, "Helvetica-Bold")
    line(c, 245, 158, "O = (3, 1)     /     t = 2/3", 11, "Helvetica-Bold", TEAL)
    line(c, 245, 130, "X and Y lie on the boundary.", 11)
    line(c, 245, 111, "H is inside, R is outside.", 11)
    line(c, 245, 84, "Distance ratio H to R     4 : 3", 11, "Helvetica-Bold", TEAL)
    line(c, 245, 65, f"Balance q = {hit['q']}", 11, "Helvetica-Bold", TEAL)
    line(c, 245, 32, "Angle tuple    (0, 0, 0, -1)", 11, "Helvetica-Bold", RUST)
    c.save()



def flux_diagram(path):
    """Plot the cells with four or exactly three occupied vertices from A113."""
    from itertools import pairwise, product
    from json import loads
    from reportlab.pdfgen.canvas import Canvas
    from endpoint import direct_winding, point

    data = loads((ROOT/"examples"/"squareflux.json").read_text())
    x, y = point(data["direction"])
    shifts = [(0, 0), (x, y), (x-y, x+y), (-y, x)]
    assert data["side"] == "1"
    poly = list(map(tuple, data["polygon"]))
    grid = [sorted({p[k]-u[k] for p in poly for u in shifts}) for k in (0, 1)]
    c = Canvas(str(path), pagesize=(470, 203))
    c.setLineJoin(1)

    def xy(z, panel):
        return 28+panel*242+23*float(z[0]), 55+23*float(z[1])

    totals = [0, 0]
    for (a, b), (d, e) in product(*map(pairwise, grid)):
        count = sum(bool(direct_winding(poly, ((a+b)/2+s, (d+e)/2+t))) for s, t in shifts)
        if count >= 3:
            panel = 4-count
            totals[panel] += (b-a)*(e-d)
            c.setFillColor("#8ACEC0" if panel == 0 else "#F2B599")
            c.rect(*xy((a, d), panel), 23*float(b-a), 23*float(e-d), fill=1, stroke=0)
    for panel, title in enumerate(("All four corners", "Exactly three corners")):
        left = 4+panel*242
        line(c, left, 184, title, 12, "Helvetica-Bold", TEAL if panel == 0 else RUST)
        line(c, left, 4, f"Translation area    {totals[panel]}", 10.5, "Helvetica-Bold")
        for j, (s, t) in enumerate(shifts[::-1]):
            points = [xy((a-s, b-t), panel) for a, b in poly]
            c.setStrokeColor(INK if j == 3 else "#557780")
            c.setLineWidth(1.4 if j == 3 else .55)
            for a, b in pairwise(points+points[:1]):
                c.line(*a, *b)
    c.save()


def area_cover(c, starts):
    """Proof draft. Retained angular bounds of A112 section 4."""
    from math import atan, pi, tan

    frame(c, "A112 – A116", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 65, 694, "Area and the square angle", 27, "Helvetica-Bold")
    line(c, 66, 663, "What can be proved without assuming a square?", 17, "Times-Italic", TEAL)
    rule(c, 638)
    line(c, 66, 607, "A112    /    Remove an interval around 90 degrees", 14, "Helvetica-Bold")
    line(c, 66, 582, "Use only rectangles away from the square angle. If the retained data cannot", 13, "Times-Roman")
    line(c, 66, 565, "account for the area, the discarded interval must contain a rectangle.", 13, "Times-Roman")
    line(c, 66, 523, "Area bound divided by actual area", 11, "Helvetica-Bold", TEAL)
    for k in (0, .5, 1, 1.5):
        y = 298+134*k
        c.setStrokeColor(INK if k == 1 else "#C1D4D3")
        c.setLineWidth(0.9 if k == 1 else 0.55)
        c.line(94, y, 535, y)
        line(c, 69, y-3, f"{k:.1f}", 10)
    for x in range(0, 91, 15):
        line(c, 94+4.9*x-5, 280, str(x), 10)
    line(c, 181, 258, "Half-width of the deleted interval in degrees", 11, "Helvetica-Bold")
    for ratio, color in ((1, RUST), (2, TEAL)):
        curve = c.beginPath()
        for k in range(361):
            angle = pi*(.25-k/1440)
            x, y = 94+4.9*k/4, 298+134*4/pi*atan(ratio*tan(angle))
            if not k:
                curve.moveTo(x, y)
            else:
                curve.lineTo(x, y)
        c.setStrokeColor(color)
        c.setLineWidth(2)
        c.drawPath(curve)
    line(c, 187, 466, "Ellipse, axes in ratio 2 to 1", 11, "Helvetica-Bold", TEAL)
    line(c, 156, 381, "Circle", 11, "Helvetica-Bold", RUST)
    line(c, 443, 440, "Actual area", 10, "Helvetica-Bold")
    rule(c, 232)
    line(c, 66, 207, "The circle gives equality. The ellipse leaves room.", 14, "Helvetica-Bold")
    line(c, 66, 183, "The ellipse curve crosses the area threshold at about 36.87 degrees. Even if", 12.6, "Times-Roman")
    line(c, 66, 166, "the data between 60 and 120 degrees are withheld, the scalar inequalities", 12.6, "Times-Roman")
    line(c, 66, 149, "still allow its full area. The ellipse itself contains a square.", 12.6, "Times-Roman")
    rule(c, 133)
    contents = ("Spectral input, recursion and the sharp circle test",
                "An elementary area identity from four translated copies",
                "Recovering a boundary degree from area",
                "Counting strict inside and outside pairs by area",
                "Four distances determined by the same curve")
    for i, title in enumerate(contents):
        line(c, 66, 117-14.5*i, f"Page {starts[i]}    /    {title}", 11.3, "Helvetica-Bold", TEAL)


PHASE = (("phasevolume", "A degree that needs no observer"),
         ("smallturn", "The degree at every small side length"),
         ("levelgap", "Counting squares between two curves"),
         ("thirdtime", "The order of the third corner"))


def phase_cover(c, starts):
    """A117. One nonprincipal entry on each face at the same gap."""
    from fractions import Fraction as F
    from json import loads
    from itinerary import _corners
    import phasevolume

    data = loads((ROOT/"examples"/"phasevolume.json").read_text())
    report = phasevolume.check(data, details=True)
    poly = [tuple(map(F, p)) for p in data["polygon"]]
    frame(c, "A117 – A120", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 65, 694, "A degree that needs no observer", 26, "Helvetica-Bold")
    line(c, 66, 661, "Three distance fractions and one lifted angle", 17, "Times-Italic", TEAL)
    rule(c, 638)
    line(c, 66, 608, "Two ways to compute one entry", 15, "Helvetica-Bold")
    line(c, 66, 583, "Start at R. Move forward 13/29 of a lap to X and complete the square.", 13, "Times-Roman")
    line(c, 66, 565, "Count Y entering the polygon or H leaving it. The other corner stays inside.", 13, "Times-Roman")
    for i, key in enumerate("YH"):
        hit, = [h for h in report["hits"][key] if h["labels"] == (-1, 0, 0)]
        assert hit["sign"] == 1
        corners = _corners(poly+poly[:1], hit["times"][0], len(poly)*report["gap"])
        x0 = 68+253*i

        def xy(p):
            return x0+66+16*float(p[0]), 407+16*float(p[1])

        _closed_shape(c, list(map(xy, poly)), "#DDF0ED", TEAL)
        square = list(map(xy, corners))
        c.setStrokeColor(RUST)
        for j, (a, b) in enumerate(zip(square, square[1:]+square[:1])):
            c.setLineWidth(2.4 if j == 0 else 1.35)
            c.line(*a, *b)
        for (x, y), k, (dx, dy) in zip(square, "RXYH", [(-14, 3), (-5, -15), (6, 1), (5, 6)]):
            c.setFillColor(RUST)
            c.circle(x, y, 3.0, fill=1, stroke=0)
            line(c, x+dx, y+dy, k, 11, "Helvetica-Bold", RUST)
        line(c, x0, 299, ("01    /    Y enters", "02    /    H leaves")[i], 12, "Helvetica-Bold")
        line(c, x0, 278, "Phase  -16/29     ·     Sign  +1", 11, "Helvetica-Bold", TEAL)
    rule(c, 254)
    line(c, 66, 227, "The complete comparison", 14, "Helvetica-Bold")
    line(c, 66, 202, "Nine contacts on the first face and seven on the second give the same sums.", 13, "Times-Roman")
    line(c, 66, 182, "The principal triple contributes -2. All other triples together contribute +1.", 13, "Times-Roman")
    line(c, 66, 156, "This example tests one gap. The global parity comparison remains open.", 13, "Times-Italic")
    rule(c, 139)
    line(c, 66, 119, f"Page {starts[0]}    /    The angle, the signed volume and the two contact counts", 11.4,
         "Helvetica-Bold", TEAL)
    line(c, 66, 100, f"Page {starts[1]}    /    A local winding at fixed length and a square size bound", 11.4,
         "Helvetica-Bold", TEAL)
    line(c, 66, 81, f"Page {starts[2]}    /    Comparing signed squares on the two sides of a curve", 11.4,
         "Helvetica-Bold", TEAL)
    line(c, 66, 62, f"Page {starts[3]}    /    Which contact comes first on the two conformal clocks", 11.4,
         "Helvetica-Bold", TEAL)



GRAPHENDS = (("graphends", "Stromquist’s theorem at the two ends"),
             ("mixedpair", "Squares on two nested curves"),
             ("lengthbins", "Detecting large squares from one side length"),
             ("sharparc", "Three points at a prescribed scale"))


def graphends_cover(c, starts):
    """A121. Projected width on the side loop and the missing ray at P."""
    from json import loads
    import graphends

    data = loads((ROOT/"examples"/"graphends.json").read_text())
    result = graphends.check(data)
    assert all(result[k]["covered"] and result[k]["selected"] == 0 for k in "SD")
    frame(c, "A121 – A124", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 693, "Local graphs and nested curves", 25, "Helvetica-Bold")
    line(c, 66, 659, "Stromquist’s theorem at the two ends of the chord cylinder", 17, "Times-Italic", TEAL)
    rule(c, 638)
    line(c, 66, 606, "01    /    The side at 1 - h", 14, "Helvetica-Bold")
    line(c, 324, 606, "02    /    The diagonal at h", 14, "Helvetica-Bold")

    def segment(p, q, color, width=1.4, dashed=False):
        c.setStrokeColor(color)
        c.setLineWidth(width)
        c.setDash([4, 3] if dashed else [])
        c.line(*p, *q)
        c.setDash([])

    def square(points, offsets):
        for j, p in enumerate(points):
            segment(p, points[(j+1) % 4], RUST, 1.5)
        for p, name, (x, y) in zip(points, "UPQR", offsets):
            c.setFillColor(RUST)
            c.circle(*p, 3.0, fill=1, stroke=0)
            line(c, p[0]+x, p[1]+y, name, 11, "Helvetica-Bold", RUST)

    arc = [(116, 551), (138, 522), (171, 435), (187, 484), (216, 551)]
    _closed_shape(c, [arc[0], arc[2], arc[4]], "#E1F2EF", "#98C8C5")
    for p, q in zip(arc, arc[1:]):
        segment(p, q, TEAL, 2.6)
    for x in (116, 216):
        segment((x, 574), (x, 426), INK, .8, True)
    square([(216, 551), (116, 551), (116, 451), (216, 451)],
           [(7, 5), (-16, 5), (-17, -10), (8, -10)])
    line(c, 148, 571, "width", 11, "Times-Italic", TEAL)

    _closed_shape(c, [(347, 519), (429, 437), (511, 519), (511, 580), (347, 580)],
                  "#E1F2EF", "#E1F2EF")
    segment((347, 519), (429, 437), TEAL, 5)
    segment((429, 437), (511, 519), TEAL, 5)
    segment((429, 437), (429, 414), INK, 1.1, True)
    segment((429, 437), (429, 557), TEAL, 1.1, True)
    square([(369, 497), (429, 437), (489, 497), (429, 557)],
           [(-14, -8), (-14, -10), (9, -8), (6, 5)])
    line(c, 440, 414, "cut", 10, "Times-Italic")
    line(c, 66, 384, "The short arc runs from P to U.", 13, "Times-Roman")
    line(c, 66, 366, "Q and R span its entire width.", 13, "Times-Roman")
    line(c, 66, 348, "R cannot be strictly inside its hull.", 13, "Times-Roman")
    line(c, 324, 384, "The short arc runs from U to Q.", 13, "Times-Roman")
    line(c, 324, 366, "The disk above the graph misses", 13, "Times-Roman")
    line(c, 324, 348, "the downward ray at P.", 13, "Times-Roman")
    rule(c, 321)
    line(c, 66, 289, "Exact check on the six-vertex polygon of A81", 15, "Helvetica-Bold")
    line(c, 66, 261, "The tool certifies whole intervals. The last two columns use the same small h.", 12.7,
         "Times-Roman")
    for x, title in [(66, "Test"), (192, "Certified through h"), (362, "Contacts"), (468, "Selected")]:
        line(c, x, 228, title, 10.5, "Helvetica-Bold", TEAL)
    for key, name, y in [("S", "Good side", 203), ("D", "Bad diagonal", 180)]:
        for x, val in [(66, name), (192, result["certified_through"][key]), (362, result[key]["contacts"]),
                       (468, result[key]["selected"])]:
            line(c, x, y, str(val), 12.5, "Helvetica")
    rule(c, 160)
    line(c, 66, 139, "Under square exclusion the two zero counts transfer to the support loop of L104.", 13,
         "Times-Roman")
    for j, description in enumerate(("The two lifts, the convex hull and the local graph argument",
                                     "Twelve squares on a nested pair under square exclusion",
                                     "Detecting larger squares from exterior contacts at one length",
                                     "Three points at a prescribed scale on the original curve")):
        line(c, 66, 116-18*j, f"Page {starts[j]}    /    {description}", 11.3, "Helvetica-Bold", TEAL)


EXACT = (("exactleg", "Prescribing the base and the longer leg"),
         ("typetable", "Recovering all angular types at one length"),
         ("quartercut", "A parity test without an observer"))


def exact_cover(c, starts):
    """A125. Two realizations of the same length construction."""
    from json import loads
    import exactleg

    examples = loads((ROOT/"examples"/"exactleg.json").read_text())
    frame(c, "A125 – A127", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 693, "Triangles at one side length", 26, "Helvetica-Bold")
    line(c, 66, 659, "Where does the short arc meet the extended diagonal?", 17, "Times-Italic", TEAL)
    rule(c, 640)
    c.setLineJoin(1)
    c.setLineCap(1)
    for i, key in enumerate(("pole", "sweep")):
        ex = examples[key]
        answer = exactleg.extract(ex)
        x = 66+250*i
        line(c, x, 609, ("01    /    Through C", "02    /    Around C")[i], 14, "Helvetica-Bold")
        line(c, x, 587, ("The arc passes through the pole.", "The arc meets the ray beyond C.")[i],
             12.3, "Times-Roman")
        scale = (1.57, 1.13)[i]

        def xy(p):
            return x+18+scale*float(p[0]), 368+scale*float(p[1])

        def chain(vertices, color, width, dash=False):
            c.setLineWidth(width)
            c.setStrokeColor(color)
            c.setDash([3, 3] if dash else [])
            for p, q in zip(vertices, vertices[1:]):
                c.line(*xy(p), *xy(q))
            c.setDash([])

        a, b, pole, d = answer["corners"]
        u, p = answer["U"], answer["P"]
        chain([a, b, pole, d, a], INK, .9, True)
        chain([a, p], RUST, 1.5, True)
        chain(ex["polygon"][:(7 if i else 4)], TEAL, 2.9)
        chain([d, u], RUST, 2.1)
        labels = [("A", a, -9, -17), ("B", b, -3, -17), ("U", u, -16, -4),
                  ("D", d, -16, 1), ("C" if i else "C = P", pole, 6 if i else -18, -4 if i else 10)]
        if i:
            labels.append(("P", p, -5, 9))
        for txt, v, dx, dy in labels:
            xx, yy = xy(v)
            c.setFillColor(RUST if v in (d, u, p) else INK)
            c.circle(xx, yy, 3.15, fill=1, stroke=0)
            line(c, xx+dx, yy+dy, txt, 11.2, "Helvetica-Bold")
        for j, txt in enumerate([("U = (0, 80)", "U = (0, 60)")[i],
                                 ("P = (100, 100)", "P = (155, 155)")[i]]):
            line(c, x, 319-j*18, txt, 11.8, "Helvetica-Bold", TEAL)
    rule(c, 280)
    line(c, 66, 252, "Moving two points along the arc", 15, "Helvetica-Bold")
    for j, txt in enumerate((
            "The green arc joins A to U. The segment from D first hits the curve at U.",
            "In both examples the square has side 100 and the exterior defect at C is -1.",
            "Move U toward P until the distance from A equals the prescribed base.",
            "Then move the middle point toward P until the longer leg reaches its target.")):
        line(c, 66, 227-18*j, txt, 13.3, "Times-Roman")
    rule(c, 146)
    for j, (_, title) in enumerate(EXACT):
        line(c, 66, 122-18*j, f"Page {starts[j]}    /    {title}", 11.4, "Helvetica-Bold", TEAL)



CIRCUITS = (("sideloops", "Two winding numbers on one circuit"),)


def circuits_cover(c, starts):
    """A128. Diagram the ordered switches from the exact polygon run."""
    from json import loads
    from sideloops import check

    data = loads((ROOT/"examples"/"sideloops.json").read_text())
    r = check(data, details=True)
    frame(c, "A128", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 693, "Two turns on one circuit", 26, "Helvetica-Bold")
    line(c, 66, 661, "The center winds once. How often does the side turn?", 17, "Times-Italic", TEAL)
    rule(c, 641)
    for i, side in enumerate(("interior", "exterior")):
        row, = r[side]["loops"]
        x, y = 179+243*i, 474
        line(c, x-110, 609, side.capitalize()+" completions", 14, "Helvetica-Bold")
        line(c, x-110, 588, f"{row['changes']} switches at side length 60", 12.5, "Times-Roman")
        visits = row["triangles"]
        n = len(visits)
        c.setLineWidth(1)
        c.setStrokeColor(INK)
        c.circle(x, y, 83)
        for j, h in enumerate(visits):
            angle = tau*(.25-j/n)
            u, v = x+83*cos(angle), y+83*sin(angle)
            c.setFillColor(TEAL if h > 0 else RUST)
            c.circle(u, v, 10, stroke=0, fill=1)
            line(c, u-3.8, v-4.5, "+" if h > 0 else "–", 13.5, "Helvetica-Bold", "#FFFFFF")
            label = r["labels"][abs(h)-1]
            k = label["second" if h > 0 else "first"]
            if k:
                c.setLineWidth(3.6)
                c.setStrokeColor("#CA8918")
                c.arc(x-83, y-83, x+83, y+83, (angle/tau)*360-8, -360/n+16)
        line(c, x-42, y+8, f"Position      {row['position']}", 12.7, "Helvetica-Bold")
        line(c, x-42, y-14, f"Heading      {row['heading']}", 12.7, "Helvetica-Bold")
        line(c, x-96, 347, f"Signed angle sum     {row['angle']:+d}", 12.1, "Helvetica-Bold", TEAL)
        line(c, x-96, 326, f"Signed arc sum         {row['lap']:+d}", 12.1, "Helvetica-Bold", RUST)
    rule(c, 303)
    line(c, 66, 276, "Reading the switches clockwise from the top", 14.1, "Helvetica-Bold")
    for j, txt in enumerate((
            "A plus sign changes AB to BC. A minus sign reverses that quarter-turn.",
            "Gold segments mark a forward arc winding of one between switches.",
            "On the interior circuit two gold segments join switches of the same sign.",
            "Each of these two segments has exactly one bad endpoint.",
            "These circles show the order of events, with equal spacing for readability.")):
        line(c, 66, 250-18*j, txt, 12.7, "Times-Roman")
    rule(c, 152)
    for j, (_, title) in enumerate(CIRCUITS):
        line(c, 66, 130-18*j, f"Page {starts[j]}    /    {title}", 11.4, "Helvetica-Bold", TEAL)



CHORDS = (("chordrise", "Equal chords on the original curve"),)


def chords_cover(c, starts):
    """A129. Compare the equal chords at two translations on one Cassini oval."""
    import cmath
    from math import atan, degrees

    frame(c, "A129", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 693, "Equal chords on a Cassini oval", 26, "Helvetica-Bold")
    line(c, 66, 661, "Can the turn between two equal chords exceed 180°?", 17, "Times-Italic", TEAL)
    rule(c, 641)

    def point(angle):
        z = cmath.exp(1j*angle)
        return z*cmath.sqrt(1+.96/z**2)

    delta = atan(1/3)
    beta, alpha = (tau/2-delta)/2, (tau/4-delta)/2
    for col, angle in enumerate((0, tau/4)):
        x = 181+245*col
        line(c, x-106, 607, ("Original position", "Quarter-turn in the clock")[col],
             13.5, "Helvetica-Bold")

        def coord(z):
            return x+78*z.real, 524+78*z.imag
        path = c.beginPath()
        path.moveTo(*coord(point(0)))
        for j in range(1, 481):
            path.lineTo(*coord(point(j*tau/480)))
        path.close()
        c.setStrokeColor(INK)
        c.setLineWidth(1.2)
        c.drawPath(path)
        vertices = [point(t+angle) for t in (-beta, -alpha, alpha, beta)]
        offsets = (((-10, -16), (6, -11), (6, 5), (-10, 7)),
                   ((7, -4), (-2, 9), (-6, 9), (-16, -4)))[col]
        for i, (dx, dy) in enumerate(offsets):
            a, b = coord(vertices[i])
            line(c, a+dx, b+dy, "ABCD"[i], 11, "Helvetica-Bold")
        for i, color in ((0, TEAL), (2, RUST)):
            a, b = coord(vertices[i])
            d, e = coord(vertices[i+1])
            t = cmath.phase(vertices[i+1]-vertices[i])
            c.setStrokeColor(color)
            c.setFillColor(color)
            c.setLineWidth(2.4)
            c.line(a, b, d, e)
            for u in (-.45, .45):
                c.line(d, e, d-8*cos(t+u), e-8*sin(t+u))
            c.circle(a, b, 2.8, fill=1, stroke=0)
        u, w = vertices[1]-vertices[0], vertices[3]-vertices[2]
        rise = 180+degrees(cmath.phase(-w/u))
        line(c, x-106, 424, f"Rise      {rise:.2f}°", 14, "Helvetica-Bold", (RUST, TEAL)[col])
        line(c, x-106, 402, f"Both chord lengths      {abs(u):.4f}", 12.5, "Times-Roman")
    rule(c, 374)
    line(c, 66, 345, "The same four times move together", 14.1, "Helvetica-Bold")
    for j, txt in enumerate((
            "Both panels use the original oval with coefficient 24/25. The arrows follow",
            "the first chord AB and the last chord CD. Reflection gives equal lengths",
            "in each panel. The turn from AB to CD changes by nearly a right angle.",
            "On a slightly larger conformal level the first four times give a square.",
            "The proof transfers its angle and length tests back to the original oval.",
            "The displayed measurements are rounded. Section 5 proves both signs.")):
        line(c, 66, 317-18*j, txt, 12.8, "Times-Roman")
    rule(c, 189)
    for j, (_, title) in enumerate(CHORDS):
        line(c, 66, 164-21*j, f"Page {starts[j]}    /    {title}", 11.6, "Helvetica-Bold", TEAL)



CLOCKS = (("clockbridge", "Holding the first corner fixed"),)


def clocks_cover(c, starts):
    """A130. Phase of the same scalar test on both conformal clocks."""
    import cmath
    import json
    from clockbridge import check

    data = json.loads((ROOT/"examples"/"clockbridge.json").read_text())
    result = check(data)
    row = next(r for r in result["results"] if r["row"] == [[1, 0], [1, 0]])
    frame(c, "A130", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 693, "One curve, two clocks", 26, "Helvetica-Bold")
    line(c, 66, 661, "Counting turns while the first corner travels once around the oval",
         16.8, "Times-Italic", TEAL)
    rule(c, 641)
    line(c, 66, 611, "Accumulated turns of P + H", 14, "Helvetica-Bold")
    line(c, 315, 611, "Interior", 12, "Helvetica-Bold", TEAL)
    line(c, 405, 611, "Exterior", 12, "Helvetica-Bold", RUST)
    left, width, zero, step = 93, 408, 516, 28
    for y in range(-6, 3, 2):
        v = zero+step*y
        c.setLineWidth(.65)
        c.setStrokeColor(INK if not y else "#B1C9CE")
        c.line(left, v, left+width, v)
        line(c, 66, v-4, str(y), 11, "Helvetica-Bold")
    for j in range(5):
        line(c, left+j*width/4-7, 322, ("0", "1/4", "1/2", "3/4", "1")[j], 11, "Helvetica-Bold")
    line(c, 231, 299, "Laps in each clock", 12, "Helvetica-Bold")

    def pair(t):
        values = []
        for z in data["squared_directions"]:
            u = complex(*z)
            w = cmath.sqrt(u/abs(u))*cmath.exp(1j*t)
            values.append(w)
        ans = []
        for g in (lambda w: w*cmath.sqrt(1+.96/w**2),
                  lambda w: w*.28/cmath.sqrt(1-.96*w**2)):
            a, b, d, e = map(g, values)
            u, v, w, x = b-a, d-b, e-d, e-a
            ans.append((u+w)/x+(u*w-v*x)/x**2)
        return ans

    paths = [pair(tau*k/4096) for k in range(4097)]
    for j, (color, key) in enumerate(((RUST, "exterior"), (TEAL, "interior"))):
        path = c.beginPath()
        path.moveTo(left, zero)
        turn = 0
        for k, (a, b) in enumerate(zip(paths, paths[1:]), 1):
            turn += cmath.phase(b[j]/a[j])/tau
            if k % 4 == 0:
                path.lineTo(left+k*width/4096, zero+step*turn)
        if abs(turn-row[key]) > 1e-6:
            raise ArithmeticError("sampled turn disagrees with certificate")
        c.setLineWidth(2)
        c.setStrokeColor(color)
        c.drawPath(path)
        line(c, 512, zero+step*turn-4, f"{row[key]:+d}", 13, "Helvetica-Bold", color)
    rule(c, 274)
    line(c, 66, 245, f"Signed degree between clocks      {row['degree']}", 14, "Helvetica-Bold")
    for j, txt in enumerate((
            "Each line starts at its own initial angle. Only the final totals enter the degree.",
            "Matching the physical first corner changes the timing while preserving those totals.",
            "The plot samples each boundary loop. Rational bounds certify the two windings.")):
        line(c, 66, 218-18*j, txt, 12.5, "Times-Roman")
    rule(c, 149)
    for j, (_, title) in enumerate(CLOCKS):
        line(c, 66, 125-19*j, f"Page {starts[j]}    /    {title}", 11.6, "Helvetica-Bold", TEAL)



MIXEDPATHS = (("mixedpath", "Joining the inside and outside contacts"),)


def mixedpaths_cover(c, starts):
    """A131. Draw the two ends of a certified path in one polygon window."""
    from fractions import Fraction
    import json
    from mixedpath import check
    from smallturn import _triangles

    data = json.loads((ROOT/"examples"/"mixedpath.json").read_text())
    result = check(data)
    join, = [v for v in result["intervals"] if v["weight"] and v["sides"][0] != v["sides"][1]]
    poly = [tuple(map(Fraction, p)) for p in data["polygon"]]
    hits = list(_triangles(poly+poly[:1], Fraction(data["length"]), include_interior=True))

    frame(c, "A131", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 693, "Two ends of one diagonal path", 25, "Helvetica-Bold")
    line(c, 66, 661, "A square of side 60 moves between opposite third contacts.",
         16.2, "Times-Italic", TEAL)
    rule(c, 641)

    def coord(p):
        return 66+1.31*(float(p[0])-390), 173+1.31*(float(p[1])-190)

    def number(x):
        if hasattr(x, "d"):
            return float(x.a)+float(x.b)*float(x.d)**.5
        return float(x)

    c.saveState()
    path = c.beginPath()
    path.rect(66, 173, 228, 432)
    c.clipPath(path, stroke=0)
    path = c.beginPath()
    path.moveTo(*coord(poly[0]))
    for p in poly[1:]:
        path.lineTo(*coord(p))
    path.close()
    c.setFillColor("#D3EEEA")
    c.setStrokeColor(INK)
    c.setLineWidth(1.5)
    c.drawPath(path, stroke=1, fill=1)
    for idx in join["ends"]:
        _, labels, side, _ = hits[idx-1]
        if side > 0:
            labels = labels[2:]+labels[:2]
        ps = [coord(tuple(map(number, p))) for p in labels]
        c.setStrokeColor("#AE7010")
        c.setLineWidth(2.2)
        for a, b in zip(ps, ps[1:]+ps[:1]):
            c.line(*a, *b)
        c.setLineWidth(1)
        c.setDash(4, 3)
        c.line(*ps[0], *ps[2])
        c.setDash()
        for j, (x, y) in enumerate(ps):
            color = (INK, TEAL, INK, RUST)[j]
            c.setFillColor(color)
            c.circle(x, y, 4.5, fill=1, stroke=0)
            dx, dy = ((-17, -5), (7, -10), (8, -4), (-16, 6))[j]
            line(c, x+dx, y+dy, "PSQR"[j], 12, "Helvetica-Bold", color)
    c.restoreState()
    x = 319
    for j, title in enumerate(("Inside contact", "Outside contact")):
        y = 586-293*j
        line(c, x, y, f"Switch {join['ends'][j]}   /   {title}", 13, "Helvetica-Bold")
        line(c, x, y-26, ("R reaches the boundary.", "S reaches the boundary.")[j],
             13, "Times-Roman")
        line(c, x, y-46, ("S stays inside.", "R stays outside.")[j], 13, "Times-Roman")
    line(c, x, 458, "Between contacts", 13, "Helvetica-Bold", TEAL)
    for j, txt in enumerate(("P and Q stay on the boundary.",
                             "The clearances of S and R agree",
                             "somewhere along the path.",
                             "The shaded region is the polygon",
                             "interior in this enlarged window.")):
        line(c, x, 433-j*18, txt, 12.7, "Times-Roman")
    rule(c, 151)
    for j, (_, title) in enumerate(MIXEDPATHS):
        line(c, 66, 127-19*j, f"Page {starts[j]}    /    {title}", 11.6, "Helvetica-Bold", TEAL)



REFLECTIONS = (("reflection", "Recovering both signed counts from outside"),)


def reflections_cover(c, starts):
    """A132. First moments in a formal example, without a polygon assumption."""
    import json
    from reflection import project

    data = json.loads((ROOT/"examples"/"reflection.json").read_text())
    result = project({(tuple(a), tuple(b)): n for a, b, n in data["formal"]})
    frame(c, "A132", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 693, "What the second end recovers", 25, "Helvetica-Bold")
    line(c, 66, 661, "Signed exterior counts at the pole pair (–1, 0).",
         16.2, "Times-Italic", TEAL)
    rule(c, 641)
    for key, title, y in (("short", "Short forward gap", 538),
                          ("long", "Long forward gap", 347)):
        line(c, 66, y+66, title, 15, "Helvetica-Bold")
        values = {m: n for m, h, j, n in result[key] if (h, j) == (-1, 0)}
        moment = sum(m*n for m, n in values.items())
        line(c, 375, y+66, f"First moment    {moment}", 12.4, "Helvetica-Bold", TEAL)
        c.setStrokeColor("#91B8B6")
        c.setLineWidth(1)
        c.line(92, y, 493, y)
        for m in range(3):
            x = 150+140*m
            n = values.get(m, 0)
            color = RUST if n < 0 else TEAL if n else INK
            c.setFillColor(color)
            if n:
                c.rect(x-21, y, 42, 20*n, stroke=0, fill=1)
                line(c, x-7, y+20*n+(-15 if n < 0 else 7), f"{n:+}", 12.5, "Helvetica-Bold", color)
            else:
                c.circle(x, y, 3, fill=1, stroke=0)
                line(c, x-3, y+10, "0", 12, "Helvetica", INK)
            line(c, x-15, y-76, f"m = {m}", 12.5, "Times-Italic")
    rule(c, 244)
    line(c, 66, 213, "Formal example", 13.5, "Helvetica-Bold", TEAL)
    line(c, 66, 188, "The same two side entries cancel at the short gap. At the long gap", 14, "Times-Roman")
    line(c, 66, 168, "their opposite signs occur at different indices, revealing the count.", 14, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {REFLECTIONS[0][1]}", 11.6, "Helvetica-Bold", TEAL)



CLOCKTRAPS = (("clocktrap", "Making the observer a fourth boundary point"),)


def clocktraps_cover(c, starts):
    """A133. Normalize one certified trapezoid by its long side."""
    import json
    from clocktrap import check

    data = json.loads((ROOT/"examples"/"clocktrap.json").read_text())
    row = next(h for h in check(data, True)["trapezoids"]
               if h["outside"] and h["order"] == "PQTS")
    v = row["fraction"]
    v = float(v.a)+float(v.b)*float(v.d)**.5 if hasattr(v, "a") else float(v)
    frame(c, "A133", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 693, "A fourth point on the short side", 25, "Helvetica-Bold")
    line(c, 66, 661, "One proper right trapezoid from the six-vertex example.",
         16.2, "Times-Italic", TEAL)
    rule(c, 641)
    x, y, s = 90, 323, 263
    p, a, q, t, r = (x, y), (x+s, y), (x+s, y+s), (x, y+v*s), (x, y+s)
    path = c.beginPath()
    path.moveTo(*p)
    for pt in (a, q, t):
        path.lineTo(*pt)
    path.close()
    c.setFillColor("#D3EEEA")
    c.setStrokeColor(TEAL)
    c.setLineWidth(2.2)
    c.drawPath(path, stroke=1, fill=1)
    c.setLineWidth(1.4)
    c.setStrokeColor(RUST)
    c.setDash(5, 4)
    c.line(*t, *r)
    c.line(*r, *q)
    c.setDash()
    c.setLineWidth(2)
    c.setStrokeColor(INK)
    c.line(*p, *q)
    c.line(*q, *t)
    for txt, pt, dx, dy in (("P", p, -18, -16), ("S", a, 9, -16), ("Q", q, 8, 8),
                             ("T", t, -20, -4), ("R", r, -20, 6)):
        color = RUST if txt == "R" else TEAL if txt == "T" else INK
        c.setFillColor(color)
        c.circle(*pt, 4.7, stroke=0, fill=1)
        line(c, pt[0]+dx, pt[1]+dy, txt, 14, "Helvetica-Bold", color)
    line(c, 395, 561, "On the curve", 13.2, "Helvetica-Bold")
    line(c, 395, 537, "P, Q, T, S in this", 13, "Times-Roman")
    line(c, 395, 518, "traversal order.", 13, "Times-Roman")
    line(c, 395, 465, "Strictly outside", 13.2, "Helvetica-Bold", RUST)
    line(c, 395, 441, "R completes", 13, "Times-Roman")
    line(c, 395, 422, "the square.", 13, "Times-Roman")
    line(c, 395, 368, "Side ratio", 13.2, "Helvetica-Bold", TEAL)
    line(c, 395, 344, f"PT / PR ~ {v:.3f}", 13.3, "Times-Roman")
    rule(c, 274)
    line(c, 66, 242, "The turn at Q", 14, "Helvetica-Bold", TEAL)
    line(c, 66, 211, "The dark segments join the boundary samples P, Q and T. Moving", 14, "Times-Roman")
    line(c, 66, 190, "from the first segment to the second turns by more than 135°.", 14, "Times-Roman")
    line(c, 66, 169, "The shading marks the trapezoid. The curve itself is omitted.", 14, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {CLOCKTRAPS[0][1]}", 11.6, "Helvetica-Bold", TEAL)



POCKETS = (("pocket", "Counting squares from one exterior pocket"),)


def pockets_cover(c, starts):
    """A134. The three actual squares, in order of their distinguished vertex."""
    import json
    from fractions import Fraction
    from itinerary import _at
    from pocket import check

    data = json.loads((ROOT/"examples"/"pocket.json").read_text())
    poly = [tuple(map(Fraction, p)) for p in data["polygon"]]
    poly.append(poly[0])
    report = check(data, True)
    frame(c, "A134", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 693, "Three squares, one signed change", 24.5, "Helvetica-Bold")
    line(c, 66, 661, "The same angle pair at all three contacts on the six-vertex polygon.",
         15.2, "Times-Italic", TEAL)
    rule(c, 641)
    total = report["endpoints"][0]["counts"][0]["degrees"][0]
    for k, row in enumerate(report["squares"]):
        x = 68+165*k

        def scale(p):
            return x+12+0.28*(float(p[0])-240), 352+0.28*(float(p[1])-38)

        def fill(points, color, stroke):
            path = c.beginPath()
            path.moveTo(*scale(points[0]))
            for point in points[1:]:
                path.lineTo(*scale(point))
            path.close()
            c.setFillColor(color)
            c.setStrokeColor(stroke)
            c.drawPath(path, stroke=1, fill=1)

        c.setLineWidth(1.15)
        fill(poly, "#EDF2F5", INK)
        fill([poly[i] for i in (4, 5, 0, 1)], "#F9DDD1", RUST)
        square = [_at(poly, t) for t in row["times"]]
        c.setLineWidth(2.1)
        fill(square, "#BBE4DF", TEAL)
        for i, pt in enumerate(square):
            c.setFillColor([INK, TEAL, TEAL, RUST][i])
            c.circle(*scale(pt), 4.1 if i in (0, 3) else 2.8, stroke=0, fill=1)
        line(c, x+16, 605, f"V at {float(row['times'][0]):.6f}", 12.3, "Helvetica-Bold")
        sign = row["sign"]
        line(c, x+18, 317, f"Sign    {sign:+d}", 14, "Helvetica-Bold", RUST if sign < 0 else TEAL)
        line(c, x+18, 291, f"Count    {total}   to   {total+sign}", 12.5, "Times-Roman")
        total += sign
    rule(c, 268)
    line(c, 66, 238, "Reading the signs", 14.5, "Helvetica-Bold", TEAL)
    line(c, 66, 209, "The dark point V moves along the left edge. The rust point R lies on", 14, "Times-Roman")
    line(c, 66, 188, "the arc bounding the shaded exterior pocket. Each square is shown", 14, "Times-Roman")
    line(c, 66, 167, "at its own clock. Two of the signed contributions cancel.", 14, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {POCKETS[0][1]}", 11.6, "Helvetica-Bold", TEAL)



LIDS = (("lid", "Including both ends of the hull chord"),)


def lids_cover(c, starts):
    """A135. The limiting square satisfies the closed constraints only."""
    import json
    from lid import check
    from pocket import _corners
    from supportarc import _hull

    data = json.loads((ROOT/"examples"/"lid.json").read_text())
    poly = [tuple(p) for p in data["polygon"]]
    gap, = check(data)["gaps"]
    v, = gap["original"]["failed_vertices"]
    s, q, r = _corners(v, (4, 3))
    frame(c, "A135", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 693, "Why strict inequalities matter", 25, "Helvetica-Bold")
    line(c, 66, 661, "A limiting square in the two convex hulls of the example.",
         15.8, "Times-Italic", TEAL)
    rule(c, 641)

    def xy(pt):
        return 229+29*float(pt[0]), 338+29*float(pt[1])

    def draw(pts, stroke, fill=None):
        path = c.beginPath()
        path.moveTo(*xy(pts[0]))
        for point in pts[1:]:
            path.lineTo(*xy(point))
        path.close()
        c.setStrokeColor(stroke)
        if fill:
            c.setFillColor(fill)
        c.drawPath(path, stroke=1, fill=int(bool(fill)))

    c.setLineWidth(1.5)
    draw(_hull(poly), INK, "#EDF2F5")
    draw(_hull(poly[:5]), RUST, "#F9DDD1")
    c.setLineWidth(2.4)
    draw([v, s, q, r], TEAL)
    for name, pt, dx, dy in (("V", v, -20, -3), ("S = A", s, -19, -21),
                             ("Q", q, 9, -5), ("R", r, -16, 10), ("B", poly[4], -4, -21)):
        x, y = xy(pt)
        c.setFillColor(INK)
        c.circle(x, y, 4, stroke=0, fill=1)
        line(c, x+dx, y+dy, name, 13, "Helvetica-Bold")
    line(c, 404, 561, "Full hull", 13, "Helvetica-Bold")
    line(c, 404, 540, "Outer hexagon", 13, "Times-Roman")
    line(c, 404, 496, "Hull of the gap", 13, "Helvetica-Bold", RUST)
    line(c, 404, 475, "Shaded pentagon", 13, "Times-Roman")
    line(c, 404, 431, "Square", 13, "Helvetica-Bold", TEAL)
    line(c, 404, 410, "V = (-5, 4)", 13, "Times-Roman")
    line(c, 404, 391, "w = (4, 3)", 13, "Times-Roman")
    rule(c, 274)
    line(c, 66, 242, "Two contacts with the hull boundaries", 14, "Helvetica-Bold", TEAL)
    line(c, 66, 211, "S lands at the left endpoint A. R lies on the upper left edge of the", 14, "Times-Roman")
    line(c, 66, 190, "smaller hull. The three inequalities in Section 6 show that no choice", 14, "Times-Roman")
    line(c, 66, 169, "of w puts all three remaining vertices in the required open regions.", 14, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {LIDS[0][1]}", 11.6, "Helvetica-Bold", TEAL)



ARCHULLS = (("archull", "A cyclic square from the hulls of forward arcs"),)


def archulls_cover(c, starts):
    """A136. Show the marked pieces and a certified square on the input polygon."""
    import json
    from fractions import Fraction
    from archull import check
    from search import search

    data = json.loads((ROOT/"examples"/"archull.json").read_text())
    poly = data["polygon"]
    result = check(data)
    row, = [r for r in search(data)["squares"] if Fraction(r["side_squared"]) == Fraction(21, 8)**2]
    pts = [[float(Fraction(v)) for v in row["vertices"][k]] for k in "ZXWY"]
    frame(c, "A136", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "A square across marked pieces", 25, "Helvetica-Bold")
    line(c, 66, 659, "Eight marks on an octagon with a folded lower arc.", 16, "Times-Italic", TEAL)
    rule(c, 641)

    def xy(pt):
        return 306+22.4*pt[0], 529+22.4*pt[1]

    def shape(points, fill, stroke):
        path = c.beginPath()
        path.moveTo(*xy(points[0]))
        for z in points[1:]:
            path.lineTo(*xy(z))
        path.close()
        c.setStrokeColor(stroke)
        c.setFillColor(fill)
        c.drawPath(path, fill=1, stroke=1)

    c.setLineWidth(1.8)
    shape(poly, "#EDF2F5", INK)
    c.setLineWidth(2.8)
    shape(pts, "#BCE6DF", TEAL)
    c.setStrokeColor(RUST)
    for a, b in zip(poly[:4], poly[1:5]):
        c.line(*xy(a), *xy(b))
    for i in data["marks"]:
        x, y = xy(poly[i])
        c.setFillColor(INK)
        c.circle(x, y, 4, stroke=0, fill=1)
    for pt in pts:
        c.setFillColor(TEAL)
        c.circle(*xy(pt), 3.7, stroke=0, fill=1)
    line(c, 100, 458, "A", 13, "Helvetica-Bold")
    line(c, 504, 458, "B", 13, "Helvetica-Bold")
    line(c, 84, 402, "The red arc from A to B is a single piece. The square has two", 14, "Times-Roman")
    line(c, 84, 380, "vertices there and two on the opposite horizontal piece.", 14, "Times-Roman")
    rule(c, 350)
    for x, name, value in [(70, "Moving edges", result["edges"]), (235, "Sign intervals", result["intervals"]),
                           (410, "Square side", "21 / 8")]:
        line(c, x, 319, name, 12, "Helvetica-Bold", TEAL)
        line(c, x, 287, str(value), 21, "Helvetica-Bold", INK)
    rule(c, 258)
    line(c, 66, 221, "The arc test", 14, "Helvetica-Bold", TEAL)
    line(c, 66, 193, "At every step one of the two added corners stays out of the open", 14, "Times-Roman")
    line(c, 66, 172, "interior of the current arc hull. A separate search finds this square.", 14, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {ARCHULLS[0][1]}", 11.6, "Helvetica-Bold", TEAL)



SLABGLUES = (("slabglue", "Joining projected gaps at hull corners"),)


def slabglues_cover(c, starts):
    """A137. Show the two support lines and the bound from the remaining arc."""
    import json
    from fractions import Fraction as F
    from archull import _targets
    from slabglue import check
    from supportarc import _hull

    data = json.loads((ROOT/"examples"/"slabglue.json").read_text())
    result = check(data, True)
    trial = result["joins"][1]["incoming_example"]
    x = trial["point"]
    arc = [x]+[tuple(p) for p in data["polygon"][5:9]]
    d = arc[-1]
    b, k = _targets(x, d)
    frame(c, "A137", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "The last fold before a corner", 25, "Helvetica-Bold")
    line(c, 66, 659, "A right angle with two gaps, enlarged at their junction.", 16, "Times-Italic", TEAL)
    rule(c, 641)

    def xy(z):
        return 302+27*float(z[0]), 379+27*float(z[1])

    def chain(points, color, width, fill=None, close=False):
        path = c.beginPath()
        path.moveTo(*xy(points[0]))
        for p in points[1:]:
            path.lineTo(*xy(p))
        if close:
            path.close()
        c.setLineWidth(width)
        c.setStrokeColor(color)
        if fill:
            c.setFillColor(fill)
        c.drawPath(path, fill=int(bool(fill)), stroke=1)

    chain([(-8, 0), (0, 0), (0, 9)], "#8C9FAB", 1.2)
    chain(_hull(arc), "#8BB0AB", 1, "#D3EDE7", True)
    c.setDash(4, 3)
    chain([(x[0], 0), (x[0], 9)], TEAL, 1.4)
    c.setDash()
    chain(arc, INK, 2.6)
    chain([x, b, k, d], RUST, 1.7, close=True)
    for z, label, dx, dy in [(x, "X", 7, 3), (d, "D", 8, -4), (b, "B", -17, -4),
                             (k, "C", -12, -16), ((0, 0), "O", 6, -7)]:
        px, py = xy(z)
        c.setFillColor(RUST if z in (b, k) else INK)
        c.circle(px, py, 3.8, stroke=0, fill=1)
        line(c, px+dx, py+dy, label, 12, "Helvetica-Bold")
    line(c, 356, 573, "Two supports", 14, "Helvetica-Bold", TEAL)
    for j, msg in enumerate(["Both red corners lie", "above the baseline", "and left of the vertical", "support through O."]):
        line(c, 356, 548-18*j, msg, 14, "Times-Roman")
    line(c, 356, 452, "The remaining arc", 14, "Helvetica-Bold", TEAL)
    for j, msg in enumerate(["The shaded hull stops", "at the dashed line.", "B lies beyond it."]):
        line(c, 356, 427-18*j, msg, 14, "Times-Roman")
    rule(c, 350)
    for px, name, value in [(70, "Supported marks", len(result["marks"])), (235, "Gaps", result["gaps"]),
                            (410, "Excess at B", str(F(x[0]-b[0])))]:
        line(c, px, 319, name, 12, "Helvetica-Bold", TEAL)
        line(c, px, 287, str(value), 21, "Helvetica-Bold", INK)
    rule(c, 258)
    line(c, 66, 221, "Reading the diagram", 14, "Helvetica-Bold", TEAL)
    line(c, 66, 193, "The dark arc runs from X through O to D. The square shows the", 14, "Times-Roman")
    line(c, 66, 172, "two test positions for this chord. Only X and D are fixed on the curve.", 14, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {SLABGLUES[0][1]}", 11.6, "Helvetica-Bold", TEAL)



TURNBARRIERS = (("turnbarrier", "The sharp angle for the forward arc hull test"),)


def turnbarriers_cover(c, starts):
    """A138. The two arms project between their respective hull contacts."""
    import json
    from math import sin, cos, pi
    from turnbarrier import check

    result = check(json.loads((ROOT/"examples"/"turnbarrier.json").read_text()))
    k = float(result["k"])
    radius, e, w = 40, .04, 80-2*k+.01
    frame(c, "A138", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "A limit of the hull test", 25, "Helvetica-Bold")
    line(c, 66, 659, "Two gaps obstruct every winding loop of chords.", 16, "Times-Italic", TEAL)
    rule(c, 641)

    def xy(x, y):
        return 100+5.25*x, 596-5.25*y

    def draw(points, color, width):
        path = c.beginPath()
        path.moveTo(*xy(*points[0]))
        for z in points[1:]:
            path.lineTo(*xy(*z))
        c.setStrokeColor(color)
        c.setLineWidth(width)
        c.drawPath(path, stroke=1, fill=0)

    outer, inner = [], []
    for j in range(241):
        t = pi*j/240
        x, y = radius-k-radius*cos(t), 4+radius*sin(t)
        outer.append((x, y))
        inner.append((x+k*cos(t)+e*sin(t), y-k*sin(t)+e*cos(t)))
    c.setDash(4, 4)
    draw([(-k, 1), (0, 0), (w, 0)], "#7995A2", 1)
    c.setDash()
    draw([(-k, 1)]+outer+[(80-k, 1-.01/k), (w, 0)], TEAL, 2)
    draw([(0, 0), (1, 1), (-k, 1)], TEAL, 1.8)
    draw([(0, 0), (1, 1), (0, 1)]+inner+[(80-2*k, 1-.01/k-e), (w, 0)], RUST, 1.7)
    for pt, tag in [((0, 0), "q"), ((w, 0), "p")]:
        px, py = xy(*pt)
        c.setFillColor(INK)
        c.circle(px, py, 3.5, stroke=0, fill=1)
        line(c, px-4, py+10, tag, 13, "Helvetica-Bold")
    for j, (color, name) in enumerate([(TEAL, "Outer arm"), (RUST, "Inner arm")]):
        y = 546-23*j
        c.setStrokeColor(color)
        c.setLineWidth(2)
        c.line(230, y, 256, y)
        line(c, 268, y-4, name, 13, "Helvetica-Bold", color)
    line(c, 192, 475, "The arms start together at q and end", 14, "Times-Roman")
    line(c, 192, 454, "at p. The small oscillations near q", 14, "Times-Roman")
    line(c, 192, 433, "are too fine to show at this scale.", 14, "Times-Roman")
    rule(c, 345)
    for x, name, value in [(70, "Larger turns", 2), (220, "Maximum tangent", str(result["max_turn_tangent"])),
                           (410, "Square side", str(result["k"]))]:
        line(c, x, 315, name, 12, "Helvetica-Bold", TEAL)
        line(c, x, 284, str(value), 20, "Helvetica-Bold", INK)
    rule(c, 254)
    line(c, 66, 221, "What fails", 14, "Helvetica-Bold", TEAL)
    line(c, 66, 193, "Every winding loop has a chord with both added corners strictly in", 14, "Times-Roman")
    line(c, 66, 172, "its forward arc hull. The vertical segments near q still carry a square.", 14, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {TURNBARRIERS[0][1]}", 11.6, "Helvetica-Bold", TEAL)



RAYPAIRS = (("raypair", "Two independent extensions from a support point"),)


def raypairs_cover(c, starts):
    """A139. Two members of one exact family on the same polygonal arc."""
    import json
    from raypair import check, _input, _rays
    from itinerary import _at
    from sight import _step
    from endpoint import sub

    data = json.loads((ROOT/"examples"/"raypair.json").read_text())
    result = check(data, True)
    row, = [z for z in result["families"] if len(z["meets"]) == 2]
    poly, p, lo, hi = _input(data)
    frame(c, "A139", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "A family on two rays", 25, "Helvetica-Bold")
    line(c, 66, 659, "Two extensions on the same arc, with the same pivot.", 16, "Times-Italic", TEAL)
    rule(c, 641)
    for x0, key, title in [(90, "S", "Only Q moves farther"), (345, "Q", "Only S moves farther")]:
        end = row["ends"][key]
        v = poly[p]
        r = _at(poly, end["R"])
        s, q = _rays(sub(r, v))
        a, d = end["scales"]
        pts = [v, _step(v, s, a), _step(v, q, d), r]

        def xy(z):
            return x0+17*float(z[0]), 448+17*float(z[1])

        def path(points, color, width):
            c.setLineWidth(width)
            c.setStrokeColor(color)
            for x, y in zip(points, points[1:]):
                c.line(*xy(x), *xy(y))

        line(c, x0-16, 596, title, 14, "Helvetica-Bold", TEAL)
        c.setDash(3, 3)
        path([pts[0], _step(v, s, 1), _step(v, q, 1), r, v], "#96ADBA", 1)
        c.setDash()
        path(poly[:5], INK, 2)
        path(pts+[pts[0]], TEAL, 1.3)
        path([v, pts[2]], TEAL, .85)
        for j, (z, name, dx, dy) in enumerate(zip(pts, "VSQR", [-6, 4, -6, -15], [-17, -15, 9, 6])):
            px, py = xy(z)
            c.setFillColor(RUST if name in "SQ" and name != key else TEAL)
            c.circle(px, py, 3.3, stroke=0, fill=1)
            line(c, px+dx, py+dy, name, 10, "Helvetica-Bold")
        line(c, x0-16, 391, f"Factors     {a}    and    {d}", 12, "Times-Roman")
    rule(c, 362)
    for x, title, number in [(69, "Clock intervals", result["cells"]),
                             (226, "Components", len(result["families"])),
                             (389, "Joining both faces", result["spanning"])]:
        line(c, x, 328, title, 12, "Helvetica-Bold", TEAL)
        line(c, x, 296, str(number), 21, "Helvetica-Bold")
    rule(c, 263)
    line(c, 66, 224, "What stays fixed", 14, "Helvetica-Bold", TEAL)
    line(c, 66, 196, "All four vertices stay on the polygon in the order V, S, Q, R.", 14, "Times-Roman")
    line(c, 66, 175, "Dashes mark the edges of the square before extension.", 14, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {RAYPAIRS[0][1]}", 11.6, "Helvetica-Bold", TEAL)



GAPRETURNS = (("gapreturn", "Three returns to the same open gap"),)


def gapreturns_cover(c, starts):
    """A140. All three pairs on the example, drawn from the exact samples."""
    import json
    from gapreturn import check
    from pocket import _corners

    data = json.loads((ROOT/"examples"/"gapreturn.json").read_text())
    poly = data["polygon"]
    gap, = check(data, True)["gaps"]
    a, b = gap["gap"]
    frame(c, "A140", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "Returns at a chord endpoint", 24, "Helvetica-Bold")
    line(c, 66, 659, "Which pairs of vertices reach the open arc together?", 16, "Times-Italic", TEAL)
    rule(c, 641)
    for x, row, caption in zip((129, 301, 473), gap["original"]["samples"],
                               ("Q inside", "S inside", "R outside"), strict=True):
        line(c, x-52, 594, row["reading"], 15, "Helvetica-Bold", TEAL)

        def xy(p):
            return x+13*float(p[0]), 462+13*float(p[1])

        def path(points, color, width):
            c.setLineWidth(width)
            c.setStrokeColor(color)
            for u, v in zip(points, points[1:]):
                c.line(*xy(u), *xy(v))

        pts = [poly[a], *_corners(poly[a], row["w"])]
        path(poly[b:]+[poly[a]], "#879CAA", 1.1)
        c.setDash(2, 2)
        path([poly[a], poly[b]], "#879CAA", .9)
        c.setDash()
        path(poly[a:b+1], INK, 2)
        path(pts+[pts[0]], TEAL, 1.15)
        for key, point in zip("VSQR", pts):
            c.setFillColor(TEAL if key == "V" or key in row["reading"] else RUST)
            c.circle(*xy(point), 3.1, stroke=0, fill=1)
        line(c, x-52, 426, caption, 13, "Times-Roman", RUST)
    rule(c, 393)
    line(c, 66, 356, "How to read the three squares", 14, "Helvetica-Bold", TEAL)
    line(c, 66, 326, "The dark arc is the gap. The dashed line joins its endpoints.", 14, "Times-Roman")
    line(c, 66, 304, "The red point is the only corner off the curve.", 14, "Times-Roman")
    rule(c, 266)
    line(c, 66, 227, "Why this example fails the test", 14, "Helvetica-Bold", TEAL)
    line(c, 66, 198, "The three squares have the same pole labels at the left endpoint.", 14, "Times-Roman")
    line(c, 66, 176, "Those labels require returns at the right endpoint, where none occur.", 14, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {GAPRETURNS[0][1]}", 11.6, "Helvetica-Bold", TEAL)


CORNERCONES = (("cornercone", "Two concentric chords at a hull corner"),)


def cornercones_cover(c, starts):
    """A141. Two parallel chords, with a common perpendicular bisector."""
    import math

    frame(c, "A141", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "Two circles at one corner", 25, "Helvetica-Bold")
    line(c, 66, 659, "Equal chords force the same angular spread on both arms.", 16, "Times-Italic", TEAL)
    rule(c, 641)
    ox, oy, h = 306, 353, 47
    c.setLineWidth(.8)
    c.setStrokeColor("#B5C3CD")
    c.line(84, oy, 528, oy)
    for dy in (61, 189):
        radius = math.hypot(dy, h)
        c.arc(ox-radius, oy-radius, ox+radius, oy+radius, 0, 180)
    c.setDash(3, 3)
    c.line(ox, oy, ox, oy+210)
    c.setDash()
    for dy, color, letters in [(189, TEAL, "VR"), (61, RUST, "SQ")]:
        c.setStrokeColor(color)
        c.setLineWidth(1.1)
        for s, letter in zip((-1, 1), letters):
            x, y = ox+s*h, oy+dy
            c.line(ox, oy, x, y)
            line(c, x+16*s-4, y+6, letter, 12, "Helvetica-Bold", color)
        c.setLineWidth(2)
        c.line(ox-h, oy+dy, ox+h, oy+dy)
    c.setStrokeColor(INK)
    c.setLineWidth(1.6)
    for x in (ox-h, ox+h):
        c.line(x, oy+61, x, oy+189)
        for y in (oy+61, oy+189):
            c.setFillColor(INK)
            c.circle(x, y, 3.4, stroke=0, fill=1)
    c.circle(ox, oy, 2.8, stroke=0, fill=1)
    line(c, ox-5, oy-18, "O", 12, "Helvetica-Bold")
    line(c, 419, 568, "Distance between", 12, "Helvetica")
    line(c, 419, 551, "the chords", 12, "Helvetica")
    line(c, 419, 528, "128", 17, "Helvetica-Bold")
    line(c, 110, 568, "Chord length", 12, "Helvetica")
    line(c, 110, 544, "94", 17, "Helvetica-Bold")
    rule(c, 306)
    line(c, 66, 267, "What the rectangle forces", 14, "Helvetica-Bold", TEAL)
    line(c, 66, 235, "Both chords are centered on the same ray from O.", 14, "Times-Roman")
    line(c, 66, 213, "The distance between chords exceeds their length. The cotangent of", 14, "Times-Roman")
    line(c, 66, 191, "the half-angle therefore drops by more than two from VR to SQ.", 14, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {CORNERCONES[0][1]}", 11.6, "Helvetica-Bold", TEAL)


LEGCROSSINGS = (("legcross", "Two lines through the missing corner"),)


def legcrossings_cover(c, starts):
    """A142. Both intersections with the opposite line in the exact example."""
    import json
    from legcross import _input, check
    from itinerary import _at
    from split import _mix

    data = json.loads((ROOT/"examples"/"legcross.json").read_text())
    result = check(data, True)
    poly, pocket, v, s, q, r = _input(data)
    pts = [_at(poly, v), _at(poly, s), _at(poly, q), r]
    hits = result["readings"]["S on QR"]["crossings"]
    a, b = [_mix(pts[2], r, row["interval"][0]) for row in hits]
    frame(c, "A142", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "When one side stays outside", 25, "Helvetica-Bold")
    line(c, 66, 659, "Two crossings on the other line, both on the arc from S to A.", 16, "Times-Italic", TEAL)
    rule(c, 641)

    def xy(z):
        return 287+40*float(z[0]), 348+40*float(z[1])

    def path(vertices, color, width):
        c.setStrokeColor(color)
        c.setLineWidth(width)
        for x, y in zip(vertices, vertices[1:]):
            c.line(*xy(x), *xy(y))

    boundary = c.beginPath()
    boundary.moveTo(*xy(pocket[0]))
    for z in pocket[1:]:
        boundary.lineTo(*xy(z))
    boundary.close()
    c.setFillColor("#EAF5F4")
    c.drawPath(boundary, stroke=0, fill=1)
    path(poly, "#9FB0BA", 1.2)
    path(pocket[:-1], INK, 2)
    c.setDash(4, 4)
    path([pocket[0], pocket[-2]], TEAL, 1)
    c.setDash()
    path(pts+[pts[0]], TEAL, 1.8)
    path([pts[2], b], RUST, 1.6)
    for name, point, x, y in zip(["A", "S", "Q", "R", "T", "U"], pts+[a, b],
                                  [-3, 9, -14, -18, -13, -17], [-17, -11, 7, 6, 9, -8]):
        c.setFillColor(RUST if name in "TU" else TEAL)
        c.circle(*xy(point), 3.6, stroke=0, fill=1)
        u, w = xy(point)
        line(c, u+x, w+y, name, 11, "Helvetica-Bold")
    rule(c, 303)
    line(c, 66, 267, "The parameter on the line from Q through R", 14, "Helvetica-Bold", TEAL)
    for x, text, value in [(70, "Q", "0"), (191, "T", "1 / 2"), (314, "R", "1"), (438, "U", "8 / 5")]:
        line(c, x, 230, text, 12, "Helvetica-Bold", TEAL)
        line(c, x, 199, value, 20, "Helvetica-Bold")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {LEGCROSSINGS[0][1]}", 11.6, "Helvetica-Bold", TEAL)


PAIRAREAS = (("pairarea", "Equal area for the two completed corners"),)


def pairareas_cover(c, starts):
    """A143. Equal scales, with one layer per projected clock polygon."""
    import json
    from pairarea import _input, _pieces, check

    data = json.loads((ROOT/"examples"/"pairarea.json").read_text())
    label = (0, -1)
    pieces = [(p, r) for b, p, r in _pieces(*_input(data)) if b == label]
    row, = [z for z in check(data)["labels"] if z["pair"] == label]
    frame(c, "A143", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "Equal area with multiplicity", 25, "Helvetica-Bold")
    line(c, 66, 659, "The two corners cover different regions of the plane.", 16, "Times-Italic", TEAL)
    rule(c, 641)
    for j, (x, title, key) in enumerate([(72, "Interior point P", "P"), (326, "Exterior point R", "R")]):
        loops = [pair[j] for pair in pieces]
        xs = [z[0] for path in loops for z in path]
        ys = [z[1] for path in loops for z in path]

        def xy(p):
            return (x+88+.54*float(p[0]-(min(xs)+max(xs))/2),
                    503+.54*float(p[1]-(min(ys)+max(ys))/2))

        line(c, x, 603, title, 15, "Helvetica-Bold", TEAL)
        c.saveState()
        c.setFillColor(TEAL)
        c.setFillAlpha(.42)
        for loop in loops:
            shape = c.beginPath()
            shape.moveTo(*xy(loop[0]))
            for z in loop[1:]:
                shape.lineTo(*xy(z))
            shape.close()
            c.drawPath(shape, stroke=0, fill=1)
        c.restoreState()
        line(c, x, 393, f"Image area     {float(row[key]['area']):,.2f}", 12.5, "Helvetica-Bold")
        line(c, x, 370, f"Peak multiplicity     {row[key]['peak']}", 12, "Helvetica")
    rule(c, 343)
    line(c, 66, 306, "Total area for either corner, counting every sheet", 14, "Helvetica-Bold", TEAL)
    for x, caption, key in [(66, "Positive", "positive"), (236, "Negative", "negative"), (406, "Combined", "mass")]:
        line(c, x, 267, caption, 12, "Helvetica-Bold")
        line(c, x, 237, f"{float(row['P'][key]):,.2f}", 19, "Helvetica-Bold")
    line(c, 66, 183, "Pole labels (0, -1). Both plots use the same scale. Darker regions overlap.", 12.5, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {PAIRAREAS[0][1]}", 11.6, "Helvetica-Bold", TEAL)


TILTCUTS = (("tiltcut", "Prescribing a direction at a hull corner"),)


def tiltcuts_cover(c, starts):
    """A144. Projection stops and the corresponding paths in the two clocks."""
    import json
    from tiltcut import _input, check

    data = json.loads((ROOT/"examples"/"tiltcut.json").read_text())
    arms, _, _ = _input(data)
    case = check(data, True)["cuts"][0]
    frame(c, "A144", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "Two paths force a heading", 25, "Helvetica-Bold")
    line(c, 66, 659, "One path for each sign of the projection.", 16, "Times-Italic", TEAL)
    rule(c, 641)
    line(c, 72, 603, "Folded arms", 15, "Helvetica-Bold", TEAL)
    line(c, 331, 603, "Paths in the two clocks", 15, "Helvetica-Bold", TEAL)

    def physical(z):
        return 167+10*float(z[0]), 417+10*float(z[1])

    def clock(z):
        return 339+31*float(z[0]), 410+31*float(z[1])

    def draw(path, xy, color, weight, dots=False):
        c.saveState()
        c.setStrokeColor(color)
        c.setFillColor(color)
        c.setLineWidth(weight)
        for p, q in zip(path, path[1:]):
            c.line(*xy(p), *xy(q))
        if dots:
            for z in path:
                c.circle(*xy(z), 3.7, stroke=0, fill=1)
        c.restoreState()

    for arm in arms:
        draw(arm, physical, INK, 1.6)
    draw([(0, 5.3), (0, 0), (5.3, 0)], clock, INK, 1)
    line(c, 143, 409, "O", 11, "Helvetica")
    line(c, 72, 548, "X", 11, "Helvetica-Bold")
    line(c, 253, 548, "Y", 11, "Helvetica-Bold")
    line(c, 327, 573, "c", 11, "Times-Italic")
    line(c, 507, 405, "b", 11, "Times-Italic")
    for key, color in [("positive", TEAL), ("negative", RUST)]:
        legs = case[key]["legs"]
        b, d = (leg["clock"] for leg in legs)
        draw([(b, 0), (b, d), (0, d)], clock, color, 2.5, True)
        for leg in legs:
            if "signed_height" in leg:
                height = float(leg["signed_height"])
                draw([(x, (height+2*x)/3) for x in (-4, 7)], physical, color, 1.2)
                break
        for leg in legs:
            draw([leg["stop"]], physical, color, 1, True)
    rule(c, 362)
    line(c, 66, 326, "Ray (3, 2)     /     first hits measured from O", 14, "Helvetica-Bold")
    for j, (key, color, title) in enumerate([("positive", TEAL, "Above"), ("negative", RUST, "Below")]):
        legs = case[key]["legs"]
        b, d = (leg["clock"] for leg in legs)
        y = 282-36*j
        line(c, 66, y, title, 13, "Helvetica-Bold", color)
        line(c, 167, y, f"Incoming clock   {b}", 12, "Helvetica")
        line(c, 366, y, f"Outgoing clock   {d}", 12, "Helvetica")
    line(c, 66, 195, "On the lower cut, X reaches the outer circle. Its fixed leg is excluded by size.", 12.4, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {TILTCUTS[0][1]}", 11.6, "Helvetica-Bold", TEAL)


ARMGAPS = (("armgap", "Exact centering from separation across scales"),)


def armgaps_cover(c, starts):
    """A145. Stopped arms and lower contributions on the actual input bands."""
    import json
    from armgap import _input, check

    data = json.loads((ROOT/"examples"/"armgap.json").read_text())
    arms, radii = _input(data)
    out = check(data, True)
    frame(c, "A145", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "Separation across scales", 25, "Helvetica-Bold")
    line(c, 66, 659, "How much angular increase can the two arms sustain?", 16, "Times-Italic", TEAL)
    rule(c, 641)
    line(c, 66, 604, "Two folded arms", 14, "Helvetica-Bold", TEAL)
    line(c, 316, 604, "Integral by radial band", 14, "Helvetica-Bold", TEAL)
    c.saveState()
    c.setStrokeColor("#C8D6DB")
    c.setLineWidth(.8)
    for r in radii[:4]:
        radius = 7*float(r)
        c.arc(168-radius, 426-radius, 168+radius, 426+radius, 0, 180)
    for arm, color in zip(arms, (INK, TEAL)):
        c.setStrokeColor(color)
        c.setLineWidth(1.9)
        c.setFillColor(color)
        points = [(168+7*float(x), 426+7*float(y)) for x, y in arm]
        for p, q in zip(points, points[1:]):
            c.line(*p, *q)
            c.circle(*q, 2.6, stroke=0, fill=1)
    c.restoreState()
    line(c, 163, 407, "O", 11, "Helvetica-Bold")
    for j, row in enumerate(out["bands"]):
        y = 555-28*j
        line(c, 316, y, f"{row['hi']} to {row['lo']}", 11.3, "Helvetica")
        c.saveState()
        c.setFillColor(TEAL)
        value = float(row["integral_lower"])
        c.rect(398, y-1, 605*value, 10, stroke=0, fill=1)
        c.restoreState()
        line(c, 497, y, f"{value:.4f}", 11.5, "Helvetica")
    rule(c, 370)
    line(c, 66, 331, "Lower bound over all six bands", 14, "Helvetica-Bold", TEAL)
    line(c, 66, 277, "4,881,655,711 / 6,000,000,000", 22, "Helvetica-Bold")
    line(c, 66, 242, "Each band uses a lower bound on the distance to the opposite arm.", 12.7, "Times-Roman")
    line(c, 66, 219, "The plotted values are rounded. The total is rational.", 12.7, "Times-Roman")
    line(c, 66, 182, "Divergence at zero requires a separate argument.", 12.7, "Times-Italic", RUST)
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {ARMGAPS[0][1]}", 11.6, "Helvetica-Bold", TEAL)


SPANJOINS = (("spanjoin", "A square from the narrower arm at each corner"),)


def spanjoins_cover(c, starts):
    """A146. The oscillating side in section 4, at the true aspect ratio."""
    from math import sin

    frame(c, "A146", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "A square despite overlapping rays", 24, "Helvetica-Bold")
    line(c, 66, 659, "One edge has infinite length. The other three are straight.", 16, "Times-Italic", TEAL)
    rule(c, 641)
    c.saveState()
    c.setStrokeColor(INK)
    c.setLineWidth(1.6)
    c.line(86, 504, 305, 558.75)
    c.line(86, 504, 305, 449.25)
    c.line(305, 449.25, 524, 504)
    c.saveState()
    c.setStrokeColor("#99ACB5")
    c.setLineWidth(.85)
    c.setDash(3, 3)
    c.line(305, 558.75, 524, 504)
    c.restoreState()
    c.setStrokeColor(TEAL)
    c.setLineWidth(1.15)
    path = c.beginPath()
    path.moveTo(305, 558.75)
    u = 1.
    while u > .03:
        u -= min(.002, .09*u**3)
        h = (1-u)**2*sin(1/u**2)+u
        path.lineTo(524-219*u, 504+54.75*u*h)
    path.lineTo(524, 504)
    c.drawPath(path)
    c.setFillColor(RUST)
    c.circle(524, 504, 3, stroke=0, fill=1)
    c.restoreState()
    line(c, 67, 519, "(-4, 0)", 11, "Helvetica")
    line(c, 291, 572, "(0, 1)", 11, "Helvetica")
    line(c, 290, 427, "(0, -1)", 11, "Helvetica")
    line(c, 505, 519, "(4, 0)", 11, "Helvetica-Bold", RUST)
    line(c, 66, 385, "The dashed line is the hull chord. Oscillations are truncated at the right tip.", 12.3, "Times-Roman")
    rule(c, 356)
    line(c, 66, 316, "Limiting directions at the right tip", 15, "Helvetica-Bold", TEAL)
    line(c, 66, 274, "Incoming", 12.6, "Helvetica-Bold")
    line(c, 166, 274, "One ray along the lower side", 12.6, "Helvetica")
    line(c, 66, 245, "Outgoing", 12.6, "Helvetica-Bold")
    line(c, 166, 245, "Every ray between the two hull sides", 12.6, "Helvetica")
    line(c, 66, 194, "The narrower width is zero while the joint spread is positive.", 14, "Times-Italic", TEAL)
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {SPANJOINS[0][1]}", 11.6, "Helvetica-Bold", TEAL)


LIDJUMPS = (("lidjump", "Three signed counts on one supporting line"),)


def lidjumps_cover(c, starts):
    """A147. The two line contacts whose contributions cancel without labels."""
    import json
    from lidjump import _input, check
    from itinerary import _at

    data = json.loads((ROOT/"examples"/"lidjump.json").read_text())
    poly, end = _input(data)
    report = check(data, True)
    frame(c, "A147", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "Two hits cancel on the chord", 24, "Helvetica-Bold")
    line(c, 66, 659, "The two angle labels keep their contributions separate.", 16, "Times-Italic", TEAL)
    rule(c, 641)

    def xy(p):
        return 452+2.21*float(p[0]), 423+2.21*float(p[1])

    def draw(points, color, width):
        c.setLineWidth(width)
        c.setStrokeColor(color)
        for a, b in zip(points, points[1:]):
            c.line(*xy(a), *xy(b))

    c.saveState()
    draw([(-172, 0), (35, 0)], "#A8BFC5", .9)
    draw(poly, INK, 1.25)
    for row in report["hits"]:
        if row["part"] != "lid":
            continue
        color = TEAL if row["sign"] > 0 else RUST
        p = tuple(a+row["position"]*(b-a) for a, b in zip(poly[0], poly[end]))
        points = [p]+[_at(poly, t) for t in row["clocks"]]+[p]
        draw(points, color, 2.1)
        c.setFillColor(color)
        for z in points:
            c.circle(*xy(z), 2.7, stroke=0, fill=1)
    c.restoreState()
    line(c, 297, 402, "A", 11.5, "Helvetica-Bold")
    line(c, 458, 402, "B", 11.5, "Helvetica-Bold")
    line(c, 66, 371, "Only the two completions on the open chord are shown.", 12, "Times-Roman")
    rule(c, 346)
    for x, label in [(66, "Labels (k, j)"), (220, "Before A"), (341, "Open chord"), (475, "Past B")]:
        line(c, x, 312, label, 12, "Helvetica-Bold")
    for j, row in enumerate(report["comparison"]):
        y = 269-37*j
        color = RUST if row["direct"][1] < 0 else TEAL
        line(c, 66, y, str(row["pair"]), 14.2, "Helvetica-Bold", color)
        for x, value in zip((237, 366, 489), row["direct"]):
            line(c, x, y, f"{value:+d}" if value else "0", 15, "Helvetica-Bold", color)
    line(c, 66, 181, "Six contacts in total. Three before A have combined degree -1.", 13, "Times-Italic")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {LIDJUMPS[0][1]}", 11.6, "Helvetica-Bold", TEAL)


RAYSWEEPS = (("raysweep", "A connected family through three quadrants"),)


def raysweeps_cover(c, starts):
    """A148. A piecewise constant profile from the four exact J contacts."""
    import json
    from math import atan2, degrees
    from raysweep import check

    data = json.loads((ROOT/"examples"/"raysweep.json").read_text())
    out = check(data, True)

    def angle(v):
        return degrees(atan2(v[1], v[0])) % 360

    def xpos(t):
        return 120+33*(t-121)

    def ypos(value):
        return 465+63*value

    squares = sorted((angle(row["vector"])+360*row["turns"], row["sign"])
                     for row in out["squares"])
    frame(c, "A148", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "Four changes of exterior degree", 24, "Helvetica-Bold")
    line(c, 66, 659, "Each jump comes from an inscribed square.", 16, "Times-Italic", TEAL)
    rule(c, 641)
    line(c, 66, 606, "Degree", 13, "Helvetica-Bold")
    c.saveState()
    for value in (1, 0, -1):
        line(c, 75, ypos(value)-4, str(value), 11.5, "Helvetica-Bold")
        c.setLineWidth(.75)
        c.setStrokeColor("#B4C8D2")
        c.line(102, ypos(value), 548, ypos(value))
    y = 0
    x = 102
    for t, sign in squares+[(134, 0)]:
        a = min(548, xpos(t))
        b = y-sign
        c.setStrokeColor(TEAL)
        c.setLineWidth(2.7)
        c.line(x, ypos(y), a, ypos(y))
        if sign:
            c.saveState()
            c.setDash(2, 2)
            c.setStrokeColor(RUST)
            c.setLineWidth(1)
            c.line(a, ypos(y), a, ypos(b))
            c.restoreState()
            line(c, a-19, 366, f"{t:.2f}°", 10.5, "Helvetica-Bold", RUST)
        x, y = a, b
    c.setFillColor(INK)
    for row in out["rays"]:
        t = angle(row["ray"])
        if 121 <= t <= 134:
            c.circle(xpos(t), ypos(row["degrees"][0]["direct"]), 3.8, fill=1, stroke=0)
    c.restoreState()
    line(c, 138, 330, "Lifted heading in degrees from the hull chord", 12.5, "Helvetica")
    rule(c, 302)
    line(c, 66, 263, "A six-vertex polygon with equal endpoint readings", 14, "Helvetica-Bold", TEAL)
    line(c, 66, 226, "The line uses the endpoint degree and the signed squares on the complementary arc.", 12, "Times-Roman")
    line(c, 66, 204, "Dots give independent counts at rational directions. Angles are rounded for display.", 12, "Times-Roman")
    line(c, 66, 182, "At a jump the corresponding exterior contact reaches the curve.", 12, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {RAYSWEEPS[0][1]}", 11.6, "Helvetica-Bold", TEAL)


RECTDEGREES = (("rectdegree", "From exterior completions to inscribed rectangles"),)


def rectdegrees_cover(c, starts):
    """A149. All three exact rectangles of one label in a fixed direction."""
    import json
    from itinerary import _at
    from rectdegree import _chart, check

    data = json.loads((ROOT/"examples"/"rectdegree.json").read_text())
    poly, _ = _chart(data)
    out = check(data, True)
    hits = out["rays"][0]["comparisons"][1]["hits"]
    frame(c, "A149", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "Three rectangles, one direction", 25, "Helvetica-Bold")
    line(c, 66, 659, "The signed count survives when all four corners reach the curve.", 15, "Times-Italic", TEAL)
    rule(c, 641)
    line(c, 66, 606, "Short-side direction (-3, 4) in the hull chord frame", 14, "Helvetica-Bold", TEAL)
    xs, ys = zip(*poly[:-1])
    width, height = max(xs)-min(xs), max(ys)-min(ys)
    scale = min(130/float(width), 145/float(height))
    for i, row in enumerate(sorted(hits, key=lambda z: z["a"])):
        cx = 141+165*i
        color = TEAL if row["sign"] > 0 else RUST

        def xy(z):
            return (cx+scale*float(z[0]-min(xs)-width/2),
                    497+scale*float(z[1]-min(ys)-height/2))

        c.saveState()
        c.setStrokeColor(INK)
        c.setLineWidth(1.1)
        for p, q in zip(poly, poly[1:]):
            c.line(*xy(p), *xy(q))
        c.setStrokeColor(color)
        c.setFillColor(color)
        c.setLineWidth(2.15)
        vertices = [_at(poly, clock) for clock in row["clocks"]]
        for p, q in zip(vertices, vertices[1:]+vertices[:1]):
            c.line(*xy(p), *xy(q))
            c.circle(*xy(p), 2.45, stroke=0, fill=1)
        c.restoreState()
        line(c, cx-51, 391, f"Aspect ratio   {float(row['a']):.3f}", 11.6, "Helvetica-Bold")
        line(c, cx-27, 365, f"Sign   {row['sign']:+d}", 13.6, "Helvetica-Bold", color)
    rule(c, 331)
    line(c, 66, 289, "Same degree on both sides of the comparison", 14.5, "Helvetica-Bold")
    for x, name, value in [(66, "Exterior squares", "+1"), (310, "Inscribed rectangles", "+1 + 1 - 1 = +1")]:
        line(c, x, 249, name, 12, "Helvetica-Bold", TEAL)
        line(c, x, 220, value, 19, "Helvetica-Bold")
    line(c, 66, 174, "All panels use the same polygon. The aspect ratios are rounded for display.", 12.4, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {RECTDEGREES[0][1]}", 11.6, "Helvetica-Bold", TEAL)


AXISREADS = (("axisread", "Choosing an observer for an inscribed rectangle"),)


def axisreads_cover(c, starts):
    """A150. Midpoint geometry in the observer frame."""
    from math import hypot
    frame(c, "A150", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "Two chords, one observer", 25, "Helvetica-Bold")
    line(c, 66, 659, "At the midpoint fraction the two radii decrease by the same amount.", 14.5, "Times-Italic", TEAL)
    rule(c, 641)
    x, y, outer, inner, dy = 198, 485, 118, 30, 30
    c.saveState()
    c.setStrokeColor(TEAL)
    c.setLineWidth(1.2)
    for dx in (outer, inner):
        c.circle(x, y, hypot(dx, dy), stroke=1, fill=0)
    c.setStrokeColor(INK)
    c.setLineWidth(0.9)
    c.setDash(3, 3)
    for dx, offset in ((outer, 0), (outer, dy), (inner, dy)):
        c.line(x, y, x+dx, y+offset)
    c.setDash()
    c.setFillColor(INK)
    c.circle(x, y, 2.6, fill=1, stroke=0)
    c.setStrokeColor(RUST)
    c.setFillColor(RUST)
    c.setLineWidth(2.0)
    c.rect(x+inner, y-dy, outer-inner, 2*dy, stroke=1, fill=0)
    for dx, offset in ((inner, dy), (inner, -dy), (outer, dy), (outer, -dy)):
        c.circle(x+dx, y+offset, 3.0, fill=1, stroke=0)
    c.restoreState()
    for dx, offset, name in [(-17, -6, "Z"), (20, 39, "S"), (20, -48, "Q"),
                              (122, 37, "P"), (122, -47, "R")]:
        line(c, x+dx, y+offset, name, 13, "Helvetica-Bold")
    for top, label_text, first_text, second_text in [
            (558, "Outer chord  PR", "R lies on the gap.", "P is on the other arc."),
            (474, "Inner chord  SQ", "The same length,", "closer to the observer."),
            (390, "Common axis", "Z and both midpoints", "lie on one line.")]:
        line(c, 367, top, label_text, 12, "Helvetica-Bold", TEAL)
        line(c, 367, top-21, first_text, 12, "Times-Roman")
        line(c, 367, top-37, second_text, 12, "Times-Roman")
    rule(c, 319)
    line(c, 66, 282, "Signed counts in the six-vertex example", 15, "Helvetica-Bold")
    for i, (location, degree) in enumerate([("1/10", "+1"), ("1/4", "0"), ("2/5", "-1"), ("1/2", "0")]):
        col = 66+121*i
        line(c, col, 244, f"Observer   {location}", 11.4, "Helvetica-Bold", TEAL)
        line(c, col, 218, degree, 18, "Helvetica-Bold", RUST if degree == "-1" else INK)
    line(c, 66, 173, "The diagram illustrates the geometry. The counts below it include square corrections.", 12, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {AXISREADS[0][1]}", 11.6, "Helvetica-Bold", TEAL)

SIDEFANS = (("sidefan", "The good side count at fixed area"),)


def sidefans_cover(c, starts):
    """A151. The two ordered short sides are interchanged."""
    frame(c, "A151", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "The opposite side at fixed area", 24.5, "Helvetica-Bold")
    line(c, 66, 659, "Applying the same rule twice returns the original ordered base.", 15, "Times-Italic", TEAL)
    rule(c, 641)
    for i, (length, height) in enumerate([(72, 150), (90, 120), (100, 108)]):
        mid = 135+166*i
        x0, x1 = mid-length/2, mid+length/2
        y0, y1 = 483-height/2, 483+height/2
        c.saveState()
        c.setStrokeColor(INK)
        c.setLineWidth(1.1)
        for x in (x0, x1):
            c.line(x, y0, x, y1)
        for a, b, y, col in [(x0, x1, y1, TEAL), (x1, x0, y0, RUST)]:
            c.setStrokeColor(col)
            c.setFillColor(col)
            c.setLineWidth(2.0)
            c.line(a, y, b, y)
            for x in (a, b):
                c.circle(x, y, 2.7, fill=1, stroke=0)
            for dy in (-4, 4):
                c.line(mid, y, mid-(7 if a < b else -7), y+dy)
        c.restoreState()
        for x, y, label_text, col in [(x0, y1+10, "V", TEAL), (x1, y1+10, "R", TEAL),
                                      (x1, y0-19, "Q", RUST), (x0, y0-19, "S", RUST)]:
            line(c, x-4, y, label_text, 12, "Helvetica-Bold", col)
        line(c, mid-44, 354, f"Ratio    {height/length:.3f}", 13, "Helvetica-Bold")
    rule(c, 319)
    line(c, 66, 283, "Three equal areas, three different shapes", 15, "Helvetica-Bold")
    line(c, 66, 250, "The top base runs from V to R. Translate it to the right of that direction", 13, "Times-Roman")
    line(c, 66, 229, "by the area divided by the base length. The new base runs from Q to S.", 13, "Times-Roman")
    line(c, 66, 188, "The area prescription leaves the aspect ratio free.", 13.5, "Helvetica-Bold", TEAL)
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {SIDEFANS[0][1]}", 11.6, "Helvetica-Bold", TEAL)

FOURGOODS = (("fourgood", "Separating the four good corners"),)


def fourgoods_cover(c, starts):
    """A152. Signed gap steps from the all-good square orbits."""
    import json
    from fractions import Fraction as F
    from fourgood import _corrections
    from components import _polygon

    data = json.loads((ROOT/"examples"/"fourgood.json").read_text())
    raw, scale, _ = _polygon(data, None)
    poly = [tuple(F(t, scale) for t in p) for p in raw]
    orbits = _corrections(data, poly)
    steps = sorted((a["gap"], a["sign"]) for o in orbits for a in o["labels"])
    frame(c, "A152", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "Separating the four good corners", 23.5, "Helvetica-Bold")
    line(c, 66, 659, "Each square orbit gives four possible starting vertices.", 14.8, "Times-Italic", TEAL)
    rule(c, 641)
    line(c, 66, 606, "Signed sum of labelings below each gap", 14, "Helvetica-Bold", TEAL)
    c.saveState()
    for level in range(4):
        yy = 415+level*46
        c.setStrokeColor(INK)
        c.setLineWidth(0.45 if level == 0 else 0.15)
        c.line(91, yy, 528, yy)
        line(c, 69, yy-4, str(level), 10.4, "Helvetica-Bold")
    for g in range(7):
        xx = 91+437*g/6
        line(c, xx-3, 392, str(g), 10.3, "Helvetica")
    c.setStrokeColor(TEAL)
    c.setLineWidth(2.0)
    last, height = 91, 415
    for g, jump in steps:
        xx = 91+437*float(g)/6
        c.line(last, height, xx, height)
        c.line(xx, height, xx, height+46*jump)
        last, height = xx, height+46*jump
    c.line(last, height, 528, height)
    c.setFillColor(RUST)
    c.circle(91+437*4.9/6, 461, 4.5, stroke=0, fill=1)
    c.restoreState()
    line(c, 218, 364, "Forward gap in edge units", 12.2, "Helvetica-Bold")
    rule(c, 333)
    line(c, 66, 297, "Rectangle count at a gap of 4.9 edges", 15, "Helvetica-Bold")
    for x, title, value in [(66, "Good base", "12"), (226, "All four good", "9"), (385, "Other hits", "3")]:
        line(c, x, 260, title, 12, "Helvetica-Bold", TEAL)
        line(c, x, 234, value, 18, "Helvetica-Bold")
    line(c, 66, 194, "The nine all-good hits give a signed reading of one, matching the graph.", 12.4, "Times-Roman")
    line(c, 66, 172, "The example has seven all-good square orbits. Values at the jumps are excluded.", 12.4, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {FOURGOODS[0][1]}", 11.6, "Helvetica-Bold", TEAL)

OBSERVERBASES = (("observerbase", "A short rectangle side through an observer"),)


def observerbases_cover(c, starts):
    """A153. Third hit rounded to plot units, with the polygon clipped to the plot."""
    import json

    data = json.loads((ROOT/"examples"/"observerbase.json").read_text())
    poly = data["polygon"] + data["polygon"][:1]
    eye = data["observers"][0]
    points = [(243, 412), (417, 274), (520, 405), (346, 542)]

    def chart(pt):
        return 65+0.89*(pt[0]-205), 293+0.89*(pt[1]-220)

    frame(c, "A153", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "A short side through an observer", 23.5, "Helvetica-Bold")
    line(c, 66, 659, "The same interior point lies on five marked rectangle sides.", 14.8, "Times-Italic", TEAL)
    rule(c, 641)
    c.saveState()
    path = c.beginPath()
    path.rect(66, 300, 310, 311)
    c.clipPath(path, fill=0, stroke=0)
    c.setStrokeColor(INK)
    c.setLineWidth(1.0)
    for p, q in zip(poly, poly[1:]):
        c.line(*chart(p), *chart(q))
    c.setStrokeColor(TEAL)
    c.setLineWidth(2.2)
    for p, q in zip(points, points[1:]+points[:1]):
        c.line(*chart(p), *chart(q))
    c.setFillColor(TEAL)
    for p in points:
        c.circle(*chart(p), 3.8, fill=1, stroke=0)
    c.setFillColor(RUST)
    c.circle(*chart(eye), 5.3, fill=1, stroke=0)
    c.restoreState()
    for p, label, dx, dy in zip(points+[eye], "VSQRO", (-20, -15, 9, 1, -22), (0, -12, 1, 11, 0)):
        x, y = chart(p)
        line(c, x+dx, y+dy, label, 13, "Helvetica-Bold", RUST if label == "O" else TEAL)
    for i, (title, value) in enumerate([("Observer", "(296, 478)"), ("Signs", "-  +  -  +  -"), ("Signed count", "-1")]):
        line(c, 415, 563-i*90, title, 12, "Helvetica-Bold", TEAL)
        line(c, 415, 535-i*90, value, 16, "Helvetica-Bold")
    rule(c, 273)
    line(c, 66, 231, "One marked rectangle on the six-edge example", 15, "Helvetica-Bold")
    line(c, 66, 196, "The plot shows a portion of the polygon and the third hit in enumeration order.", 12.3, "Times-Roman")
    line(c, 66, 173, "Seven all-good square orbits occur. None contains this observer.", 12.3, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {OBSERVERBASES[0][1]}", 11.6, "Helvetica-Bold", TEAL)


MOVINGDISKS = (("movingdisk", "An interior disk chosen at a far vertex"),)


def movingdisks_cover(c, starts):
    """A154. A disk swept around the bend in the example."""
    import json
    from fractions import Fraction as F
    data = json.loads((ROOT/"examples"/"movingdisk.json").read_text())

    def chart(x, y):
        return 125+26*float(F(x)), 370+26*float(F(y))

    frame(c, "A154", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "An interior disk chosen at a far vertex", 22.5, "Helvetica-Bold")
    line(c, 66, 659, "A continuous choice of center can follow the bend of the curve.", 14.8, "Times-Italic", TEAL)
    rule(c, 641)
    c.saveState()
    c.setStrokeColor(TEAL)
    c.setLineWidth(0.7)
    for x, y in [(0, 0), (2, 0), (4, 0), (6, 0), (8, 0), (8, 2), (8, 4), (8, 6), (8, 8)]:
        c.circle(*chart(x, y), 26, fill=0, stroke=1)
    c.setLineWidth(1.9)
    c.setStrokeColor(INK)
    poly = data["polygon"]+data["polygon"][:1]
    for a, b in zip(poly, poly[1:]):
        c.line(*chart(*a), *chart(*b))
    c.setStrokeColor(RUST)
    c.line(*chart(0, 0), *chart(8, 0))
    c.line(*chart(8, 0), *chart(8, 8))
    c.setFillColor(RUST)
    for pt in [(0, 0), (8, 0), (8, 8)]:
        c.circle(*chart(*pt), 3.5, fill=1, stroke=0)
    c.restoreState()
    for i, (title, color) in enumerate([("Polygon", INK), ("Unit disks", TEAL), ("Center path", RUST)]):
        line(c, 100, 565-i*28, title, 13, "Helvetica-Bold", color)
    rule(c, 290)
    for x, label, value in [(66, "Boundary edges", "13"), (224, "Max. ratio squared", "89 / 16"), (393, "Certified side", "39 / 20")]:
        line(c, x, 255, label, 12, "Helvetica-Bold", TEAL)
        line(c, x, 225, value, 17, "Helvetica-Bold")
    line(c, 66, 182, "The certificate tests every intermediate disk, including tangencies along the walls.", 12.2, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {MOVINGDISKS[0][1]}", 11.6, "Helvetica-Bold", TEAL)


CONTACTLIFTS = (("contactlift", "An integer on arcs between disk contacts"),)


def contactlifts_cover(c, starts):
    """A155. Two possible lifts of a common ray."""
    import math
    frame(c, "A155", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "An integer on boundary arcs", 23.5, "Helvetica-Bold")
    line(c, 66, 659, "The same pair of directions can record different angle changes.", 14.8, "Times-Italic", TEAL)
    rule(c, 641)
    c.saveState()
    for x, angle, label, color in [(182, 225, "+225 degrees", TEAL), (419, -135, "-135 degrees", RUST)]:
        y = 499
        c.setStrokeColor(INK)
        c.setLineWidth(0.9)
        c.line(x, y, x+89, y)
        c.line(x, y, x-68, y-68)
        line(c, x+91, y-4, "R", 11.3, "Helvetica-Bold")
        line(c, x-80, y-78, "V", 11.3, "Helvetica-Bold")
        line(c, x-7, y+8, "O", 11.3, "Helvetica-Bold")
        c.setStrokeColor(color)
        c.setLineWidth(2.6)
        a, b = x+55, y
        for i in range(1, 91):
            t = math.radians(angle*i/90)
            xx, yy = x+55*math.cos(t), y+55*math.sin(t)
            c.line(a, b, xx, yy)
            a, b = xx, yy
        d = 1 if angle > 0 else -1
        c.line(a, b, a-4*d, b+12*d)
        c.line(a, b, a-12*d, b+4*d)
        line(c, x-48, 381, label, 13.5, "Helvetica-Bold", color)
    c.restoreState()
    rule(c, 347)
    line(c, 66, 313, "Test ray (9, -1) on the six-edge example", 14, "Helvetica-Bold")
    for x, title in [(66, "Observer"), (225, "Turn zero"), (377, "Turn minus one")]:
        line(c, x, 272, title, 12.2, "Helvetica-Bold", TEAL)
    for y, loc, value in [(241, "(346, 88)", "+1"), (213, "(355, 132)", "-1")]:
        for x, label in [(66, loc), (225, "0"), (377, value)]:
            line(c, x, y, label, 13, "Helvetica-Bold")
    line(c, 66, 174, "The table gives signed counts. Both nonzero readings come from three hits.", 12.1, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {CONTACTLIFTS[0][1]}", 11.6, "Helvetica-Bold", TEAL)


ARCFLUXES = (("arcflux", "Reading the arc integer at a fixed gap"),)


def arcfluxes_cover(c, starts):
    """A156. One transfer between adjacent clock intervals."""
    frame(c, "A156", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "Reading the arc integer at a fixed gap", 22, "Helvetica-Bold")
    line(c, 66, 659, "A crossing of the shared endpoint transfers one unit between arcs.", 14.4, "Times-Italic", TEAL)
    rule(c, 641)
    line(c, 66, 599, "First far vertex on the boundary clock", 14, "Helvetica-Bold")
    line(c, 66, 574, "Detail of one edge at a gap of 2.3 edge units", 12, "Times-Roman", TEAL)
    c.saveState()
    def clockpos(t):
        return 86+420*(t-1.39)/0.13
    c.setStrokeColor(INK)
    c.setLineWidth(0.8)
    c.line(86, 445, 506, 445)
    for k in range(140, 153, 2):
        x = clockpos(k/100)
        c.line(x, 440, x, 449)
        line(c, x-11, 422, f"{k/100:.2f}", 10.5, "Helvetica")
    cut = clockpos(1.45)
    c.setStrokeColor(RUST)
    c.setLineWidth(1.6)
    c.setDash(4, 3)
    c.line(cut, 385, cut, 523)
    c.setDash()
    line(c, cut-23, 531, "Cut 1.45", 11.2, "Helvetica-Bold", RUST)
    c.setStrokeColor(TEAL)
    c.setFillColor(TEAL)
    a, b = clockpos(1.416), clockpos(1.470)
    c.rect(a-5, 440, 10, 10, fill=1, stroke=0)
    c.circle(b, 445, 5.6, fill=1, stroke=0)
    line(c, a-35, 473, "Square", 12.5, "Helvetica-Bold", TEAL)
    line(c, b+3, 473, "Rectangle", 12.5, "Helvetica-Bold", TEAL)
    c.restoreState()
    rule(c, 351)
    for x, title in [(66, "Clock interval"), (225, "Squares"), (326, "Correction"), (444, "Total")]:
        line(c, x, 307, title, 12, "Helvetica-Bold", TEAL)
    for y, label, sq, jump, result in [(270, "0.50 to 1.45", "1", "-1", "0"), (239, "1.45 to 1.55", "0", "+1", "1")]:
        for x, value in [(66, label), (225, sq), (326, jump), (444, result)]:
            line(c, x, y, value, 13, "Helvetica-Bold")
    line(c, 66, 187, "The plotted clocks are rounded. The signs and degree comparison use exact arithmetic.", 11.6, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {ARCFLUXES[0][1]}", 11.6, "Helvetica-Bold", TEAL)


RHOMBFANS = (("rhombfan", "From an acute rhombus to an obtuse one at a fixed gap"),)


def rhombfans_cover(c, starts):
    """A157. Two rhombi with unequal parallel sides allowed in between."""
    import math
    frame(c, "A157", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "Two rhombi at the same gap", 24, "Helvetica-Bold")
    line(c, 66, 659, "How one family can join the two angle tests without a square.", 14.8, "Times-Italic", TEAL)
    rule(c, 641)
    line(c, 66, 600, "Three shapes along the comparison", 14, "Helvetica-Bold")
    c.saveState()
    for x, angle, a, b, label in [(85, 58, 1, 1, "Acute at V"), (268, 90, 1.25, 1.7, "Unequal sides"),
                                  (457, 122, 1, 1, "Obtuse at V")]:
        u = 67*math.cos(math.radians(angle))
        v = -67*math.sin(math.radians(angle))
        pts = [(x, 535), (x+a*u, 535+a*v), (x+67+b*u, 535+b*v), (x+67, 535)]
        for i, (p, q) in enumerate(zip(pts, pts[1:]+pts[:1])):
            c.setStrokeColor(TEAL if i % 2 == 0 else INK)
            c.setLineWidth(2.2 if i % 2 == 0 else 1.1)
            c.line(*p, *q)
        c.setFillColor(RUST)
        c.circle(x, 535, 3.3, stroke=0, fill=1)
        line(c, x-5, 547, "V", 11, "Helvetica-Bold", RUST)
        line(c, x+63, 547, "R", 11, "Helvetica-Bold")
        line(c, x+u*0.5-3, 387, label, 11, "Helvetica-Bold", TEAL)
    c.restoreState()
    rule(c, 352)
    line(c, 66, 311, "Seven paths on one polygon", 14, "Helvetica-Bold")
    line(c, 66, 281, "At a gap of 4.9 edge units, the signed count is +1 on all seven paths.", 12.4, "Times-Roman")
    for x, label, number in [(66, "Acute rhombi", "7"), (225, "Rectangles", "9"), (385, "Obtuse rhombi", "5")]:
        line(c, x, 232, label, 12, "Helvetica-Bold", TEAL)
        line(c, x, 204, number, 18, "Helvetica-Bold")
    line(c, 66, 171, "The diagram shows shapes only. The numbers count hits before applying signs.", 11.7, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {RHOMBFANS[0][1]}", 10.7, "Helvetica-Bold", TEAL)


MIDARCS = (("midarc", "The two far vertices give the same arc integer"),)


def midarcs_cover(c, starts):
    """A158. The angular incidence used in the endpoint comparison."""
    import math
    frame(c, "A158", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "Two ways to count one arc", 24, "Helvetica-Bold")
    line(c, 66, 659, "Assigning a rectangle by either far vertex gives the same signed integer.", 14.1, "Times-Italic", TEAL)
    rule(c, 641)
    x, y, a = 191, 508, 86
    h = a*math.tan(math.pi/8)
    c.saveState()
    c.setStrokeColor(INK)
    c.setLineWidth(1.3)
    c.rect(x-a, y+h-2.3*a, 2*a, 2.3*a, stroke=1, fill=0)
    c.setStrokeColor(TEAL)
    c.setLineWidth(1.7)
    c.line(x-a, y+h, x, y)
    c.line(x+a, y+h, x, y)
    c.arc(x-44, y-44, x+44, y+44, 22.5, 135)
    c.setFillColor(RUST)
    c.circle(x, y, 3.7, fill=1, stroke=0)
    c.restoreState()
    for dx, dy, label in [(-a-11, h+7, "V"), (a+3, h+7, "R"), (-a-11, h-2.3*a-12, "S"),
                          (a+3, h-2.3*a-12, "Q"), (-4, -18, "O")]:
        line(c, x+dx, y+dy, label, 12, "Helvetica-Bold", RUST if label == "O" else INK)
    line(c, x-28, y+65, "135 degrees", 11, "Helvetica-Bold", TEAL)
    line(c, 322, 536, "The angle at O", 14, "Helvetica-Bold")
    line(c, 322, 500, "Each gap between consecutive", 12.2, "Times-Roman")
    line(c, 322, 482, "corner rays is at most 135 degrees.", 12.2, "Times-Roman")
    line(c, 322, 443, "One ray must point far enough", 12.2, "Times-Roman")
    line(c, 322, 425, "into the fixed disk to prevent", 12.2, "Times-Roman")
    line(c, 322, 407, "all four corners from collapsing.", 12.2, "Times-Roman")
    rule(c, 295)
    line(c, 66, 257, "What the comparison establishes", 14, "Helvetica-Bold")
    line(c, 66, 221, "The signed contribution with a contact strictly between S and Q vanishes.", 12.5, "Times-Roman")
    line(c, 66, 197, "The common count on a full lap remains odd under all-good square exclusion.", 12.5, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {MIDARCS[0][1]}", 11.3, "Helvetica-Bold", TEAL)


CAPWIDTHS = (("capwidth", "Width forced on a single arc between disk contacts"),)


def capwidths_cover(c, starts):
    """A159. Four symmetric arms, with the same test on every arc."""
    frame(c, "A159", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "Two rays in one cap", 24, "Helvetica-Bold")
    line(c, 66, 659, "A width test on each of the arcs cut off by an interior disk.", 14.1, "Times-Italic", TEAL)
    rule(c, 641)
    c.saveState()
    c.translate(191, 473)
    c.setLineWidth(1.5)
    points = [(-2, -2), (-3, -5), (-1, -14), (1, -14), (3, -5), (2, -2)]
    for i in range(4):
        c.setStrokeColor(TEAL if not i else INK)
        for (x, y), (u, v) in zip(points, points[1:]):
            c.line(8*x, 8*y, 8*u, 8*v)
        c.rotate(90)
    c.setStrokeColor(RUST)
    c.setFillColor(RUST)
    c.circle(0, 0, 8*8**0.5, stroke=1, fill=0)
    for x in (-16, 16):
        for y in (-16, 16):
            c.circle(x, y, 3, stroke=0, fill=1)
    c.restoreState()
    line(c, 331, 542, "The tapered cross", 14, "Helvetica-Bold")
    line(c, 331, 506, "One disk cuts the boundary", 12.2, "Times-Roman")
    line(c, 331, 488, "into four congruent arcs.", 12.2, "Times-Roman")
    line(c, 331, 450, "Each arm passes the area,", 12.2, "Times-Roman")
    line(c, 331, 432, "radius and strip tests.", 12.2, "Times-Roman")
    line(c, 331, 394, "A shift of 16/65 of the radius", 12.2, "Times-Roman")
    line(c, 331, 376, "rules out every rotation.", 12.2, "Times-Roman")
    rule(c, 295)
    line(c, 66, 257, "What survives a change of boundary", 14, "Helvetica-Bold")
    line(c, 66, 221, "The same test works if each arc stays in its original convex hull and the", 12.5, "Times-Roman")
    line(c, 66, 201, "Jordan curve retains the disk and its four contacts.", 12.5, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {CAPWIDTHS[0][1]}", 11.3, "Helvetica-Bold", TEAL)


CAPCHAINS = (("capchain", "Nested odd arcs at every small radius"),)


def capchains_cover(c, starts):
    """A160. The four levels in the triangular example."""
    frame(c, "A160", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "One point at every small radius", 24, "Helvetica-Bold")
    line(c, 66, 659, "The missing intervals between accessible contacts form nested arcs.", 14.1, "Times-Italic", TEAL)
    rule(c, 641)
    c.saveState()
    c.translate(99, 478)
    c.setLineWidth(1.2)
    c.setStrokeColor(INK)
    c.line(0, 0, 192, 144)
    c.line(0, 0, 192, -144)
    c.line(192, -144, 192, 144)
    for k in (1, 2, 4, 8):
        c.setStrokeColor(TEAL)
        c.circle(12*k, 0, 7.2*k, stroke=1, fill=0)
        c.setStrokeColor(RUST)
        c.line(7.68*k, -5.76*k, 7.68*k, 5.76*k)
    c.setFillColor(RUST)
    c.circle(0, 0, 3.3, stroke=0, fill=1)
    c.restoreState()
    line(c, 325, 542, "A test of the geometry", 14, "Helvetica-Bold")
    line(c, 325, 506, "Each circle meets the two arms", 12.2, "Times-Roman")
    line(c, 325, 488, "at the ends of an interval.", 12.2, "Times-Roman")
    line(c, 325, 450, "The red chords cut off smaller", 12.2, "Times-Roman")
    line(c, 325, 432, "arcs as the radii decrease.", 12.2, "Times-Roman")
    line(c, 325, 394, "These triangle arcs fail the", 12.2, "Times-Roman")
    line(c, 325, 376, "necessary width test of A159.", 12.2, "Times-Roman")
    rule(c, 295)
    line(c, 66, 257, "What square exclusion would require", 14, "Helvetica-Bold")
    line(c, 66, 221, "One boundary point must lie strictly inside an odd arc at every small radius.", 12.5, "Times-Roman")
    line(c, 66, 201, "No interior disk touches that point. Each arc must pass all four width tests.", 12.5, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {CAPCHAINS[0][1]}", 11.3, "Helvetica-Bold", TEAL)


CONEBANDS = (("coneband", "Two narrow cones on a finite range of scales"),)


def conebands_cover(c, starts):
    """A161. Schematic of the radial cutoffs and angular test."""
    import math
    frame(c, "A161", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "Two directions at one point", 24, "Helvetica-Bold")
    line(c, 66, 659, "Distinct tangent rays suffice at the point forced by the nested arcs.", 14.1, "Times-Italic", TEAL)
    rule(c, 641)
    c.saveState()
    c.translate(187, 481)
    c.setStrokeColor(TEAL)
    c.setLineWidth(1.0)
    for r in (31, 114):
        c.circle(0, 0, r, fill=0, stroke=1)
    for theta in (-.74, -.54, .54, .74):
        x, y = math.cos(theta), math.sin(theta)
        c.line(31*x, 31*y, 114*x, 114*y)
    c.setStrokeColor(INK)
    c.setLineWidth(1.7)
    for sign in (-1, 1):
        pts = [(0, 0), (2, 14*sign), (15, 9*sign), (39, 29*sign), (54, 44*sign),
               (67, 47*sign), (82, 65*sign), (99, 71*sign)]
        for (x, y), (a, b) in zip(pts, pts[1:]):
            c.line(x, y, a, b)
    c.setFillColor(RUST)
    c.circle(0, 0, 3.3, fill=1, stroke=0)
    c.restoreState()
    line(c, 330, 540, "Where the test applies", 14, "Helvetica-Bold")
    line(c, 330, 504, "Between the circles, the trace", 12.2, "Times-Roman")
    line(c, 330, 486, "must lie in the two cones.", 12.2, "Times-Roman")
    line(c, 330, 448, "The inner disk is free.", 12.2, "Times-Roman")
    line(c, 330, 430, "Either arm may double back.", 12.2, "Times-Roman")
    line(c, 330, 386, "Angles and inner disk enlarged", 11, "Times-Italic", TEAL)
    line(c, 330, 370, "for visibility.", 11, "Times-Italic", TEAL)
    rule(c, 295)
    line(c, 66, 257, "How the two directions enter", 14, "Helvetica-Bold")
    line(c, 66, 221, "The direction of the first far vertex selects the shear. That choice bounds", 12.5, "Times-Roman")
    line(c, 66, 201, "how far the second parallel chord can move from the first.", 12.5, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {CONEBANDS[0][1]}", 11.3, "Helvetica-Bold", TEAL)


BASECUTS = (("basecut", "Reading the arc integer at the two base endpoints"),)


def basecuts_cover(c, starts):
    """A162. The triangle after removing a short gap."""
    frame(c, "A162", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "The two endpoint counts", 24, "Helvetica-Bold")
    line(c, 66, 659, "An arc of nonzero value carries an entire family at its ends.", 14.1, "Times-Italic", TEAL)
    rule(c, 641)
    c.saveState()
    c.setStrokeColor(INK)
    c.setLineWidth(0.8)
    c.setDash(3, 4)
    c.line(108, 358, 306, 556)
    c.setDash()
    c.setLineWidth(2.4)
    c.setStrokeColor(TEAL)
    for x, y, u, v in [(108, 393, 108, 556), (108, 556, 271, 556),
                       (101, 469, 108, 482), (115, 469, 108, 482),
                       (188, 549, 201, 556), (188, 563, 201, 556)]:
        c.line(x, y, u, v)
    c.setStrokeColor(RUST)
    c.line(108, 393, 271, 556)
    c.setFillColor(INK)
    c.circle(108, 556, 3, fill=1, stroke=0)
    c.restoreState()
    line(c, 93, 573, "(a,b)", 11, "Helvetica-Bold")
    line(c, 72, 450, "V=A", 11, "Helvetica-Bold", TEAL)
    line(c, 223, 567, "R=B", 11, "Helvetica-Bold", TEAL)
    line(c, 141, 484, "h", 12, "Helvetica-Bold", RUST)
    line(c, 321, 536, "The base clocks", 14, "Helvetica-Bold")
    line(c, 321, 500, "The red line fixes a short gap.", 12.2, "Times-Roman")
    line(c, 321, 466, "On the left edge the base", 12.2, "Times-Roman")
    line(c, 321, 448, "starts at the first contact.", 12.2, "Times-Roman")
    line(c, 321, 414, "On the top edge the base", 12.2, "Times-Roman")
    line(c, 321, 396, "ends at the last contact.", 12.2, "Times-Roman")
    rule(c, 295)
    line(c, 66, 257, "Why the two edges are joined", 14, "Helvetica-Bold")
    line(c, 66, 221, "A trapezoid can use both contacts. Counting along the path through the", 12.5, "Times-Roman")
    line(c, 66, 201, "shared corner keeps the degree defined even at such configurations.", 12.5, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {BASECUTS[0][1]}", 11.3, "Helvetica-Bold", TEAL)


ENDFANS = (("endfan", "Acute and obtuse rhombi at the ends of one arc"),)


def endfans_cover(c, starts):
    """A163. The disk over an adjacent accessible gap."""
    frame(c, "A163", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "The two ends of a rhombus test", 24, "Helvetica-Bold")
    line(c, 66, 659, "A common interior disk prevents a cut crossing as the angle closes.", 14.1, "Times-Italic", TEAL)
    rule(c, 641)
    c.saveState()
    c.setStrokeColor(TEAL)
    c.setLineWidth(1.5)
    c.circle(190, 490, 120, stroke=1, fill=0)
    c.setStrokeColor(RUST)
    c.setDash(3, 3)
    c.rect(118, 394, 144, 144, stroke=1, fill=0)
    c.setDash()
    c.setStrokeColor(INK)
    c.line(118, 394, 262, 394)
    c.setFillColor(INK)
    for x in (118, 262):
        c.circle(x, 394, 3, stroke=0, fill=1)
    c.setFillColor(TEAL)
    c.circle(190, 490, 3, stroke=0, fill=1)
    c.restoreState()
    line(c, 99, 385, "A", 12, "Helvetica-Bold")
    line(c, 273, 385, "Y", 12, "Helvetica-Bold")
    line(c, 198, 485, "O", 11, "Helvetica-Bold", TEAL)
    line(c, 333, 537, "A short contact chord", 14, "Helvetica-Bold")
    line(c, 333, 500, "The disk contains the region", 12.2, "Times-Roman")
    line(c, 333, 482, "above the chord up to a height", 12.2, "Times-Roman")
    line(c, 333, 464, "equal to its length.", 12.2, "Times-Roman")
    line(c, 333, 426, "At a cut crossing, one of the", 12.2, "Times-Roman")
    line(c, 333, 408, "two remaining corners would", 12.2, "Times-Roman")
    line(c, 333, 390, "have to lie in this region.", 12.2, "Times-Roman")
    rule(c, 300)
    line(c, 66, 257, "When one endpoint suffices", 14, "Helvetica-Bold")
    line(c, 66, 221, "If the two ends of the arc never form the base together, one endpoint", 12.5, "Times-Roman")
    line(c, 66, 201, "carries both an acute and an obtuse rhombus.", 12.5, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {ENDFANS[0][1]}", 11.3, "Helvetica-Bold", TEAL)


CUSPRAYS = (("cuspray", "A fixed vertex at a tip between two graphs"),)


def cusprays_cover(c, starts):
    """A164. A square with both far corners between the graphs."""
    frame(c, "A164", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "Reading the count at a tip", 24, "Helvetica-Bold")
    line(c, 66, 659, "One upper vertex stays fixed as the lower vertex moves.", 14.1, "Times-Italic", TEAL)
    rule(c, 641)
    c.saveState()
    c.setStrokeColor(TEAL)
    c.setLineWidth(2)
    c.bezier(76, 464, 137, 474, 99, 579, 224, 511)
    c.bezier(224, 511, 251, 497, 270, 524, 299, 547)
    c.bezier(76, 464, 144, 452, 114, 351, 244, 437)
    c.bezier(244, 437, 265, 451, 279, 437, 299, 406)
    c.setStrokeColor(RUST)
    c.setLineWidth(1.4)
    corners = [(224, 511), (150, 491), (170, 417), (244, 437)]
    for a, b in zip(corners, corners[1:]+corners[:1]):
        c.line(*a, *b)
    c.setFillColor(INK)
    for x, y in corners:
        c.circle(x, y, 3, stroke=0, fill=1)
    c.restoreState()
    for x, y, label in [(222, 522, "V"), (134, 481, "S"), (176, 423, "Q"), (245, 418, "R")]:
        line(c, x, y, label, 11, "Helvetica-Bold")
    line(c, 333, 537, "On the square face", 14, "Helvetica-Bold")
    line(c, 333, 498, "Shift both abscissae left", 12.5, "Times-Roman")
    line(c, 333, 480, "by the vertical difference", 12.5, "Times-Roman")
    line(c, 333, 462, "between V and R.", 12.5, "Times-Roman")
    line(c, 333, 424, "The two graph heights at", 12.5, "Times-Roman")
    line(c, 333, 406, "the shifted positions must", 12.5, "Times-Roman")
    line(c, 333, 388, "then differ by even more.", 12.5, "Times-Roman")
    rule(c, 300)
    line(c, 66, 257, "An interval calculation", 14, "Helvetica-Bold")
    line(c, 66, 221, "Three signed ray counts recover the same rectangle degree. The positive", 12.5, "Times-Roman")
    line(c, 66, 201, "diagonal gives the strict increase whenever the arc value is nonzero.", 12.5, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {CUSPRAYS[0][1]}", 11.3, "Helvetica-Bold", TEAL)


CUSPMEASURES = (("cuspmeasure", "An area test with one controlled graph"),)


def cuspmeasures_cover(c, starts):
    """A165. Two different orders of the same bank slopes."""
    frame(c, "A165", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "When the area test applies", 24, "Helvetica-Bold")
    line(c, 66, 659, "Read the slopes of the lower graph in order, moving away from the tip.", 14, "Times-Italic", TEAL)
    rule(c, 641)
    for x, name, color, dy, value, first, last in (
            (70, "A downward turn", TEAL, 75, "2", "+1", "-1"),
            (318, "An upward turn", RUST, -75, "-2", "-1", "+1")):
        line(c, x, 584, name, 14, "Helvetica-Bold")
        y = 484-dy/2
        c.saveState()
        c.setStrokeColor(color)
        c.setLineWidth(2.4)
        c.line(x+6, y, x+81, y+dy)
        c.line(x+81, y+dy, x+156, y)
        c.restoreState()
        line(c, x+17, 481, first, 12, "Helvetica-Bold", color)
        line(c, x+133, 481, last, 12, "Helvetica-Bold", color)
        line(c, x, 390, "Area density", 12, "Times-Roman")
        line(c, x+83, 390, value, 13.5, "Helvetica-Bold", color)
    rule(c, 322)
    line(c, 66, 278, "The equality case", 14, "Helvetica-Bold")
    line(c, 66, 243, "An upward turn of exactly 45 degrees gives zero density. Both maps still", 12.5, "Times-Roman")
    line(c, 66, 223, "send the same measure to area. Their horizontal moments would have to", 12.5, "Times-Roman")
    line(c, 66, 203, "agree even though one map moves every interior point strictly left.", 12.5, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {CUSPMEASURES[0][1]}", 11.3, "Helvetica-Bold", TEAL)


CUSPACTIONS = (("cuspaction", "A signed area barrier for two graphs"),)


def cuspactions_cover(c, starts):
    """A166. Close a generated path to a graph by two vertical segments."""
    frame(c, "A166", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "Area along a turning path", 24, "Helvetica-Bold")
    line(c, 66, 659, "The path can run backwards before it reaches the chosen level.", 14, "Times-Italic", TEAL)
    rule(c, 641)
    c.saveState()
    c.setLineWidth(1.8)
    c.setStrokeColor(TEAL)
    c.bezier(74, 535, 146, 487, 209, 594, 306, 540)
    c.setStrokeColor(RUST)
    c.bezier(74, 410, 163, 362, 241, 424, 189, 446)
    c.bezier(189, 446, 126, 477, 263, 508, 306, 457)
    c.setStrokeColor(INK)
    c.setLineWidth(1.1)
    c.line(74, 535, 74, 410)
    c.line(306, 457, 306, 540)
    for x, y, sign in [(74, 472, -1), (306, 497, 1)]:
        c.line(x-4, y-6*sign, x, y)
        c.line(x+4, y-6*sign, x, y)
    c.restoreState()
    line(c, 156, 569, "Upper graph", 11, "Helvetica-Bold", TEAL)
    line(c, 116, 357, "Generated path", 11, "Helvetica-Bold", RUST)
    line(c, 337, 530, "The sign of the area", 14, "Helvetica-Bold")
    line(c, 337, 494, "Closing up the right edge", 12.2, "Times-Roman")
    line(c, 337, 476, "gives a positive loop.", 12.2, "Times-Roman")
    line(c, 337, 439, "The change in action equals", 12.2, "Times-Roman")
    line(c, 337, 421, "minus the enclosed area.", 12.2, "Times-Roman")
    rule(c, 300)
    line(c, 66, 257, "Where to stop", 14, "Helvetica-Bold")
    line(c, 66, 221, "A minimum of the tilted upper graph gives a strict lower bound on the", 12.5, "Times-Roman")
    line(c, 66, 201, "terminal action, even when the product of the slope bounds is one.", 12.5, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {CUSPACTIONS[0][1]}", 11.3, "Helvetica-Bold", TEAL)


CUSPFOLDS = (("cuspfold", "A one-sided slope test at a graph tip"),)


def cuspfolds_cover(c, starts):
    """A167. Draw the two banks of the exact equality example."""
    frame(c, "A167", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "Which slopes control a return?", 24, "Helvetica-Bold")
    line(c, 66, 659, "Only a lower drop paired with an upper rise could identify two points.", 14, "Times-Italic", TEAL)
    rule(c, 641)
    c.saveState()
    c.setStrokeColor(INK)
    points = [(0, 0, 0), (4, 0, 6), (5, -.5, 1), (6, -1, 2),
              (8, 0, 4), (9, 1/3, 6), (11, 1, 2)]
    for i in (1, 2):
        for a, b in zip(points, points[1:]):
            strong = (i == 1 and 4 <= a[0] < 6) or (i == 2 and a[0] == 8)
            c.setStrokeColor(RUST if strong else TEAL)
            c.setLineWidth(3 if strong else 1.6)
            c.line(72+21*a[0], 419+21*a[i], 72+21*b[0], 419+21*b[i])
    c.setFillColor(INK)
    c.circle(156, 503, 3, stroke=0, fill=1)
    c.restoreState()
    line(c, 77, 507, "(4, 4)", 11, "Helvetica-Bold")
    line(c, 168, 379, "-1/2", 11, "Helvetica-Bold", RUST)
    line(c, 237, 543, "+2", 11, "Helvetica-Bold", RUST)
    line(c, 333, 535, "The equality example", 14, "Helvetica-Bold")
    line(c, 333, 497, "A whole interval generates", 12.2, "Times-Roman")
    line(c, 333, 479, "the point marked in black.", 12.2, "Times-Roman")
    line(c, 333, 442, "The two highlighted slopes", 12.2, "Times-Roman")
    line(c, 333, 424, "have product minus one.", 12.2, "Times-Roman")
    rule(c, 300)
    line(c, 66, 257, "Passing to the limit", 14, "Helvetica-Bold")
    line(c, 66, 221, "First contract both graphs on a compact band and use the signed area of", 12.5, "Times-Roman")
    line(c, 66, 201, "a simple path there. Only its endpoint values have to pass to the limit.", 12.5, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {CUSPFOLDS[0][1]}", 11.3, "Helvetica-Bold", TEAL)


SIZELAWS = (("sizelaw", "Four corners with size"),)


def sizelaws_cover(c, starts):
    """A168. Plot the exact threshold sums of section 5 in base two."""
    frame(c, "A168", "InauguralSystems / math     ·     For mathematical review", 1)
    line(c, 66, 691, "Which triangles close a square?", 24, "Helvetica-Bold")
    line(c, 66, 659, "Each equation has four hits in both examples. Only one pair of lists agrees.",
         14, "Times-Italic", TEAL)
    rule(c, 641)
    line(c, 66, 605, "Threshold sum in bits", 14, "Helvetica-Bold")
    line(c, 66, 583, "Four markings of one square contribute until the threshold reaches its side.",
         12.5, "Times-Roman")
    c.saveState()
    c.setStrokeColor("#D1DEDE")
    for j in range(4):
        y = 360 + 31*j*2
        c.line(96, y, 531, y)
        line(c, 77, y-4, str(2*j), 10)
    for j, label in enumerate(("1/4", "1/2", "1", "2")):
        x = 96 + 145*j
        line(c, x-6, 338, label, 10)
    # L = 2^x. The shared case gives 4 max(0,-1/2-x), the split case zero.
    c.setStrokeColor(TEAL)
    c.setLineWidth(3)
    c.line(96, 546, 313.5, 360)
    c.line(313.5, 360, 531, 360)
    c.setStrokeColor(RUST)
    c.setLineWidth(1.6)
    c.setDash(6, 4)
    c.line(96, 360, 531, 360)
    c.restoreState()
    line(c, 219, 502, "Shared roots", 12, "Helvetica-Bold", TEAL)
    line(c, 112, 375, "Split roots", 12, "Helvetica-Bold", RUST)
    line(c, 316, 375, "Side = 1 / sqrt(2)", 11, "Helvetica-Bold", TEAL)
    line(c, 203, 310, "Side threshold L on a logarithmic scale", 11, "Times-Italic")
    rule(c, 282)
    line(c, 66, 248, "What the contours measure", 14, "Helvetica-Bold")
    line(c, 66, 216, "The fourth-corner error and the side vector must be read at the same triangle.",
         12.5, "Times-Roman")
    line(c, 66, 196, "Mixed moments retain that pairing. The boundary formula uses a separate limit.",
         12.5, "Times-Roman")
    rule(c, 146)
    line(c, 66, 122, f"Page {starts[0]}    /    {SIZELAWS[0][1]}", 11.3, "Helvetica-Bold", TEAL)


def build(path, continuation=False, passages=False, sections=False, limits=False, levels=False, spirals=False, sectors=False, contacts=False, orders=False, diagonals=False,
          angles=False, marks=False, exchange=False, collapse=False, tips=False, outside=False, area=False, phase=False, graphends=False, exact=False, circuits=False, chords=False, clocks=False, mixedpaths=False, reflections=False, clocktraps=False, pockets=False, lids=False, archulls=False, slabglues=False, turnbarriers=False, raypairs=False, gapreturns=False, cornercones=False, legcrossings=False, pairareas=False, tiltcuts=False, armgaps=False, spanjoins=False, lidjumps=False, raysweeps=False, rectdegrees=False, axisreads=False, sidefans=False, fourgoods=False, observerbases=False, movingdisks=False, contactlifts=False, arcfluxes=False, rhombfans=False, midarcs=False, capwidths=False, capchains=False, conebands=False, basecuts=False, endfans=False, cusprays=False, cuspmeasures=False, cuspactions=False, cuspfolds=False, sizelaws=False):
    selection = CONTINUATION if continuation else CHAPTERS
    first = 12 if continuation else 9
    title_text = "Winding and inscribed squares" if continuation else "When does winding force a square?"
    draw_cover = continuation_cover if continuation else cover
    if passages:
        selection, first = PASSAGES, 19
        title_text, draw_cover = "Squares between winding arcs", passage_cover
    if sections:
        selection, first = SECTIONS, 26
        title_text, draw_cover = "Signed area and inscribed squares", sections_cover
    if limits:
        selection, first = LIMITS, 34
        title_text, draw_cover = "Squares near a limiting curve", limits_cover
    if levels:
        selection, first = LEVELS, 42
        title_text, draw_cover = "Winding, distance and trace area", levels_cover
    if spirals:
        selection, first = SPIRALS, 45
        title_text, draw_cover = "Spirals and inscribed squares", spirals_cover
    if sectors:
        selection, first = SECTORS, 51
        title_text, draw_cover = "Two ways to force a square", sectors_cover
    if contacts:
        selection, first = CONTACTS, 54
        title_text, draw_cover = "Tracking the missing corner", contacts_cover
    if orders:
        selection, first = ORDERS, 60
        title_text, draw_cover = "Circuits and inscribed squares", orders_cover
    if diagonals:
        selection, first = DIAGONALS, 68
        title_text, draw_cover = "Sides and diagonals", diagonals_cover
    if angles:
        selection, first = ANGLES, 76
        title_text, draw_cover = "Interior turns and boundary arcs", angles_cover
    if marks:
        selection, first = MARKS, 81
        title_text, draw_cover = "Locating inscribed squares", marks_cover
    if exchange:
        selection, first = EXCHANGE, 89
        title_text, draw_cover = "Exchanging the ends of a chord", exchange_cover
    if collapse:
        selection, first = COLLAPSE, 97
        title_text, draw_cover = "Where the contacts collapse", collapse_cover
    if tips:
        selection, first = TIPS, 106
        title_text, draw_cover = "Squares with two vertices on each arm", tips_cover
    if outside:
        selection, first = OUTSIDE, 108
        title_text, draw_cover = "The fourth corner outside", outside_cover
    if area:
        selection, first = AREA, 112
        title_text, draw_cover = "Area and the square angle", area_cover
    if sizelaws:
        selection, first = SIZELAWS, 168
        title_text, draw_cover = "Four corners with size", sizelaws_cover
    if cuspfolds:
        selection, first = CUSPFOLDS, 167
        title_text, draw_cover = "Which slopes control a return?", cuspfolds_cover
    if cuspactions:
        selection, first = CUSPACTIONS, 166
        title_text, draw_cover = "Area along a turning path", cuspactions_cover
    if cuspmeasures:
        selection, first = CUSPMEASURES, 165
        title_text, draw_cover = "When the area test applies", cuspmeasures_cover
    if cusprays:
        selection, first = CUSPRAYS, 164
        title_text, draw_cover = "Reading the count at a tip", cusprays_cover
    if endfans:
        selection, first = ENDFANS, 163
        title_text, draw_cover = "The two ends of a rhombus test", endfans_cover
    if basecuts:
        selection, first = BASECUTS, 162
        title_text, draw_cover = "The two endpoint counts", basecuts_cover
    if conebands:
        selection, first = CONEBANDS, 161
        title_text, draw_cover = "Two directions at one point", conebands_cover
    if capchains:
        selection, first = CAPCHAINS, 160
        title_text, draw_cover = "One point at every small radius", capchains_cover
    if capwidths:
        selection, first = CAPWIDTHS, 159
        title_text, draw_cover = "Two rays in one cap", capwidths_cover
    if midarcs:
        selection, first = MIDARCS, 158
        title_text, draw_cover = "Two ways to count one arc", midarcs_cover
    if rhombfans:
        selection, first = RHOMBFANS, 157
        title_text, draw_cover = "Two rhombi at the same gap", rhombfans_cover
    if arcfluxes:
        selection, first = ARCFLUXES, 156
        title_text, draw_cover = "Reading the arc integer at a fixed gap", arcfluxes_cover
    if contactlifts:
        selection, first = CONTACTLIFTS, 155
        title_text, draw_cover = "An integer on boundary arcs", contactlifts_cover
    if movingdisks:
        selection, first = MOVINGDISKS, 154
        title_text, draw_cover = "An interior disk chosen at a far vertex", movingdisks_cover
    if observerbases:
        selection, first = OBSERVERBASES, 153
        title_text, draw_cover = "A short side through an observer", observerbases_cover
    if fourgoods:
        selection, first = FOURGOODS, 152
        title_text, draw_cover = "The all-good summand", fourgoods_cover
    if sidefans:
        selection, first = SIDEFANS, 151
        title_text, draw_cover = "The opposite side at fixed area", sidefans_cover
    if axisreads:
        selection, first = AXISREADS, 150
        title_text, draw_cover = "Two chords, one observer", axisreads_cover
    if rectdegrees:
        selection, first = RECTDEGREES, 149
        title_text, draw_cover = "Three rectangles, one direction", rectdegrees_cover
    if raysweeps:
        selection, first = RAYSWEEPS, 148
        title_text, draw_cover = "Four changes of exterior degree", raysweeps_cover
    if lidjumps:
        selection, first = LIDJUMPS, 147
        title_text, draw_cover = "Two hits cancel on the chord", lidjumps_cover
    if spanjoins:
        selection, first = SPANJOINS, 146
        title_text, draw_cover = "A square despite overlapping rays", spanjoins_cover
    if armgaps:
        selection, first = ARMGAPS, 145
        title_text, draw_cover = "Separation across scales", armgaps_cover
    if tiltcuts:
        selection, first = TILTCUTS, 144
        title_text, draw_cover = "Two paths force a heading", tiltcuts_cover
    if pairareas:
        selection, first = PAIRAREAS, 143
        title_text, draw_cover = "Equal area with multiplicity", pairareas_cover
    if legcrossings:
        selection, first = LEGCROSSINGS, 142
        title_text, draw_cover = "When one side stays outside", legcrossings_cover
    if cornercones:
        selection, first = CORNERCONES, 141
        title_text, draw_cover = "Two circles at one corner", cornercones_cover
    if gapreturns:
        selection, first = GAPRETURNS, 140
        title_text, draw_cover = "Returns at a chord endpoint", gapreturns_cover
    if raypairs:
        selection, first = RAYPAIRS, 139
        title_text, draw_cover = "A family on two rays", raypairs_cover
    if turnbarriers:
        selection, first = TURNBARRIERS, 138
        title_text, draw_cover = "A limit of the hull test", turnbarriers_cover
    if slabglues:
        selection, first = SLABGLUES, 137
        title_text, draw_cover = "The last fold before a corner", slabglues_cover
    if archulls:
        selection, first = ARCHULLS, 136
        title_text, draw_cover = "A square across marked pieces", archulls_cover
    if lids:
        selection, first = LIDS, 135
        title_text, draw_cover = "Why strict inequalities matter", lids_cover
    if pockets:
        selection, first = POCKETS, 134
        title_text, draw_cover = "Three squares, one signed change", pockets_cover
    if clocktraps:
        selection, first = CLOCKTRAPS, 133
        title_text, draw_cover = "A fourth point on the short side", clocktraps_cover
    if reflections:
        selection, first = REFLECTIONS, 132
        title_text, draw_cover = "What the second end recovers", reflections_cover
    if mixedpaths:
        selection, first = MIXEDPATHS, 131
        title_text, draw_cover = "Two ends of one diagonal path", mixedpaths_cover
    if clocks:
        selection, first = CLOCKS, 130
        title_text, draw_cover = "One curve, two clocks", clocks_cover
    if chords:
        selection, first = CHORDS, 129
        title_text, draw_cover = "Equal chords on a Cassini oval", chords_cover
    if circuits:
        selection, first = CIRCUITS, 128
        title_text, draw_cover = "Two turns on one circuit", circuits_cover
    if exact:
        selection, first = EXACT, 125
        title_text, draw_cover = "Triangles at one side length", exact_cover
    if graphends:
        selection, first = GRAPHENDS, 121
        title_text, draw_cover = "Local graphs and nested curves", graphends_cover
    if phase:
        selection, first = PHASE, 117
        title_text, draw_cover = "A degree that needs no observer", phase_cover
    from pypdf import PdfReader, PdfWriter
    from reportlab.pdfgen.canvas import Canvas

    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    for base in ("liberation", "liberation2"):
        fonts = Path("/usr/share/fonts/truetype")/base
        if (fonts/"LiberationSans-Regular.ttf").exists():
            for name, label in [("Helvetica","Sans-Regular"),("Helvetica-Bold","Sans-Bold"),
                                ("Times-Italic","Serif-Italic"),("Times-Roman","Serif-Regular")]:
                EMBED[name] = "Lab"+label
                pdfmetrics.registerFont(TTFont(EMBED[name],str(fonts/("Liberation"+label+".ttf"))))
            break

    def art(draw, *args):
        buf = BytesIO()
        page = Canvas(buf, pagesize=(612,792))
        draw(page,*args)
        page.save()
        return PdfReader(buf).pages[0]

    with tempfile.TemporaryDirectory() as tmp:
        chapters = [PdfReader(render_chapter(Path(tmp),key)) for key,_ in selection]
        starts = [2+sum(len(prior.pages) for prior in chapters[:i])
                  for i in range(len(chapters))]
        out = PdfWriter()
        out.add_page(art(draw_cover, starts))
        out.add_outline_item("Overview",0)
        for i,(book,(_,title)) in enumerate(zip(chapters,selection)):
            label = f"A{i+first}"
            for p in book.pages:
                p.merge_page(art(frame,label,title,len(out.pages)+1))
                out.add_page(p)
            out.add_outline_item(label+"   "+title,starts[i]-1)
        out.add_metadata({"/Title":title_text,
                          "/Subject":f"Square peg lab | A{first} to A{first+len(selection)-1} | Proof drafts"})
        out.write(path)
        print(f"Wrote {len(out.pages)} pages to {path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    volumes = parser.add_mutually_exclusive_group()
    volumes.add_argument("--passages", action="store_true", help="Typeset A19 through A25")
    volumes.add_argument("--continuation", action="store_true", help="Typeset A12 through A18")
    volumes.add_argument("--sections", action="store_true", help="Typeset A26 through A33")
    volumes.add_argument("--limits", action="store_true", help="Typeset A34 through A41")
    volumes.add_argument("--levels", action="store_true", help="Typeset A42 through A44")
    volumes.add_argument("--spirals", action="store_true", help="Typeset A45 through A50")
    volumes.add_argument("--sectors", action="store_true", help="Typeset A51 through A53")
    volumes.add_argument("--contacts", action="store_true", help="Typeset A54 through A59")
    volumes.add_argument("--orders", action="store_true", help="Typeset A60 through A67")
    volumes.add_argument("--diagonals", action="store_true", help="Typeset A68 through A75")
    volumes.add_argument("--angles", action="store_true", help="Typeset A76 through A80")
    volumes.add_argument("--marks", action="store_true", help="Typeset A81 through A88")
    volumes.add_argument("--exchange", action="store_true", help="Typeset A89 through A96")
    volumes.add_argument("--collapse", action="store_true", help="Typeset A97 through A105")
    volumes.add_argument("--tips", action="store_true", help="Typeset A106–A107")
    volumes.add_argument("--outside", action="store_true", help="Typeset A108–A111")
    volumes.add_argument("--area", action="store_true", help="Typeset A112–A116")
    volumes.add_argument("--cuspfolds", action="store_true", help="Typeset A167")
    volumes.add_argument("--sizelaws", action="store_true", help="Typeset A168")
    volumes.add_argument("--cuspactions", action="store_true", help="Typeset A166")
    volumes.add_argument("--cuspmeasures", action="store_true", help="Typeset A165")
    volumes.add_argument("--cusprays", action="store_true", help="Typeset A164")
    volumes.add_argument("--endfans", action="store_true", help="Typeset A163")
    volumes.add_argument("--basecuts", action="store_true", help="Typeset A162")
    volumes.add_argument("--conebands", action="store_true", help="Typeset A161")
    volumes.add_argument("--capchains", action="store_true", help="Typeset A160")
    volumes.add_argument("--capwidths", action="store_true", help="Typeset A159")
    volumes.add_argument("--midarcs", action="store_true", help="Typeset A158")
    volumes.add_argument("--rhombfans", action="store_true", help="Typeset A157")
    volumes.add_argument("--arcfluxes", action="store_true", help="Typeset A156")
    volumes.add_argument("--contactlifts", action="store_true", help="Typeset A155")
    volumes.add_argument("--movingdisks", action="store_true", help="Typeset A154")
    volumes.add_argument("--observerbases", action="store_true", help="Typeset A153")
    volumes.add_argument("--fourgoods", action="store_true", help="Typeset A152")
    volumes.add_argument("--sidefans", action="store_true", help="Typeset A151")
    volumes.add_argument("--axisreads", action="store_true", help="Typeset A150")
    volumes.add_argument("--rectdegrees", action="store_true", help="Typeset A149")
    volumes.add_argument("--raysweeps", action="store_true", help="Typeset A148")
    volumes.add_argument("--lidjumps", action="store_true", help="Typeset A147")
    volumes.add_argument("--spanjoins", action="store_true", help="Typeset A146")
    volumes.add_argument("--armgaps", action="store_true", help="Typeset A145")
    volumes.add_argument("--tiltcuts", action="store_true", help="Typeset A144")
    volumes.add_argument("--pairareas", action="store_true", help="Typeset A143")
    volumes.add_argument("--legcrossings", action="store_true", help="Typeset A142")
    volumes.add_argument("--cornercones", action="store_true", help="Typeset A141")
    volumes.add_argument("--gapreturns", action="store_true", help="Typeset A140")
    volumes.add_argument("--raypairs", action="store_true", help="Typeset A139")
    volumes.add_argument("--turnbarriers", action="store_true", help="Typeset A138")
    volumes.add_argument("--slabglues", action="store_true", help="Typeset A137")
    volumes.add_argument("--archulls", action="store_true", help="Typeset A136")
    volumes.add_argument("--lids", action="store_true", help="Typeset A135")
    volumes.add_argument("--pockets", action="store_true", help="Typeset A134")
    volumes.add_argument("--clocktraps", action="store_true", help="Typeset A133")
    volumes.add_argument("--reflections", action="store_true", help="Typeset A132")
    volumes.add_argument("--mixedpaths", action="store_true", help="Typeset A131")
    volumes.add_argument("--clocks", action="store_true", help="Typeset A130")
    volumes.add_argument("--chords", action="store_true", help="Typeset A129")
    volumes.add_argument("--circuits", action="store_true", help="Typeset A128")
    volumes.add_argument("--exact", action="store_true", help="Typeset A125–A127")
    volumes.add_argument("--graphends", action="store_true", help="Typeset A121–A124")
    volumes.add_argument("--phase", action="store_true", help="Typeset A117–A120")
    args = parser.parse_args()
    build(args.output, args.continuation, args.passages, args.sections, args.limits, args.levels, args.spirals, args.sectors, args.contacts, args.orders, args.diagonals, args.angles, args.marks, args.exchange, args.collapse, args.tips, args.outside, args.area, args.phase, args.graphends, args.exact, args.circuits, args.chords, args.clocks, args.mixedpaths, args.reflections, args.clocktraps, args.pockets, args.lids, args.archulls, args.slabglues, args.turnbarriers, args.raypairs, args.gapreturns, args.cornercones, args.legcrossings, args.pairareas, args.tiltcuts, args.armgaps, args.spanjoins, args.lidjumps, args.raysweeps, args.rectdegrees, args.axisreads, args.sidefans, args.fourgoods, args.observerbases, args.movingdisks, args.contactlifts, args.arcfluxes, args.rhombfans, args.midarcs, args.capwidths, args.capchains, args.conebands, args.basecuts, args.endfans, args.cusprays, args.cuspmeasures, args.cuspactions, args.cuspfolds, args.sizelaws)
