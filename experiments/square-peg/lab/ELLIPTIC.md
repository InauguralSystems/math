# Testing opposite signs on two polygonal paths

**Proof draft** · [A21 §1](notes/elliptic.md) · [L44](../../../lemmas/geometry/L44-elliptic.md)

The checker tests a sufficient condition for a square with two adjacent vertices on each of two paths. It uses four independent times on the paths and a fifth variable for the horizontal center coordinate. Only two center values need to be tested. The paths may fold back even where the candidate vertices lie. No ellipse fitting or graph assumption is needed.

~~~sh
python3 elliptic.py examples/elliptic.json
python3 elliptic.py - < examples/elliptic.json
python3 -B -m unittest -v test_elliptic
~~~

## Input

Use `upper` and `lower` for the vertex lists of two polygonal paths and `centers` for two increasing horizontal test coordinates $c_-<c_+$. Supply each path in traversal order, in either direction. Use integers, decimal numbers or quoted fractions. Each path needs at least two vertices. The horizontal extents can differ.

Over the full paths let
$$
 d=\frac{\min y_{\rm upper}-\max y_{\rm lower}}2,\qquad
 D=\frac{\max y_{\rm upper}-\min y_{\rm lower}}2.
$$
The checker requires $d>0$. Each path must have one endpoint strictly left of $c_- - D$ and the other strictly right of $c_+ + D$. These bounds are invariant under vertical translation.

## Reading the result

| Exit | Meaning |
| --- | --- |
| 0 | `certified` under the proof draft. Every solution at one face has the opposite strict sign from every solution at the other. |
| 1 | `inconclusive`. Inspect `reasons` for a failed separation, clearance or sign check. |
| 2 | Invalid input or file error. |

The `half_gap` field gives $[d,D]$. The `faces` array is empty if the preliminary checks fail. Otherwise each face reports the exact minimum and maximum of $W_y$ and one witness for each extreme. Rational values are printed as strings. Segment indices start at zero in the supplied traversal order. Each corresponding parameter is a fraction along that segment, from zero at its start to one at its end. The four `slots` are `++`, `-+`, `+-`, `--`. The first sign specifies right or left of the center. The second specifies the upper or lower path.

A `pattern` of `+-` means the minimum on the left is positive and the maximum on the right is negative. The reverse pattern `-+` also passes. If a range contains zero or both ranges have the same sign, the test leaves existence undecided. The reported extremizers solve the four horizontal equations at fixed centers. For an actual square witness use [the direct segment search](SEARCH.md) with `Q` and `P2` on the lower path, `T` and `P1` on the upper.

## Exact computation

Write $P_{\mu\nu}=(x_{\mu\nu},y_{\mu\nu})$ for the selected points, with signs $\mu,\nu\in\{-1,1\}$. Angle brackets denote the average over the four slots. Define
$$
 U_y=\langle\mu y\rangle,\qquad V_y=\langle\nu y\rangle,\qquad
 W_y=\langle\mu\nu y\rangle .
$$
At each fixed center $c$ solve all four equations simultaneously,
$$
 x_{\mu\nu}-c=\mu V_y-\nu U_y.
$$
The right sides are signed half-differences of upper and lower heights. Thus the right slots must meet $[c+d,c+D]$, and the left slots $[c-D,c-d]$. The checker keeps endpoint contacts with these closed intervals. Every surviving quadruple of segments gives four linear equations in the local times in $[0,1]^4$.

The checker clears denominators and uses integer elimination from [search.py](search.py). If the system is singular, its feasible set can have positive dimension. All extrema of the linear functional $W_y$ are attained at vertices of this intersection with the unit cube. For rank $k$, the checker tries all ways to fix $4-k$ times at 0 or 1, keeps full-rank feasible solutions and removes repeated vertices within each quadruple. `counts` reports total quadruples, exclusions by horizontal range, systems solved, singular systems, feasible systems and vertices examined.

A21 uses the two face signs to produce an interior solution with $W_y=0$. Its four points form a nondegenerate square. The [A19 passage test](PASSAGES.md) uses three slabs and graph conditions in the end windows instead.

## Examples

In the [folded example](examples/elliptic.json) the left test retains 4 of 144 quadruples. Three are feasible, including one using the upper path's leftward edge. The exact ranges are
$$
 W_y(5)\in[75/1336,121/1604],\qquad W_y(15)=-25/401.
$$
The pattern is `+-`. The [tests](test_elliptic.py) independently locate a square with center abscissa $1345/136$ and side length $195/68$ using the segment search.

The following input gives the reverse pattern `-+`. Its respective values are $-15/101$ and $15/101$, and the direct search finds a square centered at horizontal coordinate 10.

~~~json
{
  "lower": [[0,-1],[20,-1]],
  "upper": [[0,3],[10,1],[20,3]],
  "centers": [5,15]
}
~~~
