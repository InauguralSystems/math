"""Build or check the lemma index, dependency graph, and local Markdown links."""
from graphlib import TopologicalSorter
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "lemmas" / "README.md"
STATES = {"Elementary", "Standard", "Proof draft", "Verified", "Formalized", "Refuted"}


def records():
    items = {}
    for p in sorted((ROOT / "lemmas").glob("*/L*.md")):
        raw = p.read_text()
        ident, title = re.search(r"^# L(\d+) · (.+)$", raw, re.M).groups()
        num = int(ident)
        status = re.search(r"^Status: (.+)$", raw, re.M)[1]
        dep = re.search(r"^Depends on: (.+)$", raw, re.M)[1]
        if num in items or num != int(p.name[1:].split("-")[0]) or status not in STATES:
            raise ValueError(f"Invalid or repeated record {p}")
        if dep != "none" and not re.fullmatch(r"L\d+(, L\d+)*", dep):
            raise ValueError(f"Malformed dependencies in {p}")
        links = [int(d) for d in re.findall(r"L(\d+)", dep)]
        items[num] = (p.relative_to(OUTPUT.parent).as_posix(), title, status, links)
    graph = {n: row[3] for n, row in items.items()}
    missing = (set(range(1, 224)) | {x for deps in graph.values() for x in deps}) - items.keys()
    if missing:
        raise ValueError(f"Missing records {sorted(missing)}")
    list(TopologicalSorter(graph).static_order())
    return items


def index(items):
    lines = ["# Lemma index", "",
             "Each record states its assumptions, the argument and where it can fail. "
             "Dependencies refer to other local records. External theorems and longer arguments "
             "are linked in the individual notes.", "",
             "[Problem map](../conjectures/square-peg/README.md) · "
             "[Notation](../definitions/README.md) · [Status definitions](../README.md) · "
             "[Counterexamples](../counterexamples/README.md)", "",
             "| ID | Statement | Status | Uses |", "|---|---|---|---|"]
    for n, (path, title, status, deps) in sorted(items.items()):
        dep = ", ".join(f"[L{i}]({items[i][0]})" for i in deps) or "—"
        lines.append(f"| L{n} | [{title}]({path}) | {status} | {dep} |")
    lines += ["", "Regenerate with `python3 verification/catalog.py --write`"
              " from the repository root. The checker tests references and cycles. "
              "The mathematical implications still need review."]
    return "\n".join(lines) + "\n"


def local_links():
    count = 0
    for p in ROOT.rglob("*.md"):
        if set(p.parts) & {".git", ".venv", "node_modules", ".lake"}:
            continue
        for link in re.findall(r"\]\(([^()\s]+)\)", p.read_text()):
            path = link.split("#")[0]
            if not path or re.match(r"[a-z]+:", path):
                continue
            target = (p.parent / path).resolve()
            if not target.is_relative_to(ROOT) or not target.exists():
                raise ValueError(f"Broken link in {p.relative_to(ROOT)} to {link}")
            count += 1
    return count


if __name__ == "__main__":
    items = records()
    expected = index(items)
    if sys.argv[1:] == ["--write"]:
        OUTPUT.write_text(expected)
    elif sys.argv[1:]:
        raise SystemExit("Usage: python3 verification/catalog.py [--write]")
    if not OUTPUT.exists() or OUTPUT.read_text() != expected:
        raise SystemExit("Stale lemma index. Run python3 verification/catalog.py --write")
    print(f"Checked {len(items)} records, no dependency cycles, {local_links()} local links.")
