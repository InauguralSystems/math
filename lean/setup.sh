#!/usr/bin/env bash
# Fetch the Apache-2.0 Jordan and area proofs at their pinned revisions.
# Build only the modules imported by L292, excluding upstream benchmarks.
set -euo pipefail
cd "$(dirname "$0")"

fetch_proof_source() {
  local src=".lake/packages/$1" url="$2" rev="$3"
  if [[ ! -d "$src/.git" ]]; then
    git init -q "$src"
    git -C "$src" remote add origin "$url"
    git -C "$src" fetch --depth 1 origin "$rev"
    git -C "$src" checkout --detach "$rev"
  fi
  if [[ "$(git -C "$src" rev-parse HEAD)" != "$rev" || -n "$(git -C "$src" status --porcelain)" ]]; then
    echo "Expected a clean checkout of $1 at $rev in $src" >&2
    exit 1
  fi
}

fetch_proof_source jordan_pick https://github.com/rkirov/jordan_pick.git \
  b3c9b7cf7358bf81a077d78ad67e6e8247869ddd
fetch_proof_source isoperimetric https://github.com/kim-em/isoperimetric.git \
  43d68c73dcf24ff3ef06d7ff6c8ff443fc37946c
lake exe cache get
