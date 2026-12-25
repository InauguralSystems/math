# One side degree from two rectangular boundaries

Status: Proof draft A115 / L138

[Proof](notes/sideflux.md) · [L138](../../../lemmas/analysis/L138-sideflux.md) · [Example](examples/sideflux.json)

Run from the lab directory.

```sh
python3 sideflux.py examples/sideflux.json --details --faces
python3 sideflux.py - < examples/sideflux.json
python3 -m unittest -v test_sideflux
```

The area check uses one fixed slider time and one gate in A115 (6). It leaves the full partition in (3) and any global parity inference to the mathematical argument.

## Signed contact comparison

With `--faces` the checker also runs a separate test on **all times**, using the [A111 incidence solver](SIGHT.md) at the central observer. It keeps the sign of the four-by-four Jacobian of $(p(z)-K,W_t-O)$ in $(x,y,z,t)$ for $K=R,H$. Expansion along the first two rows uses only the column pairs $(1,3),(2,3)$. The two signed tables must agree for each angle tuple by A115 §1. This option needs the regularity checks of A111 on both faces. A singular incidence is inconclusive.

In the example each table gives $+1$ for $(0,0,0,-1)$ and zero for $(0,0,0,0)$. The single gated degree happens to agree with the first entry. Changing the slider to $1/2$ empties the gate while leaving both contact tables unchanged.

## Input and result

Give a simple counterclockwise `polygon`, a point `observer` $O$, a slider `t` strictly between zero and one, and `band` as two increasing endpoints strictly between zero and one. All inputs are rational. Fractions such as `"2/3"` can be given as strings. Both `box` and `gate` give the lower left and upper right corners of axis-aligned rectangles.

* The closed observer box $B$ must lie strictly inside the polygon, with $O$ strictly inside $B$.
* The gate $G$ selects $X$ in its interior. Its four supporting lines must avoid the polygon vertices.
* For each polygon edge pair the checker clips the square of local edge parameters by $W_t\in\overline B$ and $X\in\overline G$. It rejects nonempty cells with singular $W_t$, any edge endpoint, or any $X$ on the gate boundary. Shrinking the box can help with a regular observer.

For boundary points $X,Y$ the three computed points are
$$
 W_t=X+it(Y-X),\qquad R=X+i(Y-X),\qquad H=Y+i(Y-X).
$$
Each retained cell maps bijectively onto $B$ up to its boundary, because the map is affine and none of the original edge or gate constraints is active. The checker verifies the signed projected area on each cell and solves $W_t=O$ exactly. The sum of the Jacobian signs is `degree`. Polygon times count edges from zero with a linear fraction on each.

## Independent flux

For each edge pair of $\partial B\times\partial G$, with positions $P,X$ and counterclockwise edge vectors $u,v$, the checker clips the unit parameter square to the conditions
$$
 X\in\Omega,\quad Y=X+i(X-P)/t\in\Omega .
$$
It sums the resulting areas over pairs of triangles of the original polygon. Gate lines avoid vertices, so the one-dimensional motion of $X$ cannot follow a triangulation edge. The affine map to $Y$ has Jacobian $k/t^2$ for
$$
 k=t\,u\cdot v-\det(u,v).
$$
This is the kernel $n_B^T(tI+J)n_G$ multiplied by the two edge lengths. It is nonzero on rectangular edge pairs. Consequently boundary tests and triangulation seams have zero parameter area.

With `--details` each of the 16 terms records the edge indices (bottom first, then counterclockwise), kernel $k$, product of lengths, occupied fraction and signed contribution. Their sum `flux` must equal `degree` times `area` of $B$. For nonzero degree, `interior_product_length` measures the pairs with both inverse points inside and kernel of the degree's sign. The exterior field measures those with at least one inverse point strictly outside and the opposite sign. Each is at least the absolute flux since the unweighted kernel integrates to zero and the unit-normal kernel has absolute value at most one for axis-aligned edges.

## Strict mixed roots

The location codes $-1,0,1$ mean exterior, boundary and interior. A mixed hit has $R$ strictly exterior and $H$ strictly interior. At each such hit the checker gives the squared distances of $H,R$ to the trace and the balance
$$
 q=\frac{d_H}{d_H+d_R}.
$$
An irrational value uses one radical. The open band comparison is exact since $q>a$ is equivalent to $(1-a)^2d_H^2>a^2 d_R^2$. A band endpoint is excluded. The degree and flux include the **whole gate**, even if a hit misses the band.

The four labels are the angle defects $e_R(X,Y),e_R(Y,H),e_X(Y,H),e_X(Y,O)$ of [A111](notes/sight.md). They use winding of paths in the closed polygon with straight returns. For an interior target the last segment begins at the first boundary encounter from that target toward the starting point. The boundary part avoids the pole at $X$ when necessary. Each pair of zero labels passes its test.

`box_certified` gives a sufficient check of the same strict sides and open band over the entire cell. For each trace segment, let $p$ be its closest point to a central hit $z$ and set $n=z-p$. The distance at any image vertex $w$ is bounded below by the positive part of $n\cdot(w-p)/|n|$. Its minimum over the vertices bounds the whole image from below by linearity. The maximum squared distance to the segment over the vertices gives an upper bound by convexity. Taking minima over segments and using monotonicity of $q$ in its two distances gives the certificate. When it succeeds, the angle labels persist by continuity. A failed bound is inconclusive for the rest of the box. The output `localized` requires at least one root and a box certificate at every gated root.

## Controls

The example reuses the polygon and observer $(3,1)$ of [sight.json](examples/sight.json). At $t=2/3$ there is one gated root with times $(129/17,24/17)$, balance $4/7$, labels $(0,0,0,-1)$ and sign $+1$. The whole box passes the band $(1/2,2/3)$. Its area and flux both equal $1/10000$.

* Change the gate to `[["3/2","-3/2"],["5/2","-1/2"]]` and the band to `["1/10","19/20"]` for degree $-1$ and flux $-1/10000$.
* The gate `[[-5,-10],[15,15]]` contains the entire trace. Its 14 roots cancel, so degree and flux both vanish.
* Keeping the original gate and changing the band to `["1/2","4/7"]` excludes the central root by equality. The area comparison still holds.
