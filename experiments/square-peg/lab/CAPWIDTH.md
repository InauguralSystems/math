# Testing widths on individual contact arcs

Status: Proof draft

Run from this directory.

```sh
python3 capwidth.py examples/capwidth.json --details
python3 -m unittest test_capwidth
```

Give a counterclockwise simple `polygon` and an interior `center` in rational coordinates. Use fraction strings for exact noninteger input. At least two distinct nearest points are required. The script recovers all contacts, including ones in edge interiors, in units of one clock step per edge. The last arc can wrap past the final edge.

For each arc, `exclusions` lists failed necessary conditions from [A159](notes/capwidth.md) under square exclusion and nonzero arc value. The area is for the symmetric convex hull around the center. The two rays use the ordinary arc hull with coordinates relative to the center. Optional `probes` give rational half-angle tangents in $[0,1)$, defaulting to $0,1/8,1/5,1/4$. At each probe the checker tests all rotations, allowing separate heights on the two rays. `pair@1/8` means that even this weaker requirement fails.

A true `criterion_met` means every arc has at least one exclusion. False is inconclusive. This tests the geometric criterion only. It neither computes the hypothetical arc integers nor verifies the degree argument.
