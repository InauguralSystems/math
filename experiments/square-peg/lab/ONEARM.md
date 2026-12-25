# Incident chords at a marked vertex

Status: Proof draft · [A91](notes/onearm.md) · [L114](../../../lemmas/geometry/L114-onearm.md)

This checker tests every vertex of a simple polygon as a possible mark. It gives exact samples for failed tests, including failures at nonvertex points of the moving edge.

```sh
python3 onearm.py examples/onearm.json --witness
python3 onearm.py - < examples/onearm.json
python3 -m unittest test_onearm
```

Use one `polygon` or `xy` array of coordinate pairs, in either traversal direction. Repeating the first point at the end is optional. Integer, decimal and rational string coordinates are supported. The calculation uses fractions, with one time unit per edge starting at vertex zero.

## Three tests

Let $P$ be the marked vertex and $Q$ any other point on the curve. Write
$$
           U=P+\epsilon i(Q-P),\qquad V=Q+\epsilon i(Q-P)
$$
for $\epsilon=1,-1$.

* `right_sector` asks whether the whole polygon fits in a closed right sector at $P$. A negative dot product of two vertex directions rules it out. Conversely if all such products are nonnegative, fix one direction as angle zero. The other directions have angles in $[-\pi/2,\pi/2]$ and the two extreme angles differ by at most $\pi/2$. The sector is convex and contains the edges as well.
* `quarter_turn_clear` asks whether the polygon and its positive quarter-turn about $P$ meet only at $P$. A failure gives both boundary times and positions. The negative rotation gives the same intersection test by inverting the rotation. When the test passes, each rotated punctured curve is exterior by connectedness, since it avoids the boundary and a point farthest from $P$ cannot rotate into the interior.
* `all_incident_excluded` checks the full incident chord test of A91. For each sign at least one of $U,V$ must be strictly exterior for every $Q\ne P$. The field `incident_blockers` gives one sample per failing sign, with both targets and their locations. A simultaneous boundary hit also gives an exact `square_at_vertex` in geometric counterclockwise order.

The field `quarter_turn_marks` lists the vertices passing the rotation test. The potentially larger list `passing_marks` uses the full incident test. With at least two such marks `passes` is true. Indeed a passing polygonal mark has interior angle strictly below $90^\circ$. Otherwise on one incident ray a short side turned into the local sector gives a $90^\circ$ direction and a $45^\circ$ diagonal direction, both in the closed disk. Thus both polygonal arms are straight near a passing vertex, have distinct tangent rays and satisfy the local angular hypothesis of A91. Fewer than two passing marks leaves the test inconclusive.

The optional `--witness` runs an independent square search using [faces.py](faces.py) and [components.py](components.py). A sample may be found even when the marked-vertex test is inconclusive. It need not use either mark.

## Exact edge checks

On a whole input edge the two targets are affine functions of the edge parameter. The checker cuts at all their intersections with polygon edges, including both ends of every overlap. It evaluates every cut parameter separately and a midpoint on each remaining open interval, where the boundary or side status of each target is constant. Only the coincidence $Q=P$ is ignored. This handles isolated contacts, collinear overlaps and simultaneous hits.

## Examples

The [supplied polygon](examples/onearm.json) has exactly two passing vertices, 0 and 3. Both also pass the rotation test. At vertex 0 the directions $(1,-1)$ and $(3,6)$ have dot product $-3$, so no closed right sector contains the polygon there. An exact square has squared side $53/36$.

The full test gives a stronger result on this polygon.

```json
{"polygon":[[0,0],[2,-1],[3,-4],[4,-4],[4,5],[2,1]]}
```

Only vertex 4 passes the rotation test. At vertex 0 the point $(13/5,-14/5)$ at time $8/5$ rotates to $(14/5,13/5)$ at time $23/5$. Their sum lies beyond the rightmost supporting line $x=4$. The full edge checks show that vertices 0 and 4 both pass the incident chord test.

For a control, a $4$ by $3$ rectangle has a right sector at every vertex. Every vertex fails the other two tests. The checker reports squares at the vertices even without the optional search.
