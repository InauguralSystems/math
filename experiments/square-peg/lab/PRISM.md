# Contacts on strict diagonal components

Status: Proof draft

[Argument A72](notes/prism.md) · [L95](../../../lemmas/topology/L95-prism.md)

Run these commands from the lab directory.

```sh
python3 prism.py examples/prism.json
python3 -m unittest -v test_prism
```

Give a simple counterclockwise `polygon` or `xy` and an optional `gap` in laps, defaulting to one half. Give rational numbers as integers, decimals or quoted fractions. Each edge takes one time unit. The closing vertex may be repeated once. Use `-` for standard input.

## Reading the report

Write $U,P,Q,R$ for the vertices in counterclockwise geometric order. A strict diagonal has $U,Q$ on the boundary and $P,R$ strictly inside. The report labels each connected component of these ordered pairs. The `swap` index exchanges $U,Q$. A fixed component already implies a square by A71.

The three contact tests have $U,P,Q$ on the boundary and $R$ strictly inside.

| Test | Prescribed forward gap | Counted positively |
| --- | --- | --- |
| `x` | $U$ to $P$ | $Q$ enters |
| `z` | $P$ to $Q$ | $U$ enters |
| `y` | $U$ to $Q$ | $P$ enters |

Every retained hit has three times in edge units in the order $U,P,Q$. The two chronological orders have separate signed sums for each component. The program checks the side winding in two ways. It also checks the diagonal sum against the transposed component at the complementary gap. At a half lap this uses the original gap again.

Each row in `unbalanced` identifies a component and order violating the three-end identity under the square-free hypothesis. In the [pentagon example](examples/prism.json) the two failures are $+1,-1$ on components zero and two, and the side winding is one. Each failure implies a square. An empty list does not establish absence of squares.

These counts require isolated transverse crossings in open edges. Degenerate cases including a square on the test loop are reported with `regular=false` and a reason. The tool still reports the strict components. Invalid input gives exit code 2.

## Why the finite computation works

Triangulate the polygon by ear clipping as in [A69](STRIP.md). On each product of two boundary edges the maps to $P,R$ are affine. Clip its closed time square by the inverse images of two closed triangles, one per target. Keep positive-area polygons whose vertex mean maps both targets to the open domain. If a mean maps to a boundary face then its whole cell maps to that face by convexity and positive weights. The same test works along any shared segment. This handles maps of rank one along a triangulation line.

Glue pieces whose intersections contain a segment with a strict midpoint, including across the seams of the time torus. The implementation also accepts an overlap of positive area with a strict vertex mean. A strict point in the overlap joins the two cell interiors by straight segments of strict pairs. Conversely any path of strict pairs can be replaced in the open set by a polygonal path avoiding the finitely many cell vertices and crossing cell edges transversely, by a small perturbation of its intermediate points. The graph therefore computes precisely the open components. All relative interiors needed here are strictly inside the polygon even when the chart image follows an internal triangulation edge.

For each contact test split the lap at moving vertex times and solve for boundary hits by two determinants as in [A68](ITINERARY.md). Near a regular contact with $R$ inside, the local strict condition is an open affine half-plane in diagonal parameters, giving a unique incident component. This follows for side tests by the transversality argument in A68's checker, and for the diagonal test directly from the crossing. A small inward displacement selects exactly this component with the recorded sign. Hence the polygon counts reproduce the collar readings. Only the complementary diagonal and side-sum checks are unconditional on regular loops. The three-end identity also needs absence of squares in the intervening region.
