# Opposite supporting faces

Status: Proof draft · [A85](notes/faces.md) · [L108](../../../lemmas/geometry/L108-faces.md)

The checker follows the two supporting points of a convex hull through one turn. A flat face is traversed on the original polygon. At such a move the other point stays at an extreme vertex of the opposite face. It tests the two translated corners of the square as functions of the moving point.

```sh
python3 faces.py examples/faces.json --witness
python3 faces.py - < examples/faces.json
python3 -m unittest test_faces
```

Use a **counterclockwise simple polygon** under `polygon` or `xy`, with rational coordinates and optional repeated closing vertex. One time unit is one input edge. Times on a moving arc may continue past the period to keep an interval increasing. Vertices are indexed from zero. The geometry uses Python integers and fractions throughout.

## Reading a result

* `square_on_sweep` gives a square in counterclockwise geometric order directly on a move. The test includes supported portions of the polygon.
* `even_winding` excludes the necessary odd winding in A85. The checker reports the square size bound from Section 4.
* `different_windings` means that changing the order of parallel faces changes the winding. Each entry in `local_tests` specifies two closed arcs whose product must contain a directed square side by Section 5. The squared distance between those arcs gives a separate lower bound.
* `inconclusive` means all the tested windings agree and are odd. No absence of squares is inferred. The polygon with vertices $(0,0),(9,7),(2,2),(1,7),(-10,7)$ has this outcome.

With `--witness` the last step after a successful winding test also searches exact square solution cells using [components.py](components.py). If there is a local test, the sample must have its first two times on the pair of face arcs giving the largest local bound. In all searches the sample uses geometric counterclockwise order and need not follow the input traversal order. The optional cell search can be substantially more expensive than the sweep.

## Intervals and weights

Each entry of `events` is an array of possible orders at a single unoriented normal. For parallel opposite faces there are two orders. In each order `moves` gives the face endpoints and the held `pivot`. Collinear subdivisions and separate returns to the support line are retained when finding the `gaps`. The field `transverse_ratio` is $b/h$ from A85. The field `relative_depth` is the largest drop from the moving face divided by $h$.

Each move has a part for each sign in A85 (1). Sign $+1$ puts the pivot first in the directed side and sign $-1$ puts it second. The field `slope` is $m_\epsilon$ from Section 3, computed at hull directions to the vertices. The inequality defining the minimum extends by linearity to the convex hull since all ordinates in that frame are nonnegative. A null slope field means the direction is impossible. A gap can contain a strict interval only if its relative depth is **strictly above** `required_relative_depth_above`.

On each edge both corner paths are affine. The checker splits at intersections with the polygon, including both ends of collinear overlaps. It tests the breakpoints separately for simultaneous contacts. A midpoint determines each remaining open piece. The `runs` are maximal intervals where both corners are inside. For a directed side $A,E$ the corners are $D=A+i(E-A)$ and $C=E+i(E-A)$. The field `contacts` records the one on the boundary at each end. A switch `CD` has weight $+1$, a switch `DC` has weight $-1$ and the other intervals have weight zero.

Each order gives two `half_weights`. The first puts the initial face of the **first listed order** in the first clock. The second uses the reversed clock assignment. The choices at antipodal normal directions are independent, so separate minima and maxima over orders add to the extrema of the complete signed winding. For the size estimate the checker takes the smallest circular time separation over all orders, capped at a quarter lap. On a move its minimum occurs at a face endpoint. The continuous minimization for the spatial bound uses [sectors.py](sectors.py).

## Examples

The supplied polygon has two gaps on the same face from vertex 1 to vertex 6, separated by the supporting edge from 3 to 4. Both intervals switch from $C$ to $D$. Their combined winding is 2, giving squared side at least $169/1010$. A separate exact witness has squared side $160/17$.

The input below has two parallel faces. The contributions for the two orders differ by one when the first clock moves along the bottom face.

```json
{"polygon":[[0,0],[1,0],[10,7],[4,3],[1,7],[-10,7]]}
```

In this case the first side must join the arc from 0 to 1 to the arc from 2 to 5. The local squared lower bound is 18. A witness has squared side $95305/3721$.
