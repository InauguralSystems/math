#!/usr/bin/env bash
# Run after lake build. Export all three main theorems and their transitive dependencies.
set -euo pipefail
cd "$(dirname "$0")"
bin="$(lean --print-prefix)/bin"
export LEAN_ABORT_ON_PANIC=1
lake env "$bin/leanexport" L292 -- \
  L292.smooth_prescribed_side L292.rectifiable_ae_prescribed_side \
  L292.rectifiable_side_of_domain_lemma | \
  "$bin/nanoda_bin" nanoda.json
