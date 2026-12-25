"""Build the offline document. Requires Pandoc on PATH."""
from pathlib import Path
from subprocess import run
import re

from html_data import data
import json
sources = [
    ("pair", "01   The two-square experiment and complete ordered counts"),
    ("history", "02   Local degree, winding and the original spiral experiment"),
    ("fixed", "03   One fixed curve, the general obstruction and sources"),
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
Path("One_Bit.html").write_text(out.replace("/*DATA*/null",json.dumps(data(),separators=(",",":"))))
