"""Build a review PDF of A9–A11. Requires pandoc, pdflatex, reportlab and pypdf."""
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
\pagestyle{empty}
\raggedbottom
\clubpenalty=10000
\widowpenalty=10000
\begin{document}
\setlength{\abovedisplayskip}{6pt}
\setlength{\belowdisplayskip}{6pt}
"""


def render_chapter(work, name):
    source = (ROOT/"notes"/(name+".md")).read_text()
    # Standalone readers can use the section names without local file links.
    source = re.sub(r"\[([^\]]+)\]\((?!https:)[^)]+\.md(?:#[^)]+)?\)",r"\1",source)
    body = subprocess.check_output(
        ["pandoc","-f","markdown+tex_math_dollars","-t","latex","--wrap=none"],
        input=source, text=True)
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
    tex = work/(name+".tex")
    tex.write_text(TEX+body+"\n"+r"\end{document}")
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


def build(path):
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
        chapters = [PdfReader(render_chapter(Path(tmp),key)) for key,_ in CHAPTERS]
        starts = [2+sum(len(prior.pages) for prior in chapters[:i])
                  for i in range(len(chapters))]
        out = PdfWriter()
        out.add_page(art(cover, starts))
        out.add_outline_item("Overview",0)
        for i,(book,(_,title)) in enumerate(zip(chapters,CHAPTERS)):
            label = f"A{i+9}"
            for p in book.pages:
                p.merge_page(art(frame,label,title,len(out.pages)+1))
                out.add_page(p)
            out.add_outline_item(label+"   "+title,starts[i]-1)
        out.add_metadata({"/Title":"When does winding force a square?",
                          "/Subject":"Square peg lab | A9 to A11 | Proof drafts"})
        out.write(path)
        print(f"Wrote {len(out.pages)} pages to {path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    build(parser.parse_args().output)
