"""Build the offline document. Requires Pandoc on PATH."""
from pathlib import Path
from subprocess import run
import re

sources = [
    ("spiral", "01   The spiral count, noise bounds and computation"),
    ("audit", "02   The limit lemma, descent and noisy fjords"),
    ("annulus", "03   Separating families, vertex order and sources"),
]
result = []
for name, title in sources:
    proc = run(["pandoc", "-f", "markdown+tex_math_single_backslash", "-t",
                "html5", "--mathml", "--wrap=none", name+".md"],
               capture_output=True, text=True, check=True)
    if proc.stderr:
        print(proc.stderr)
    body = re.sub(r' id="[^"]+"', '', proc.stdout)
    body = body.replace('<table>', '<div class="scroll"><table>').replace('</table>', '</table></div>')
    result.append(f'<details><summary>{title}</summary><article>{body}</article></details>')
out = Path("layout.html").read_text().replace('<!--ARTICLES-->', '\n'.join(result))
Path("Spiral_Squares.html").write_text(out)
