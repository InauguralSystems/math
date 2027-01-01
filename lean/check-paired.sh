#!/usr/bin/env bash
# Run this target without the extra geometric dependencies of L292.
set -euo pipefail
cd "$(dirname "$0")"
export LEAN_ABORT_ON_PANIC=1
export LEAN_NUM_THREADS="${LEAN_NUM_THREADS:-3}"

if [[ "${1:-}" != --cached ]]; then
  mapfile -t imports < <(awk '/^import Mathlib\./ {print $2}' PairedObservations/*.lean | sort -u)
  lake exe cache get "${imports[@]}"
fi
lake build PairedObservations
lake env lean -DautoImplicit=false -DwarningAsError=true tests/PairedObservations.lean
echo "Paired observation controls passed."

bin="$(lean --print-prefix)/bin"
# Limit peak memory when replaying the Taylor and measure imports.
LEAN_NUM_THREADS=1 lake env "$bin/leanchecker" -v PairedObservations
echo "Lean kernel replay passed."
# Export all named public theorems. Nanoda rejects any unlisted axiom.
mapfile -t decls < <(awk '/^theorem / {print "PairedObservations." $2}' PairedObservations/*.lean)
echo "Checking ${#decls[@]} paired observation theorems and their dependencies."
lake env "$bin/leanexport" PairedObservations -- "${decls[@]}" | "$bin/nanoda_bin" paired-nanoda.json
