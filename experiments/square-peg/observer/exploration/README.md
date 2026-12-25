# Earlier angle searches

These exploratory scripts predate the [envelope certificate](../../envelope/README.md). The text outputs were regenerated when archiving the scripts.

- Run `python3 angle_probe.py` with NumPy and SciPy to regenerate [28 numerical searches](angle_probe.txt). The optimizer seeks a signed margin at four observer positions and seven angular separations. Missing a feasible point is inconclusive.
- With this directory as the working directory, run `PYTHONPATH=.. python3 bridge.py` on a POSIX shell to repeat [the rational search](bridge.txt) at 135 and 180 degrees. The output lists position, angle, retained regions and possible hits, then an example if available. A surviving relaxed candidate still requires checking.
- [box.py](box.py) and [hull.py](hull.py) preserve earlier 180-degree bounding routines for regions of observers. Both export `go(O, angle, delta)` and assume the parent directory is on the Python import path. These are exploratory implementations. Here “hull” refers to bounds on the chord endpoints. The separate [filled-square test](../../hull/README.md) uses a different construction.
