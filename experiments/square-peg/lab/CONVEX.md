# Testing opposite signs with clamped endpoints

**Proof draft** · [A32 §3](notes/convex.md) · [L55](../../../lemmas/analysis/L55-convex.md)

The checker tests a sufficient condition for a nondegenerate square with two adjacent corners on each of two polygonal paths. It permits shared endpoints and centers close to vertical end faces, where the clearance test in [A21](ELLIPTIC.md) may fail. It checks the fixed point argument in A32 §3. Convexity, nesting and Liouville regularity are outside this test.

~~~sh
python3 convex.py examples/convex.json
python3 convex.py - < examples/convex.json
python3 -B -m unittest -v test_convex
~~~

## Input and output

Supply polygonal vertex lists `upper` and `lower`, each with at least two vertices in traversal order, in either direction. The `centers` array gives two strictly increasing horizontal coordinates $c_-<c_+$. Each path must have one endpoint strictly left of both centers and the other strictly right of both. The optional `axis` gives the height of a horizontal line and defaults to 0. The upper path must stay strictly above the line and the lower strictly below, except that endpoints may lie on the line. Folds and vertical edges are allowed. Use integers, decimal numbers or quoted fractions.

| Exit | Meaning |
| --- | --- |
| 0 | `certified` under the proof draft. The two face signs are strictly opposite and the clamp check passes. |
| 1 | `inconclusive`. The `reasons` list reports each failed check. A square may exist. |
| 2 | Invalid input or file error. |

The `faces` array reports the exact minimum and maximum of $W_y$ for each test center, with witnesses. The `pattern` is `+-` if every left value is positive and every right value is negative. The reverse pattern `-+` also passes. The `clamps` object reports how many systems were tested, how many were singular, and the first `violation` if any. If the initial checks fail, `faces` is empty and `clamps` is null.

For an actual square witness on the original paths, use [direct segment search](SEARCH.md) with Q and P2 on the lower path, T and P1 on the upper.

## How the extension works

Choose four independent points $P_{\mu\nu}$ in slot order $++,-+,+-,--$. The first sign specifies right or left, and the second specifies upper or lower. With brackets denoting the four-point average, set
$$
 U=\langle\mu P\rangle,\qquad V=\langle\nu P\rangle,\qquad W=\langle\mu\nu P\rangle.
$$
At a horizontal center $c$ the desired abscissa of a corner is
$$
 x^*_{\mu\nu}=c+\mu V_y-\nu U_y .
$$
The displacement has sign $\mu$ or is zero. Its magnitude is half a difference of upper and lower heights, at most
$$
 D=(\max y_{\rm upper}-\min y_{\rm lower})/2.
$$

Orient both paths from the left endpoint to the right. A time update in A32 §3 can stop at an endpoint when its desired abscissa lies beyond that endpoint, including equality. The checker adds a horizontal edge of length $D$ outward at each end. Every such clamped point can now be placed at its desired abscissa without changing its height. Conversely, collapsing a point on an extension to its endpoint gives precisely the corresponding clamped time. Both directions use that the endpoints strictly straddle the center interval.

At $c_-$ and $c_+$ the checker solves all four equations $x_{\mu\nu}=x^*_{\mu\nu}$ on the extended paths and takes extrema of $W_y$ by [A21's exact cube calculation](ELLIPTIC.md). For the `+-` pattern, update $c$ by adding $W_y$ and projecting to the center interval. For `-+`, subtract it. Together with the four time updates, Brouwer gives a fixed point with $c$ interior and $W_y=0$.

### Excluding clamps at every intermediate center

A zero of $W_y$ at a clamped fixed point could use artificial edges. To exclude it, the checker enumerates segment quadruples using at least one extension, grouped by the first artificial slot. A center must lie within $D$ of the associated endpoint. Segment abscissa ranges must meet the possible desired coordinates. Equality is retained in both tests.

Eliminating $c=\langle x\rangle$ gives four linear equations in local times,
$$
 W_x=0,\qquad U_x-V_y=0,\qquad V_x+U_y=0,\qquad W_y=0.
$$
The checker clears rational denominators and uses [integer elimination and cube vertices](search.py). On each nonempty intersection with the unit cube the possible center coordinates form a closed interval. Its endpoints occur at vertices. If that interval meets $[c_-,c_+]$, interpolation between extremizers supplies a violation even if no vertex has a center in the test interval. This handles singular systems. Passing excludes every clamp at the joint fixed point. Its four true corners then form a square since $W=0$, $V$ is a positive quarter-turn of $U$, and $U_x=V_y>0$ by strict separation in the interiors.

### Reading witnesses

Rational quantities are printed as strings. For a path with $n$ input vertices the segment numbers in every witness refer to the oriented, extended path. Edge 0 runs from the artificial left tip to the left endpoint. Original edges are numbered 1 through $n-1$ in the oriented traversal. Edge $n$ runs from the right endpoint to the artificial right tip. The field `extension` gives $D$. A parameter runs from 0 at the start to 1 at the end of its segment. `clamped_slots` lists the zero-based positions using extensions, including contacts at their junctions with the original path.

## Examples

The [rectangle](examples/convex.json) has vertical caps and shared endpoints. Its exact face ranges are $[1/4,1/2]$ and $[-1/2,-1/4]$. No clamp permits $W_y=0$. The original paths contain a square of side 2 centered at $(1,0)$.

The following negative control shows why both checks matter.

~~~json
{
  "upper": [[0,3],[1,1],[6,7]],
  "lower": [[0,-1],[6,-1]],
  "centers": ["1/2","11/2"]
}
~~~

Here $W_y$ has values $-1/20$ and $27/20$ on the faces. At $c=2/3$ the extensions admit a square with left corners at $(-4/3,3)$ and $(-4/3,-1)$. The checker reports `inconclusive`. The [tests](test_convex.py) also check that direct search finds no square with the prescribed assignment on the original paths.
