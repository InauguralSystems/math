# Reproducing the square peg work

## Run from the repository root

Use Python 3.10+ with assertions enabled, NumPy and Node.js 18+. The reference replay used Python 3.12.16, NumPy 2.3.5 and Node.js 24.24.0 on Linux. Use an environment with NumPy installed or run `python3 -m pip install numpy` first. No network access is needed for the checks themselves.

```sh
python3 verification/check.py --index-only
python3 verification/check.py --suite observer --suite hull --verbose
python3 verification/check.py --suite traversal --verbose
python3 verification/check.py
```

The default runs the [catalog check](catalog.py) and 56 commands in [14 suites](../experiments/square-peg/README.md). Each suite works in a fresh temporary copy and leaves the committed results untouched. A nonzero exit means a check failed. Use `--suite NAME --verbose` with any directory name in the experiment index to inspect one run.

## What gets checked

- The [lab](../experiments/square-peg/lab/README.md) (Proof draft) checks rational square witnesses, sufficient conditions and the offline report builder. It also compares exact square counts and both coverage counts across the 500 archived probes. It reproduces all 324 rows of the [registered comparison](../experiments/square-peg/lab/COLLARPHASE.md). The reported prediction failure is the expected scientific outcome of that replay. The [calm-tail checks](../experiments/square-peg/lab/README.md#calm-tail-checks) cover the numerical bounds in A299 and A301. Run just its tests with `python3 verification/check.py --suite lab --verbose`.
- The [conformal study](../experiments/square-peg/conformal/README.md) tests L191–L197. Run `python3 verification/check.py --suite conformal --verbose`. Install SymPy and mpmath for the independent symbolic and interval tests. The standard-library tests run without them. Missing packages produce explicit skips.
- Record IDs, dependency references, cycles, the generated lemma index and simple local Markdown link targets. External links and mathematical correctness are outside the catalog check.
- The scripts and expected outputs listed in [check.py](check.py). Eight CSV reports are deleted in the temporary copies, regenerated and compared as text after newline normalization. These include the direct observer and filled-square tables. The paired comparison also checks that the two suites use the same curves, reference solver, disk reader and observer placements.
- The experiment scripts check additional rational inequalities, enclosures, numerical residuals, controls, archived witnesses and embedded page logic. JavaScript tests simulate a minimal document. They do not test browser layout.
- The [traversal suite](../experiments/square-peg/traversal/README.md) replays the arrowhead samples, [four seeds of the ray-counting experiment](../experiments/square-peg/traversal/Ray_replay.md), nine original certificate scripts, two new rational controls and seven offline views. Several scripts share arithmetic primitives. The checks cover the stated inputs and bounds. The topological deductions remain subject to mathematical review.
- An output match can share assumptions or code with the original computation. See the notes for individual checks. A replay does not supply peer review, a machine-checked proof or an independent new sample.

## Paired observations

The [research note on paired observations](../notes/paired-observations.md) has a separate, standard-library replay. Run `python3 experiments/paired-observations/check.py` from the root for the probability table, prime pairs and shifted control. This experiment is independent of the square peg suites.

## Additional rebuilds

To regenerate the tracking and clock searches, use the two `run.sh` scripts in **disposable copies** of their directories. They overwrite generated files. They require Bash, g++ with C++17 support, Python, NumPy and Matplotlib. Elapsed times vary by machine. Compare mathematical fields separately. The [tracking](../experiments/square-peg/tracking/README.md) and [clocks](../experiments/square-peg/clocks/README.md) notes describe the inputs and outputs.

Optional exploratory optimization uses SciPy. Some HTML rebuilds need Pandoc and optional PNG rendering uses Sharp. The checked-in HTML files are self-contained. See the directory notes for the exact commands. The external fjord and descent report is excluded because the original code and inputs are missing.

## Reviewing a lemma

For independent review record the claim ID, exact source revision, assumptions checked, dependent results, remaining objections and reviewer. To record a formal proof, include the theorem statement, file, pinned versions, command and any assumptions or axioms used. A proof of a restricted case should be recorded as such.

### L292 in Lean 4

[L292](../lemmas/analysis/L292-chordaction.md) is **Formalized**. Lean 4 checks both parts, including every prescribed length strictly between zero and the diameter for any rectifiable Jordan curve. The [coordinate test](../lean/tests/PartTwoCoordinates.lean) checks that the conclusion matches the earlier conditional theorem and recovers four distinct points on the original curve.

Follow the [build and replay instructions](../lean/README.md#check-the-proof) separately from the Python suites. The [independent Nanoda check](../lean/README.md#second-check) includes the local domain lemma, the unconditional theorem and their dependencies. It permits only `propext`, `Classical.choice` and `Quot.sound`.

### Paired cuts in Lean 4

[PairedCuts](../lean/PairedCuts.lean) shares the Lean and mathlib 4.37.1 pins with L292. It has a separate build target. The [research note](../conjectures/square-peg/Paired_Cuts_Lean.md) distinguishes the compact-set criterion from the [conditional spiral deductions](../lean/PairedCuts/Spiral.lean).

Run from the repository root with Bash 4 or later, Git, elan and Python 3.10 or later.

```sh
bash lean/check-paired-cuts.sh
(cd experiments/square-peg/lab && python3 -B -m unittest -v test_criticalspiral test_paired_cuts)
```

The [script](../lean/check-paired-cuts.sh) builds only `PairedCuts`, checks the axiom list against the [93 exported declarations](../lean/paired-cuts/theorems.txt), runs [six controls](../lean/paired-cuts/Controls.lean), replays the modules with Lean's kernel and sends the proofs with their dependencies to Nanoda. It uses the same three permitted axioms as L292. The first run needs network access for mathlib. Use `--cached` when the required modules are already present.

[Proof replay](../lean/paired-cuts/verification/replay.txt) · [Axiom lists](../lean/paired-cuts/verification/axioms.txt) · [Python controls](../lean/paired-cuts/verification/python-controls.txt) · [Checksums relative to the repository root](../lean/paired-cuts/verification/SHA256SUMS)
