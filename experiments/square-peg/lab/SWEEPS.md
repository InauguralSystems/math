# Ordered sweeps at both ends of an arc

Status: Proof draft

[A53](notes/sweeps.md) · [L76](../../../lemmas/topology/L76-sweeps.md)

The checker tests the chronological condition of A53 §1 on a supplied polygonal cover. It also runs [A52](SECTORS.md) on the same intervals and reports which theorem gives the size bound when available.

```sh
python3 -B sweeps.py examples/sweeps.json
python3 -B sweeps.py --witness - < examples/sweeps.json
python3 -B -m unittest -v test_sweeps
```

## Input and example

Use `polygon` or `xy` for an ordered list of vertices of a simple closed polygon. An explicit closing copy of the first vertex is optional. Coordinates may be integers, decimals or quoted fractions. Each pair `[a,b]` in `intervals` describes the arc beginning at vertex $a$ and continuing in input order through vertex $b$, wrapping around as necessary. Indices start at zero and exclude the optional closing copy.

Every vertex must be strictly inside at least one interval in parameter order. This covers the open edges too, since all interval endpoints are vertices. The angular test uses **positive traversal order** at both ends. For clockwise input, the checker reverses the order within each specified arc for that test.

The [example](examples/sweeps.json) has seven vertices. Its seven intervals each cover two consecutive edges. On $[0,2]$ the rays from vertex 0 to vertices 1 and 2 have dot product $-11$ and determinant $-9$. They make a clockwise sweep larger than a right angle. The same cover fails A52 but passes A53, with strictness at equal radii. The full least mark gap is one edge time, or $1/7$ lap. The minimum squared separation is $9/50$, giving a squared side lower bound of $9/100$.

## Exact checks

At each endpoint take the nonzero rays from that point to the vertices of the interval. Some closed semicircle contains the rays precisely when one ray $u$ satisfies $\det(u,v)\ge0$ for every ray $v$. The checker uses this $u$ as the starting ray of a lifted angular interval of width $\pi$. If none exists, `semicircle_start` is null.

On each edge missing the endpoint the lifted angle is monotone or constant. The edge incident to the endpoint has constant direction away from it. Consequently checking chronological pairs of vertex rays suffices. A positive determinant and negative dot product detect a forward rise strictly between $90^\circ$ and $180^\circ$. For opposite rays, a rise of $180^\circ$ starts on $u$, whereas a fall starts on its opposite. The field `excessive_rise` identifies a violating ordered pair. These computations use no fixed horizontal branch cut or rounded angles.

If all rises are at most $90^\circ$, equality can occur only at vertices or on radial edges. Otherwise moving a point slightly along its edge could increase the rise while preserving the order. The checker compares the squared radius intervals on the incident radial pieces, including the edge from the endpoint itself. It reports `equal_radius_right_angle` only if two such pieces attain the same positive radius at a forward right angle. The indices in `ray_vertices` specify the directions. A contact at the reported radius may lie inside an edge.

## Result and size

Exit 0 means the cover passes and A53 gives an ordered square. Exit 1 means the supplied cover fails the test. Exit 2 indicates invalid data or a file error. Failure of a cover does not imply absence of squares.

When all equal-radius pairs satisfy the strict test, the checker uses [sectors.py](sectors.py) to minimize squared Euclidean distance over pairs of continuous edge times separated in circular time by at least the **full** least gap between consecutive marks. The squared side bound is half this minimum. If an equal-radius right angle occurs, a passing A52 test still supplies this bound. Otherwise only existence is reported. The checker does not test the weaker intersection conditions of A53 §2.

The optional `--witness` uses the exact polygonal solver on a passing input. It seeks a square meeting the displayed bound when present. The reported vertex keys $X,Z,Y,W$ are counterclockwise. Times use one unit per edge of the input polygon. The search can inspect up to the fourth power of the edge count in combinations.
