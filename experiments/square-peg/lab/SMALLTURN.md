# Signed triangle contacts at a fixed side length

Status: Proof draft A118 / L141

[Proof](notes/smallturn.md) · [L141](../../../lemmas/topology/L141-smallturn.md) · [Example](examples/smallturn.json)

Run from the lab directory.

```sh
python3 smallturn.py examples/smallturn.json --details --from-length 1/10
python3 smallturn.py - < examples/smallturn.json
python3 -m unittest -v test_smallturn
```

Supply a simple counterclockwise `polygon` and a positive side `length` with rational data. Optionally add an interior `observer` for the finite-scale comparison.

## Local calculation without a marked point

From $R$ walk toward $X$ to the first boundary hit $L$. Close the shorter clock arc $X$ to $L$ by its straight return. Compute its winding at $Y,H$ from the interior by a short normal step as in A117. The difference of the two windings must be $j-c$. The first winding is `short` and the aggregate fields are `short_groups` and `short_weighted`. An exact half-lap tie gives `short_ambiguous` instead. The local rule agrees with A118 §1 for all sufficiently small lengths. A finite sample alone does not establish that the curve has reached this range.

With an observer the tool also computes the radial reading below. If the length is less than twice the observer clearance and the radial sum is even, `side_squared_lower_bound` reports the bound of A118 (5) squared. The optional `--from-length` compares the signed tables at two lengths by independently enumerating all squares between them, as in §5. Both endpoints must be regular and the larger length must be below twice the clearance. A continuous family, a singular square or a vertex hit in the band is unsupported.

## Counts and orientations

For every triple of polygon edges solve
$$
 Y=X+z,\qquad H=Y+iz,\qquad |z|=\ell .
$$
All three of $X,Y,H$ must be boundary points. The first two relations reduce to affine constraints in the three local edge clocks. Intersect the resulting line with the unit cube and solve the quadratic in the remaining parameter using [the A111 arithmetic](SIGHT.md). Each retained hit is evaluated exactly using rational numbers or a single quadratic extension. Keep only hits with $R=X+iz$ in the strict exterior.

Write $\delta$ for signed distance positive inside. The sign is the orientation of
$$
 (-\delta(X),\delta(Y),\delta(H))
 \quad\text{in coordinates}\quad (X_1,X_2,\theta),\qquad z=\ell e^{i\theta}.
$$
For inward normals $a,b,c$ obtained by positive quarter-turn of the respective edge vectors, the determinant up to a positive factor is
$$
 (b\cdot iz)\det(a,c) - (c\cdot(iz-z))\det(a,b).
$$
The clocks in `--details` count edges from zero with a linear fraction on each.

The two defects $j=e_R(Y,H)$ and $c=e_X(Y,H)$ are windings of paths from $Y$ to $H$ closed by their straight returns. Use the forward boundary arc at pole $R$, and the boundary arc avoiding the pole at $X$.

For $N$ take a path from $O$ to $Y$ in the closed disk avoiding $X$. Start with a segment to the first boundary encounter along a ray missing $X$, then take the boundary arc avoiding $X$. Count signed crossings with the segment $X\to R$ using $\operatorname{sign}\det(\text{path direction},R-X)$. At vertices use the half-open convention on the two sides of the supporting line. In particular a run along the segment between crossings has the same total as a small transverse perturbation. The segment endpoints are off the path, and the path endpoints are off the segment. Any other such path gives the same count by homotopy in the closed disk punctured at $X$.

The table `groups` lists the number and signed sum for every attained $(N,j,c)$. The field `weighted` is $\sum N\,\mathrm{sign}$ over all hits.

## Example and scope

The [A111 polygon and observer](examples/sight.json) have clearance $4/5$. With $\ell=1/2$ there are 16 exterior hits. The 15 hits with $(N,j,c)=(0,0,0)$ have signed sum $+1$, while the single hit with $(1,0,0)$ has sign $-1$. The signed total vanishes and the weighted total is $-1$. At $\ell=1/10$ the six exterior hits give weighted total zero, hence a squared side bound $1/100$. There is one inscribed square between these two lengths. Its four labellings give the change $-1$ at $(0,0,0)$ and $+1$ at $(1,0,0)$, with the lower table taken first. The short-arc sum at length $1/2$ is $-2$, illustrating why the two readings must be distinguished.

The checker reports `regular=false` for unsupported dependent equations, a square at the tested length, or an exterior hit at a vertex, with zero determinant or with $O$ on the crossing segment. A dependent system may stop the calculation before the length and exterior tests. The checker makes no global exclusion claim.
