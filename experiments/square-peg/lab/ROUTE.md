# Three supports and the open parity comparison

Status: Proof draft

[Open statement and reduction](notes/route.md) · [L104](../../../lemmas/topology/L104-route.md) · [Example](examples/route.json)

From this directory run

```sh
python3 route.py examples/route.json
python3 -m unittest -v test_route
```

Supply a simple counterclockwise polygon with rational coordinates and three increasing vertex indices in `supports`, starting the numbering at zero. Each selected vertex must lie on the boundary of the convex hull.

The tool moves one endpoint at a time around the six segments of the loop in A81. Each moving target is affine on each step between polygon vertices. Solve against every edge by a two-by-two determinant. A vertex hit, a hit at a step boundary, an overlapping segment or a square on a tested loop makes the run inconclusive. Retain the triangle when the remaining corner lies strictly inside. To test whether a lifted angle is principal, the program uses the winding along a path avoiding the base vertex followed by straight return, as implemented by the [angle checker](BRIDGE.md).

Each hit gives the loop segment `leg` numbered 0 through 5, the chord test `gap`, the times of $U,P,Q$ in edge units, and the signed crossing. The output reports signed totals $S,D$ before reducing modulo two. The example gives $S=0,D=1$. Changing the three indices to $1,2,3$ gives $S=D=0$ on the same polygon. A difference between loops is allowed because the polygon has squares. The tests cover all four pairs of parities.

The flag `parity_equal` describes just this choice of supports. A numerical match on some polygons cannot prove the open statement. A mismatch on a polygon with squares cannot refute it.
