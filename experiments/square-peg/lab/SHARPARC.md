# Extracting three points from a specified contact

Status: Proof draft A124 / L147

[Argument](notes/sharparc.md) · [L147](../../../lemmas/geometry/L147-sharparc.md) · [Two examples](examples/sharparc.json)

Run in the lab directory.

```sh
python3 sharparc.py examples/sharparc.json --case trapezoid
python3 sharparc.py examples/sharparc.json --case sweep
python3 -m unittest -v test_sharparc
python3 review.py --graphends graphends.pdf
```

The checker takes a specified three-corner contact. It works on the closed polygon even when the polygon contains other squares. It makes no prediction about the presence of all contacts or the absence of squares.

## Input

Pass one object directly or select an object by key with `--case`. Use rational numbers for the coordinates and times.

* `polygon` gives a simple counterclockwise polygon. The clock takes one unit per edge.
* `abc` gives three clock times for consecutive corners in positive square order. The fourth corner must be strictly exterior. The tool finds the first hit $X$ going from $D$ to $C$.
* `start` is the beginning of the clock lap used for the order test, default zero. The interval runs from the first to the last of $A,B,C,X$ in this lap.
* `observer` is strictly interior. Every displacement from it to the interval and to $D$ must have positive dot product with `axis`. This implements the semicircle assumption of A124 §1.
* `factor_squared` gives $k^2$ in $(2,9/4]$, default $9/4$.

## Exact calculation

The [exterior lift](MIXEDPAIR.md) checks the two odd defects. For each chronological endpoint in the two triangles, close the other two points' intervening arc by its chord. A nonzero winding about the endpoint detects a nonprincipal change of angle. In this case the tool finds a point on the ray opposite the first direction and uses the corresponding case of A124 §3. If all four windings vanish, the code checks the trapezoid order.

For a moving middle point the target maximum leg is attained on one of two circles. Solve the edge quadratics and check the other leg too. To keep the centers rational the tool may adjust an endpoint into an open interval by rational bisection. In the last turn case of §3 choose a base $b$ strictly between $s/k$ and $s/\sqrt2$ on the arc back from $P$ toward $Y$. Choose the target maximum as the smaller of $kb$ and the maximum reached at $Y$. It lies in $[s,kb]$ and exceeds $\sqrt2 b$. This gives the same bounds as (1). The resulting coordinates are rational or real quadratic numbers.

## Controls

Both examples have $s=100$ and $X=(25,100)$. The returned points use positive chronological order. The output includes $M^2$, $b^2$ and $M^2/b^2$, all computed directly from the triple.

| Example | Exterior defects | Endpoint winding when selected | Squared ratio at default $k$ |
|---|---|---|---|
| Trapezoid | $(-1,-1)$ | None | $8192/3809$ |
| Turn | $(-3,1)$ | $-2$ at $A$ on $BC$ | $160000/73817$ |

The tests also cover all three positions of the opposite-ray hit relative to the size thresholds, moving the clock seam, orientation-preserving similarity and factors with squared value down to $2+10^{-9}$.
