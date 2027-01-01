#!/usr/bin/env bash
# Run in a fresh checkout with Lean 4.37.1 or elan, Git, and Bash.
set -euo pipefail
cd "$(dirname "$0")"
export LEAN_NUM_THREADS="${LEAN_NUM_THREADS:-3}"
export LEAN_ABORT_ON_PANIC=1
if [[ "${1:-}" != "--cached" ]]; then
  lake exe cache get Mathlib.Analysis.InnerProductSpace.Continuous Mathlib.Analysis.Complex.Basic \
    Mathlib.Topology.Order.Compact Mathlib.Basic.Real.Basic Mathlib.Tactic.Linarith \
    Mathlib.Tactic.NormNum Mathlib.Tactic.Ring Mathlib.Analysis.SpecialFunctions.Pow.Real \
    Mathlib.Analysis.Asymptotics.SpecificAsymptotics Mathlib.Topology.MetricSpace.HausdorffDistance
fi
lake build PairedCuts
scratch="$(mktemp -d)"
trap 'rm -rf "$scratch"' EXIT
lake env lean -DautoImplicit=false -DwarningAsError=true paired-cuts/Audit.lean > "$scratch/axioms.txt"
diff -u paired-cuts/verification/axioms.txt "$scratch/axioms.txt"
# Export exactly the declarations whose transitive axiom lists were checked.
cut -d "'" -f 2 "$scratch/axioms.txt" > "$scratch/theorems.txt"
diff -u paired-cuts/theorems.txt "$scratch/theorems.txt"
echo "Axiom audit matched."
lake env lean -DautoImplicit=false -DwarningAsError=true paired-cuts/Controls.lean
echo "Controls passed."
bin="$(lean --print-prefix)/bin"
LEAN_NUM_THREADS=2 lake env "$bin/leanchecker" -v PairedCuts
echo "Lean kernel replay passed."
mapfile -t declarations < paired-cuts/theorems.txt
lake env "$bin/leanexport" PairedCuts -- "${declarations[@]}" | "$bin/nanoda_bin" paired-cuts/nanoda.json
