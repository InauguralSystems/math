#!/usr/bin/env bash
# Run after lake build. Export the five declarations below with all their dependencies.
set -euo pipefail
cd "$(dirname "$0")"
bin="$(lean --print-prefix)/bin"
export LEAN_ABORT_ON_PANIC=1
lake env "$bin/leanexport" L292 -- \
  L292.smooth_prescribed_side L292.rectifiable_ae_prescribed_side \
  L292.rectifiable_side_of_domain_lemma L292.local_domain_lemma \
  L292.rectifiable_prescribed_side | \
  "$bin/nanoda_bin" nanoda.json
