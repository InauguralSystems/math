"""Typeset Radial_Arms.md or Prescribed_Side.md for review."""
import argparse
import json
from pathlib import Path
import posixpath
import re
import shutil
import subprocess
import tempfile
from urllib.parse import urlsplit, urlunsplit


REPO = Path(__file__).resolve().parents[3]
ARTICLE = REPO / "conjectures/square-peg/Radial_Arms.md"
BRANCH = "main"
INK, TEAL, RUST = "#132F42", "#006C6C", "#AC4228"
TEX = r"""
\documentclass[12pt,letterpaper]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern,amsmath,amssymb,microtype,xcolor,titlesec}
\usepackage{graphicx,adjustbox,fancyhdr,lastpage,xurl}
\usepackage[margin=0.95in,top=0.85in,bottom=0.85in,
            headheight=16pt,headsep=13pt,footskip=28pt]{geometry}
\definecolor{teal}{HTML}{006C6C}
\definecolor{ink}{HTML}{132F42}
\definecolor{rulegray}{HTML}{B6CAC9}
\usepackage[colorlinks,urlcolor=teal,linkcolor=teal,
            pdfsubject={Square peg problem / @STATUS@}]{hyperref}
\usepackage{bookmark}
\setcounter{secnumdepth}{-1}
\titleformat{\section}{\sffamily\bfseries\LARGE\color{ink}}{}{0pt}{}
\titleformat{\subsection}{\sffamily\bfseries\Large\color{ink}}{}{0pt}{}
\titleformat{\subsubsection}{\sffamily\bfseries\large\color{teal}}{}{0pt}{}
\titlespacing*{\section}{0pt}{0pt}{10pt}
\titlespacing*{\subsection}{0pt}{0pt}{9pt}
\titlespacing*{\subsubsection}{0pt}{7pt}{2pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{5pt plus 1pt minus 1pt}
\setlength{\emergencystretch}{2em}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\sffamily\bfseries\footnotesize\color{ink}SQUARE PEG}
\fancyhead[R]{\sffamily\bfseries\footnotesize\color{teal}@HEADER@}
\renewcommand{\headrule}{\color{rulegray}\hrule height .55pt width\headwidth}
\fancyfoot[R]{\sffamily\small\color{ink}\thepage\enspace/\enspace\pageref*{LastPage}}
\raggedbottom
\clubpenalty=10000
\widowpenalty=10000
\begin{document}
\setlength{\abovedisplayskip}{6pt}
\setlength{\belowdisplayskip}{6pt}
"""


def pairing_diagram(path):
    """Five successive level crossings, with two shaded excursions below v."""
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.pdfgen.canvas import Canvas

    bold, italic = "Helvetica-Bold", "Times-Italic"
    for fonts in Path("/usr/share/fonts/truetype").glob("liberation*"):
        if (fonts/"LiberationSans-Bold.ttf").exists():
            bold, italic = "LabBold", "LabItalic"
            for name, suffix in ((bold, "Sans-Bold"), (italic, "Serif-Italic")):
                pdfmetrics.registerFont(TTFont(name, str(fonts/f"Liberation{suffix}.ttf")))
            break
    c = Canvas(str(path), pagesize=(468, 139), initialFontName=bold)
    c.setLineCap(1)

    def label(x, y, text, color=INK, font=bold, size=10):
        c.setFillColor(color)
        c.setFont(font, size)
        c.drawCentredString(x, y, text)

    v = 82
    visits = (66, 148, 228, 304, 384)
    c.setStrokeColor("#8CA5AC")
    c.setLineWidth(.7)
    c.line(25, 34, 25, 131)
    c.line(25, 34, 440, 34)
    c.setDash(2, 3)
    for x in visits:
        c.line(x, 29, x, v)
    c.line(427, 34, 427, 126)
    c.setDash()
    label(12, 123, "r(s)", font=italic, size=12)
    label(15, 78, "v", TEAL, italic, 13)
    label(16, 30, "0", font=italic, size=11)
    label(427, 18, "t", font=italic, size=12)
    label(447, 123, "r(t)", font=italic, size=12)

    # The central control points put each extremum halfway between visits.
    c.setStrokeColor(INK)
    c.setLineWidth(1.9)
    c.bezier(25, 34, 42, 40, 53, 54, visits[0], v)
    c.bezier(visits[-1], v, 397, 111, 412, 119, 427, 126)
    c.setFillColor(INK)
    c.circle(427, 126, 2.7, stroke=0, fill=1)
    for j, (a, b) in enumerate(zip(visits, visits[1:])):
        y = (140, 39, 128, 46)[j]
        curve = c.beginPath()
        curve.moveTo(a, v)
        curve.curveTo(a+24, y, b-24, y, b, v)
        c.setStrokeColor(TEAL if j % 2 else INK)
        c.setFillColor("#E3F2F0")
        c.drawPath(curve, stroke=1, fill=j % 2)
        if j % 2:
            c.setLineWidth(1.1)
            c.lines([(a, 29, a, 24), (a, 24, b, 24), (b, 24, b, 29)])
            label((a+b)/2, 8, f"Pair ({j+1}, {j+2})", TEAL)
            c.setLineWidth(1.9)

    c.setStrokeColor(TEAL)
    c.setLineWidth(.85)
    c.setDash(4, 3)
    c.line(25, v, 438, v)
    c.setDash()
    label(visits[0], 8, "Unpaired", RUST)
    for j, x in enumerate(visits, 1):
        c.setFillColor(RUST if j == 1 else TEAL)
        c.setStrokeColor("#FFFFFF")
        c.setLineWidth(1)
        c.circle(x, v, 8.4, fill=1, stroke=1)
        label(x, v-3.4, str(j), "#FFFFFF")
    c.save()


def github_url(url):
    parts = urlsplit(url)
    if parts.scheme or parts.netloc or not parts.path:
        return url
    base = "/" + ARTICLE.parent.relative_to(REPO).as_posix()
    path = posixpath.normpath(posixpath.join(base, parts.path))
    mode = "tree" if parts.path.endswith("/") else "blob"
    dest = f"/InauguralSystems/math/{mode}/{BRANCH}{path}"
    return urlunsplit(("https", "github.com", dest, parts.query, parts.fragment))


def display(formula):
    # Keep the equation number at normal size even for a wide display.
    tag = re.search(r"\\tag\*?\{[^{}]*\}", formula)
    width = r"\linewidth"
    if tag:
        formula = formula[:tag.start()] + formula[tag.end():]
        width = r"\dimexpr\linewidth-5em\relax"
    return (r"\adjustbox{max width=" + width + r"}{$\displaystyle "
            + formula.strip() + "$}" + (tag.group() if tag else ""))


def latex(source):
    """Edit the pandoc tree so links in lists and equations keep their context."""
    tree = json.loads(subprocess.check_output(
        ["pandoc", "-f", "markdown+tex_math_dollars-implicit_figures", "-t", "json"],
        input=source, text=True))

    def edit(node):
        if isinstance(node, list):
            for child in node:
                edit(child)
        elif isinstance(node, dict):
            kind, content = node.get("t"), node.get("c")
            if kind == "Link":
                content[-1][0] = github_url(content[-1][0])
            elif kind == "Image" and content[-1][0] == "Prescribed_Side.svg":
                # Keep the diagram with its explanation on the first page.
                node.update(t="RawInline", c=["latex", r"\includegraphics[width=\linewidth]{stick.pdf}"])
            elif kind == "Math" and content[0]["t"] == "DisplayMath":
                content[1] = display(content[1])
            elif kind == "RawBlock" and content[1].strip() == "<!-- pairing-diagram -->":
                node["c"] = ["latex", r"\par\noindent\includegraphics[width=\linewidth]{pairing.pdf}\par"]
            edit(content)

    blocks = []
    for block in tree["blocks"]:
        if block["t"] == "Header" and block["c"][0] == 2:
            # Leave short section endings on the same page as the next heading.
            page_break = (r"\ifdim\pagetotal>.45\textheight\clearpage"
                          r"\else\par\addvspace{14pt}\fi")
            blocks.append({"t": "RawBlock", "c": ["latex", page_break]})
        edit(block)
        blocks.append(block)
    tree["blocks"] = blocks
    return subprocess.check_output(["pandoc", "-f", "json", "-t", "latex", "--wrap=none"],
                                   input=json.dumps(tree), text=True)


def build(path, source=ARTICLE):
    from pypdf import PdfReader

    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        text = source.read_text(encoding="utf8")
        body = latex(text)
        if "pairing.pdf" in body:
            pairing_diagram(work/"pairing.pdf")
        if "stick.pdf" in body:
            subprocess.run(["inkscape", str(source.with_name("Prescribed_Side.svg").resolve()),
                            "--export-filename=stick.pdf"], cwd=work, check=True)
        title = re.search(r"^# (.+)$", text, re.M)
        if title:
            metadata = subprocess.check_output(["pandoc", "-f", "markdown", "-t", "latex",
                                                "--wrap=none"], input=title[1], text=True)
            body = r"\hypersetup{pdftitle={" + metadata.strip() + "}}\n" + body
        tex = work/"paper.tex"
        status = ("Formalized" if re.search(r"^\*\*Formalized · ", text, re.M)
                  else "Research draft")
        template = TEX.replace("@STATUS@", status).replace("@HEADER@", status.upper())
        tex.write_text(template + body + "\n" + r"\end{document}", encoding="utf8")
        for _ in range(2):
            job = subprocess.run(["pdflatex", "-no-shell-escape", "-interaction=nonstopmode",
                                  "-halt-on-error", tex.name], cwd=work,
                                 stdout=subprocess.PIPE, text=True)
            if job.returncode:
                raise RuntimeError(job.stdout[-2200:])
        for line in job.stdout.splitlines():
            if "Overfull" in line or ("Warning:" in line and "epstopdf" not in line):
                print(line)
        pdf = tex.with_suffix(".pdf")
        pages = len(PdfReader(pdf).pages)
        shutil.copyfile(pdf, path)
        print(f"Wrote {pages} pages to {path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Destination PDF")
    parser.add_argument("--source", type=Path, default=ARTICLE, help="Override the article Markdown")
    args = parser.parse_args()
    build(args.output, args.source)
