#!/usr/bin/env bash
# Use a copy of the archive if you want to preserve the recorded timings.
set -eu
cd "$(dirname "$0")"
base="$PWD"
for item in search retain seeds certified; do
    g++ -std=c++17 -O3 "$item.cpp" -o "$item"
done
python3 inputs.py
python3 holdout.py
python3 selftest_audit.py
python3 controls.py
for dest in . check; do
    (
    cd "$dest"
    "$base/search"
    python3 "$base/collect.py"
    python3 "$base/parallel_check.py"
    "$base/search" time
    "$base/retain"
    python3 "$base/analyse.py"
    python3 "$base/seeds.py" prepare
    "$base/seeds"
    python3 "$base/seeds.py"
    python3 "$base/bounds.py"
    "$base/certified"
    python3 "$base/certified.py"
    )
done
python3 verify.py
python3 figure.py
