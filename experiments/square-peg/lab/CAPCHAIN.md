# Certifying nested arcs from paths of disk centers

Status: Proof draft

Run from this directory.

```sh
python3 capchain.py examples/capchain.json --details
python3 -m unittest test_capchain
```

Give a counterclockwise simple `polygon`, an interior `root`, a marked boundary `clock` in edge units and a nonempty list of `paths`. Each path starts implicitly at the root. Its last point specifies a disk center whose radius is its distance to the polygon. Use decreasing radii and fraction strings for noninteger coordinates.

The script checks that every point of each path except its final point has strictly greater clearance. For a path step and a boundary segment, it rejects intersections, checks distances at the path vertices and projects the polygon endpoints onto the step. These checks suffice. A positive minimum between two segments with both feet interior requires parallel segments, in which case the minimizing pair can slide until at least one foot is an endpoint. A nontrivial interval of minimizing positions has two distinct ends, so equality only at the final center is safe.

The two nearest contacts surrounding the marked clock bound a gap if the cap misses the root, by [A160 §4](notes/capchain.md). Endpoints are lifted about the same clock to test nesting across the seam. The script also reports [A159 tests](CAPWIDTH.md) on each gap. A failed path only rejects that certificate. Passing the checks says nothing about the value of the hypothetical odd count on a polygon.
