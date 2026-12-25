"""Build the offline document. Requires Pandoc on PATH."""
from pathlib import Path
from subprocess import run
import re

import json
sources = [
("family", "01    Why the unique square can be arbitrarily far away"),
("cross", "02    A crossing test that permits folds in both arcs"),
("parity", "03    The observer identity and its topological proof"),
("local", "04    Four tilted boxes that work on a circle"),
("protocol", "05    The original protocol for the 500 comparisons")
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
Path("Square_Observer.html").write_text(out.replace("/*DATA*/null",Path("models.json").read_text()))
