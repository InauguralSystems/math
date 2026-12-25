# Split contacts at fixed right angles

Status: Proof draft

[Argument](notes/split.md) · [L105](../../../lemmas/topology/L105-split.md) · [Example](examples/split.json)

```sh
python3 split.py examples/split.json
python3 -m unittest -v test_split
```

Supply a simple counterclockwise polygon with rational coordinates. By default the tool constructs three marks from a diameter as in A82. The `choice` field identifies a third point on the diameter line, a point on its perpendicular bisector, or a square found using the two perpendicular diameters. Alternatively supply `marks` as a strictly increasing list of an odd number of edge times, at least three. Edge time $i+t$ with $0\le t<1$ lies at fraction $t$ of edge $i$, numbering from zero. For $2k+1$ marks each chord from mark $j$ to mark $j+k$ must have at least one completed corner strictly exterior in each direction of completion.

For each pivot the program reports the opposite arc by its two endpoint times and counts each leg separately. It intersects both moving targets with the relevant polygonal paths by exact determinants, retaining the two ends of any overlap. A simultaneous hit gives a square in positive geometric order starting at the pivot. Otherwise each open interval where the last corner is interior gives a winding calculation on a rectangle as in A82 §4. The first variable follows the leg on the opposite arc. Each integer is recorded in `degrees`, and only its parity enters the sum.

If `excluded_by_parity` is true, the total is even and the square-free hypothesis fails by A82. An odd total is inconclusive. The example has diameter endpoints at 0 and 2 and a third mark at $58/15$. Each leg at this third pivot contributes odd parity, so the sum is even. The unit tests also cover a polygon with odd total, tangency, overlapping segments, an exact square and five marks.
