# Which square directions occur on a convex polygon?

Status: Proof draft

[A34](notes/directions.md) · [L57](../../../lemmas/analysis/L57-directions.md)

This checker computes the complete set of directions of nondegenerate squares with all four vertices on the boundary of a convex polygon. An omitted direction triggers A34's criterion. In that case any continuous path sufficiently close to the boundary and having lifted angle oscillation at least $4\pi$ about a chosen interior point contains a square. The tool checks a single polygon. It provides no numerical neighborhood size or assertion about an unsampled path or family of bodies.

~~~sh
python3 -B directions.py examples/directions.json
python3 -B directions.py - < examples/directions.json
python3 -B -m unittest -v test_directions
~~~

## Input and outputs

Supply one vertex list under `polygon` or `xy`, with integer, decimal or quoted fractional coordinates. Give the convex boundary in either traversal order, with an optional closing copy of the first vertex. The [width checker](WIDTH.md) validates the polygon and puts it in counterclockwise order starting at its lexicographically least vertex. Collinear subdivisions are allowed.

A direction means a ray from the center through a corner. Rotating by a quarter turn gives another ray of the same square. The program encodes a ray in the closed first quadrant by
$$
 t=\frac{v}{u+v},\qquad (u,v)\ne(0,0),\qquad u,v\ge0.
$$
Equivalently its direction is parallel to $(1-t,t)$. Thus $t=1/2$ is the diagonal of an axis-aligned square and $t=0,1$ represent the same direction. Rational outputs are strings.

| Exit | Meaning |
| --- | --- |
| 0 | `verified` is true. The polygon misses a direction and the open arc criterion applies. |
| 1 | `all_directions` is true. Every direction occurs and this criterion gives no conclusion about nearby paths. |
| 2 | Invalid input, failed convex polygon validation or file error. |

The `covered` array is the union of all realized parameters, given as closed intervals in increasing order. An isolated direction appears as a pair of equal endpoints. If any direction is missing, `missing` gives an open interval in the complement, its midpoint `t`, and a representative vector `diagonal`. Otherwise `missing` is null.

Each entry of `cover` supplies two endpoint squares realizing a whole interval of directions. A witness has a `center` and a `diagonal`, the actual vector from the center to the first corner. Apply repeated positive quarter turns to that vector for the three remaining corners. The `edges` list identifies a supporting edge for each of these four corners at both endpoints, numbered from zero on the normalized output polygon. The witnesses may use the same edge for several corners.

## Computation

Let $c=(x,y)$, $d=(u,v)$, and let $J$ denote a positive quarter turn. An edge starting at $p$ with outward normal $n$ imposes four linear inequalities,
$$
 n\cdot c + (J^{-j}n)\cdot d \le n\cdot p,\qquad j=0,1,2,3.
$$
Together with $u,v\ge0$ these inequalities define a compact polytope in four coordinates. Boundedness follows from boundedness of the four points $c+J^j d$, since opposite vertices determine both $c$ and $d$.

Choose one supporting edge for each of the four vertices and impose equality there. For corner $j$ to touch an edge, $(J^{-j}n)\cdot d$ must be maximal among the four projections for that edge. After replacing $d$ by $(1-t,t)$, these comparisons are affine in $t$. Intersect their closed intervals, keeping all ties, and skip assignments with empty intersection. The `counts` field reports all possible assignments, systems retained, singular systems, and feasible assignments with a positive-size square.

For each retained system, clear denominators and use [integer elimination](search.py). If the independent equality rank is $r<4$, enumerate all choices of $4-r$ additional active inequalities. At every vertex of the feasible face some such choice gives full rank. Check each resulting point against all original inequalities. This includes tangencies and families of solutions. Discard points with $u=v=0$.

For a convex combination of feasible vertices with coefficients $a_i$, the resulting $t$ is the average of the individual parameters weighted by $a_i(u_i+v_i)$, provided the total weight is positive. Zero-size points contribute no weight. The possible parameters therefore have minimum and maximum attained at retained vertices. Interpolating between the two extremizing squares realizes every intermediate parameter, since each corner stays on its assigned edge. Merge the closed intervals from all assignments to obtain the complete set. This exhaustive method is intended for modest polygon sizes.

## Example and controls

The [sample](examples/directions.json) clips one corner of a square.

~~~json
{
  "polygon": [[0,0],[4,0],[4,3],[3,4],[0,4]]
}
~~~

The checker keeps 28 of 625 assignments and obtains
$$
 [0,1/3]\cup\{1/2\}\cup[2/3,1].
$$
The reported missing direction is $(7/12,5/12)$, corresponding to $t=5/12$. The isolated direction $t=1/2$ is realized by a square of side $7/2$ centered at $(7/4,7/4)$.

A square polygon realizes every direction. An axis-aligned nonsquare rectangle realizes only $t=1/2$ even though it has infinitely many inscribed squares. The [tests](test_directions.py) also compare with [direct segment search](SEARCH.md), check the reported endpoint squares and repeat small cases without the direction pruning.

## Sharp aspect check

The field **aspect_squared** is the squared Euclidean diameter divided by the squared minimum width. By A34 §7 a value above 2 forces a missing direction. The test suite includes a square at equality and an asymmetric octagon with ratio squared $477/392$ realizing every direction. This octagon alternates the four vertices of a diamond centered at zero with those of a square centered at $(1/2,0)$. Linear interpolation of corresponding vertices gives inscribed squares between the two directions. The exact checker covers the entire direction interval independently.
