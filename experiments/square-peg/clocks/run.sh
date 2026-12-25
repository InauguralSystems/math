#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
g++ -std=c++17 -O3 screen.cpp -o screen
python3 attack.py
python3 check.py
python3 certify.py
python3 replay.py
python3 clock/triangle_controls.py
python3 other/perimeter.py
python3 plot.py
