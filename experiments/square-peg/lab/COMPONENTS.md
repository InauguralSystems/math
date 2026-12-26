# Connected families of inscribed squares

Status: Proof draft

Run from this directory with Python 3.10 or later. The tool accepts one simple polygon as JSON and reports all connected components of **labeled** squares of positive side. It handles isolated solutions, one-parameter families, and families with two free parameters. The answer is specific to the supplied polygon.

~~~sh
echo '{"polygon":[[0,0],[1,0],[1,1],[0,1]]}' | python3 components.py - --graph
echo '{"xy":[[0,0],[3,0],[3,1],[0,1]]}' | python3 components.py -
echo '{"polygon":[[0,0],[4,0],[0,3]]}' | python3 components.py -
python3 -B -m unittest -v test_components
~~~

A file path can replace the dash. Use either `polygon` or `xy`. The first vertex may be repeated once at the end. Use integers, decimal JSON numbers or quoted fractions. The command reads them as exact rationals. Either traversal orientation is accepted. Collinear subdivisions are allowed. The tool rejects zero-length edges, repeated vertices, overlaps, crossings and contacts of nonadjacent edges. Malformed inputs and a budget failure exit with status 2. The optional `--max-cases N` bounds the number of edge quadruples $n^4$ before interval pruning.

## Examples

| Polygon | Labeled components | Unlabeled components | Dimension | Separating components |
| --- | ---: | ---: | ---: | ---: |
| Unit square | 1 | 1 | 1 | 1 |
| Three-by-one rectangle | 4 | 1 | 1 | 0 |
| Right triangle above | 8 | 2 | 0 | 0 |
| Arrowhead `[[-1,0],[0,6],[1,0],[0,12]]` | 28 | 7 | 0 | 0 |
| Octagon below | 4 | 1 | 2 | 0 |

~~~sh
echo '{"polygon":[[8,0],[10,0],[7,7],[5,5],[0,4],[0,2],[2,-2],[4,-4]]}' | python3 components.py - --graph
~~~

For this octagon choose $X=(a,0)$ and $Y=(0,b)$ independently with $8\le a\le10$ and $2\le b\le4$. Then $Z=((a+b)/2,(a+b)/2)$ and $W=((a-b)/2,(b-a)/2)$ lie on the two designated slanted edges. This gives a whole two-dimensional cell. Its four time vertices are enough to describe that cell.

## Reading the result

The public labeling $X,Z,Y,W$ goes counterclockwise around a square. Thus
$$
Z=(X+Y-i(Y-X))/2,\qquad W=(X+Y+i(Y-X))/2.
$$
The [path solver](SEARCH.md) uses the other names for the two completed vertices, so the public labels here correspond to its $X,W,Y,Z$. The polygon’s input direction is preserved. A time $i+t$ means the fraction $t$ along edge $i$ in input order. Times are reduced modulo the number of edges $n$. This clock gives one time unit per edge.

- Each `components` entry gives a zero-based ID, one exact sample, the vertex and cell counts, the maximum cell dimension, and whether this is a single isolated point. The sample’s `times` are in public labeling order. Its `traversal_order` records how the polygon visits those labels starting at X. This order stays fixed on the component because distinct corners cannot collide.
- `R` is the component ID after advancing the labels by one counterclockwise step. `half_turn_invariant` tests whether applying that operation twice gives the original component. `R_orbits` lists the cycles of this permutation. Each orbit corresponds to one connected component after forgetting the label. In positive dimension, the number of components counts families, each with infinitely many squares.
- `winding_gcd` generates the subgroup of first-time winding numbers on closed walks. A nonzero value gives `separates: true`. Separation concerns the ends of the directed-chord cylinder, as in [L8](https://github.com/InauguralSystems/math/blob/main/lemmas/topology/L08-separating-families.md) and the [multiplicity note](notes/multiplicity.md).
- With `--graph`, the array `vertices` contains all distinct time vertices with component IDs. Each positive cell gives four edge indices, vertex indices into that array, and the corresponding first times **before** reduction modulo $n$. For instance a closing edge can have first times $n-1,n$ even though its second endpoint has reduced time 0. Recover the other lifted times by adding $n$ to each reduced time smaller than its edge index. A cell is the convex hull of those lifted tuples in its edge box. The same solution can lie on several cells. This accounts for higher cell counts at a polygon vertex.

## Why the calculation works

**Closed cells.** The four square equations are affine on each product of closed edges. The implementation uses [search.py](search.py) to reject impossible products by exact interval bounds, reduce the linear system and enumerate every vertex of its intersection with the unit four-cube. Every nonempty bounded polytope has vertices. Its dimension is at most two because the two diagonal times determine the remaining two points, and those points determine unique parameters on the selected nonconstant edges. One, two and at least three distinct vertices therefore correspond to dimensions zero, one and two.

**Collisions.** If the diagonal endpoints coincide, all four points coincide. Any edge box containing this tuple uses edges through one point. On a Jordan polygon their union lies on a single line or on two rays with a common endpoint. Four square vertices cannot lie there. Three cannot be collinear, and a two-plus-two split would require either two parallel supporting lines or the two diagonals meeting at their midpoint, which the rays cannot straddle. Hence collapsed cells contain no positive solutions. Discarding them leaves a finite compact union.

**Connectivity.** Intersections between distinct closed edge boxes are common faces after identifying the ends of the time circle. The shared square equations agree there, so any nonempty intersection of feasible cells is a face of each and contains a shared vertex. Join each cell’s first vertex to all its others and identify equal vertices modulo $n$ in every coordinate. These stars preserve connected components. They also preserve the winding subgroup. One can triangulate the polyhedral complex, deform a loop into its edge graph, and replace each edge in its cell by the path through the chosen star center. Convexity supplies the homotopy. Alternatively, subdivide a polygonal loop into cell segments and move each switch point in the shared face to one of its vertices.

**Winding.** Give an oriented star edge the difference of its lifted first times. Along a spanning tree accumulate these differences from a root. For every edge from $u$ to $v$ of weight $d$, the discrepancy $P(u)+d-P(v)$ is a multiple of $n$. The resulting integers after division by $n$ are the fundamental-cycle windings. Their greatest common divisor is zero exactly when all loop windings vanish.

**Separation.** Project to the first time and the forward gap to the next corner, or to the opposite corner. In both cases the two selected points determine the whole square, so this compact polyhedron embeds in the open cylinder with the same first-time winding. The projection is piecewise linear after cutting along the time seam. A nonzero-winding loop separates the two ends, as can be seen by splitting the polygonal loop into simple cycles. Conversely a separating connected polyhedron has a compact regular neighborhood in the cylinder retracting onto it. The oriented boundary of the lower complementary region in a truncated cylinder consists of the lower end circle and boundary circles of that neighborhood. At least one of those latter circles must carry nonzero winding to cancel the lower circle. Retraction gives the required loop in the component.

**Relabeling.** A quarter turn permutes both cells and vertices. The signed winding stays the same because the forward gap from the first to the next time is a continuous real function along a loop. The implementation checks this consistency, the image component of every vertex and the fourth power of the permutation. The finite components are pairwise separated compact subsets, so quotienting by the permutation groups exactly the components in each orbit. This procedure makes no extrapolation from polygonal approximations to a limiting curve.
