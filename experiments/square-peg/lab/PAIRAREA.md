# Exact area and overlap for two square completions

Status: Proof draft

[Proof, A143](notes/pairarea.md) · [Record L166](../../../lemmas/topology/L166-pairarea.md)

Run in the lab with Python 3.10 or later.

```sh
python3 pairarea.py examples/pairarea.json --details
python3 -m unittest test_pairarea
python3 review.py --pairareas pairareas.pdf
```

Give a simple counterclockwise `polygon` with integer or rational-string coordinates. Use `gap` for the two original vertex indices bounding a single open arc off the hull boundary. A wrapping gap is allowed.

Read $S,Q$ on the boundary and complete $P=S+i(Q-S)$ and $R=Q+i(Q-S)$. Keep $P$ strictly inside the polygon and $R$ strictly inside the chosen pocket. Split by the two defects at $R$ from $P$ to $S$ and $S$ to $Q$, as in [L162](notes/raypair.md). The first path follows the segment to its first boundary hit and continues on the polygon.

### How to read the output

| Field | Calculation |
|---|---|
| `area` | Area of the image, counting overlaps once |
| `mass` | Integral of the number of preimages |
| `positive` and `negative` | Contributions from each orientation, both unsigned |
| `signed` | Integral of the net degree |
| `absolute_degree` | Integral of the absolute value of the net degree |
| `peak` and its signed parts | Maximum counts off the projected seams |
| `coverage` | With `--details`, area by sheet count and net degree |

The fields `mass`, `positive`, `negative` and `signed` agree between the maps. Cancellation can change the other fields. In the [example](examples/pairarea.json) the gap wraps from vertex 4 to 1. Its area is $36233/2$. For the label $(0,-1)$ the image of $P$ has more than twice the area of the image of $R$, although each orientation integrates to the same amount for both.

### Verification

Triangulate the polygon and pocket. On each pair of edges, clip the clock square by the two inverse triangle conditions. Ignore zero determinant cells and seams since their images have area zero. Each surviving piece is convex and has constant pole labels in its interior. Check its signed area by both affine projections.

Independently overlay all projected pieces of each label. Split the horizontal coordinate at every vertex and every crossing of nonvertical edges. Inside each resulting slab the vertical order is fixed, and the length between two successive edges is affine. The midpoint rule is exact. Accumulate the area at every sheet count and degree, and compare both total and signed integrals with the piece sums. All calculations use rational arithmetic.
