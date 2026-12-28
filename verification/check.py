"""Replay the square peg checks in disposable directories. Run from anywhere."""
import argparse
import csv
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "experiments" / "square-peg"

# Each list specifies a group of related checks. Every script runs from its own
# experiment's root unless a different working directory is indicated by @.
SUITES = {
    "lab": ["-m unittest discover -v", "audit.py", "collarablation.py --check",
            "closestbridge/check_spiral_bounds.py", "twincoils/check.py"],
    "conformal": ["-m unittest discover -v"],
    "tracking": ["verify.py", "selftest_audit.py", "parallel_check.py",
                 "../parallel_check.py@check", "controls.py"],
    "clocks": ["check.py", "replay.py", "clock/triangle_controls.py", "other/perimeter.py"],
    "degree": ["check.py", "check.cjs"],
    "parity": ["check.py", "test.cjs"],
    "diagonals": ["check.py", "view.cjs"],
    "spiral": ["bounds.py", "test_cells.py", "check_cross.py"],
    "history": ["local.py", "slab.py", "crossing.py", "shrink.py", "branches.py",
                "original_bounds.py", "ui.cjs"],
    "crossings": ["test.cjs"],
    "observer": ["run.py", "tent.py", "folded.py", "circle.py", "ui.cjs"],
    "envelope": ["Envelope_Check.py --csv", "verify_envelope.py"],
    "hull": ["test_hull.py", "review_checks.py"],
    "traversal": ["supplied/narrow_arrowhead.py", "ray_replay.py", "arrowhead_certificate.py",
                  "L12_check.py", "Adaptive_separator.py", "Spiral_markers.py",
                  "Marker_counterexample.py", "L12_contacts.py", "L12_returns.py",
                  "L12_joint.py", "L12_bit.py", "ui.cjs", "arrowhead_connector.py",
                  "comb_check.py", "comb_ui.cjs"],
}
# Delete each file from the work copy first so a missing write cannot pass.
REPORTS = {
    "tracking": ["results/controls.csv"],
    "clocks": ["clock/triangle_controls.csv", "other/perimeter.csv"],
    "history": ["ordered.csv"],
    "observer": ["observers.csv"],
    "envelope": ["Envelope_Boxes.csv"],
    "hull": ["hull_audit.csv"],
    "traversal": ["ray_replay.csv"],
}


def compare(old, new):
    if old.read_text() != new.read_text():
        raise ValueError(f"Regenerated output differs from {old}")


def run(suite, verbose):
    source = SOURCE / suite
    with TemporaryDirectory(prefix="peg-") as tmp:
        work = Path(tmp) / suite
        shutil.copytree(source, work, ignore=shutil.ignore_patterns("__pycache__"))
        if suite == "lab":
            for path in ("observer/curves.json", "observer/observers.csv", "hull/hull_audit.csv"):
                target = work.parent / path
                target.parent.mkdir(exist_ok=True)
                shutil.copyfile(SOURCE / path, target)
        if suite == "conformal":
            lab = work.parent / "lab"
            lab.mkdir()
            for name in ("search.py", "sizelaw.py"):
                shutil.copyfile(SOURCE / "lab" / name, lab / name)
        reports = REPORTS.get(suite, [])
        for path in reports:
            (work / path).unlink()
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1")
        for key in ("PYTHONOPTIMIZE", "RENDER"):
            env.pop(key, None)
        for step in SUITES[suite]:
            name, _, cwd = step.partition("@")
            argv = name.split()
            interpreter = "node" if argv[0].endswith(".cjs") else sys.executable
            print(f"  {suite} / {step}", flush=True)
            p = subprocess.run([interpreter, *argv], cwd=work / cwd, env=env,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            if verbose or p.returncode or (suite == "conformal" and "skipped=" in p.stdout):
                print(p.stdout, end="")
            p.check_returncode()
        for path in reports:
            compare(source / path, work / path)
        if suite == "observer":
            rows = list(csv.DictReader((work / "observers.csv").read_text().splitlines()))
            assert len(rows) == 500
            assert sum(r["truth"] != r["nearest"] for r in rows) == 82
            assert sum(int(r["cover"]) > 0 and r["truth"] == "0" for r in rows) == 139
        if suite == "hull":
            for path in ("curves.json", "observers.csv", "reader.py", "direct.py"):
                compare(SOURCE / "observer" / path, source / path)
            rows = list(csv.DictReader((work / "hull_audit.csv").read_text().splitlines()))
            assert len(rows) == 500 and all(r["status"] == "pass" for r in rows)
            assert sum((int(r["filled"]) - int(r["disk"])) % 2 for r in rows) == 167


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--suite", action="append", choices=list(SUITES),
                        help="Run only this suite. Repeat to combine suites.")
    parser.add_argument("--verbose", action="store_true", help="Print child process output.")
    parser.add_argument("--index-only", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Enable assertions. Remove -O or PYTHONOPTIMIZE.")
    subprocess.run([sys.executable, "-B", str(ROOT / "verification/catalog.py")], check=True)
    if args.index_only:
        return
    suites = args.suite or list(SUITES)
    for name in suites:
        run(name, args.verbose)
    print(f"Passed {len(suites)} suites, {sum(len(SUITES[k]) for k in suites)} commands. "
          "No proof status changed.")


if __name__ == "__main__":
    main()
