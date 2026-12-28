#!/usr/bin/env bash
# Run after lake build. Export the smooth theorem and its transitive dependencies.
set -euo pipefail
cd "$(dirname "$0")"
bin="$(lean --print-prefix)/bin"
export LEAN_ABORT_ON_PANIC=1
lake env "$bin/leanexport" L292.Smooth -- L292.smooth_prescribed_side | \
  "$bin/nanoda_bin" nanoda.json
