#!/usr/bin/env bash
# Fetch the Apache-2.0 Jordan/area proofs at their audited revision.
# The upstream package also depends on a separate benchmark for its final
# inequality. The Jordan and area modules have no imports from that benchmark.
set -euo pipefail
cd "$(dirname "$0")"
src=.lake/packages/isoperimetric
rev=43d68c73dcf24ff3ef06d7ff6c8ff443fc37946c
if [[ ! -d "$src/.git" ]]; then
  git init -q "$src"
  git -C "$src" remote add origin https://github.com/kim-em/isoperimetric.git
  git -C "$src" fetch --depth 1 origin "$rev"
  git -C "$src" checkout --detach "$rev"
fi
if [[ "$(git -C "$src" rev-parse HEAD)" != "$rev" || -n "$(git -C "$src" status --porcelain)" ]]; then
  echo "Expected a clean checkout of isoperimetric at $rev in $src" >&2
  exit 1
fi
lake exe cache get
