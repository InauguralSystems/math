# Right triangles and suffix winding at a fixed gap

Status: Proof draft

[A54](notes/suffix.md) · [L77](../../../lemmas/topology/L77-suffix.md)

[The checker](suffix.py) solves for all ordered right-triangle contacts on one polygon at a specified clock gap. It computes their local degrees and the winding of the remaining subarc about the missing square corner. The optional [square search](SEARCH.md) provides a separate parity check.

~~~sh
python3 -B suffix.py examples/suffix.json
python3 -B suffix.py --squares - < examples/suffix.json
python3 -B -m unittest -v test_suffix
~~~

## Input and example

Use a JSON object with a simple counterclockwise `polygon` and a `gap` $0<h<1$. The optional `status` must be `Proof draft`. Coordinates and the gap may be integers, decimals or quoted fractions. Closure is automatic. One repeated copy of the first vertex at the end is allowed.

Each of the $n$ edges takes $1/n$ of a lap, regardless of length. Collinear subdivisions affect this clock. For the resulting periodic parametrization $p$, the prescribed gap runs from $a=p(s)$ to $d=p(s+h)$. The other vertices of the counterclockwise square are

$$
 b=a-i(d-a),\qquad c=d-i(d-a).
$$

A **contact** requires $p(t)=b$ with $s<t<s+h$. The suffix runs from $t$ to $s+h$ in positive time. Write $k$ for its winding number about $c$ after closing it by the segment $d\to b$.

The [example](examples/suffix.json) is an obtuse triangle with four extra marked vertices near the apex. At $h=3/7$ it has six contacts.

| Suffix winding $k$ | Contacts | Sum of signed degrees | Degree modulo two |
| --- | ---: | ---: | ---: |
| 0 | 5 | 1 | 1 |
| 1 | 1 | $-1$ | 1 |

The resulting mixed degree is $-1$, so `D_mod2` is 1. The independent search gives one square of side 16, with corners $(\pm8,0)$ and $(\pm8,16)$. Exactly one cyclic labeling has forward span below $3/7$. Its span is $7/17$. At $h=7/17$ the degree is undefined because of that square. At $h=2/5$ the degree is zero.

## Exact contact components

All coordinates of $a,b,c,d$ are affine in $s$ between successive times when $s$ or $s+h$ reaches a vertex. On each such interval, and for each possible edge containing $p(t)$, solve $p(t)=b(s)$ with the time constraints. The determinant with the edge direction gives one affine equation in $s$. If it vanishes identically, intersect the interval with the linear inequalities for membership in the edge and $s\le t\le s+h$. Equality at either time bound is impossible because $a,b,d$ are distinct.

The polygon is simple and $h<1$, so there is at most one $t$ for each $s$. The solution components are points or piecewise linear graphs. Each `time_pairs` list gives the successive $(s,t)$ knots of a whole component, with linear interpolation between knots. Times are measured in laps and may exceed 1 when the arc crosses the parameter origin. The `sample` coordinates refer to the first knot. Vertices, parallel edges and even a component covering the whole parameter circle are permitted.

On each graph piece the checker solves a second affine problem for $p(v)=c(s)$ with $t\le v\le s+h$. This detects a square even if it occurs only inside that piece. Any hit gives a `boundary_square` with lifted times and positions in $a,b,c,d$ order. Without a hit, $k$ is constant on the entire component. The closing chord cannot hit $c$. [The winding routine](endpoint.py) computes $k$ at one point by signed ray crossings.

## Degree without a transversality assumption

In each gap between successive contact components, choose a start time $s$ and compute

$$
 w(s)=\operatorname{wind}\big(p|_{[s,s+h]}+[d,a],\,b(s)\big).
$$

For a component, subtract the preceding value from the following one. This gives its **signed local degree** $m$ in the oriented variables $(s,u)$, where $t=s+uh$. Indeed write the normalized arc as

$$
 \alpha_s(u)=\frac{p(s+uh)-a}{d-a}.
$$

On the isolating rectangle in $(s,u)$ the top and bottom edges of $\alpha_s(u)+i$ are constant. The two remaining sides trace the normalized arcs with opposite signs. Their added closing segments cancel. The boundary winding is therefore precisely the stated difference. The total degree is zero, also for a contact component covering the entire circle, since the two boundary values on the full cylinder are constant. This approach handles a tangency of local degree zero as well as a transverse contact of degree $\pm1$.

Group the signed degrees by $k$ to get $m_k$. When no boundary square is present, the output gives

$$
 \mathtt{mixed\_degree}=\sum_k k\,m_k,\qquad
 D(h)\equiv\sum_k k\,m_k\pmod 2.
$$

For the integer sign convention take variables $(s,u,v,\lambda)$ with $u<v<1$ and $0<\lambda<R$ in the mixed equations of A54, where $v$ here is a **fraction of the gap**. The second residual is $\alpha_s(v)-(1-i-i\lambda)$. Its boundary at $\lambda=0$ traverses the suffix in the forward direction. The other three sides close it with degree $k$ for the full boundary, by the return homotopy of A54. Thus an isolated base component contributes $km$, including its sign.

## Optional comparison and limits

For `--squares` the program runs [search.py](search.py) on the original polygon. The positive geometric order is `X,W,Y,Z`. It keeps squares whose vertices also occur in that order on the polygon and counts each cyclic choice of first vertex for which the forward span from first to last is strictly below $h$. The `square` field is the zero-based index in the search result. At $h<1/2$ at most one labeling of a given square contributes. For larger gaps several can contribute.

This count has parity $D(h)$ when the comparison is verified. At a sufficiently small gap a forward arc is made of at most two straight pieces. If $b$ lies on the second, the suffix is straight. If it lies on the first, in normalized coordinates the bend lies on the ray from 0 through $-i$. The suffix and its closure then meet the line $x=1$ only at the endpoint 1. In either case $k=0$. Varying the gap up to $h$ gives the boundary-degree formula of A54. Every counted labeling in a finite search with all vertices interior to their respective edges is transverse, since an isolated solution of an affine system in an open box has full rank. The change in parity is the number of these labelings modulo two.

The optional comparison reports `inconclusive` for a continuous square family, a counted square at a polygon vertex or a square at the prescribed gap. These diagnostics affect only the comparison unless the mixed degree itself is undefined. The main contact calculation considers a quadratic number of edge pairs. The independent search can examine a fourth power of the number of edges.

* Exit 0 means `computed`, including when $D(h)=0$.
* Exit 1 means `square_at_gap`. A fourth corner lies on its suffix. The affected winding and the mixed degree are undefined.
* Exit 2 indicates invalid input or a file error. Rational results are strings.

The [tests](test_suffix.py) include comparison of the signed degrees with exact Jacobian signs, the two sides of a span threshold, nonisolated contacts and a square strictly inside a contact family. An odd degree at one gap provides no evidence of a square-free polygon. The spanning-family conclusion of A54 has a separate hypothesis excluding squares on the entire curve.
