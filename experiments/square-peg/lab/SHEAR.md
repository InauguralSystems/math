# The quarter-turn map above a graph

Status: Proof draft · [A92](notes/shear.md) · [L115](../../../lemmas/geometry/L115-shear.md)

Given a polygonal graph $y=f(x)$ and a point $Q$ above it, find two graph points $P,D$ such that $P,Q,C,D$ form a square in counterclockwise order. The output $C=T(Q)$ lies to the left of $Q$. The same formulas define a map on the entire plane, fixing the graph pointwise. The tool tests that map and its directional estimates. The closed curve and second mark needed for the square peg result are separate hypotheses.

```sh
python3 shear.py examples/shear.json
python3 shear.py - < examples/shear.json
python3 -m unittest test_shear
```

## Inputs and outputs

Use a `graph` array of points in strictly increasing horizontal order. Join successive points by segments and extend constantly past both ends. The optional `forward` and `inverse` arrays supply $Q$ points and $C$ points, respectively. Use integers, decimals or rational strings. All calculations are rational.

For each query the checker returns the four vertices, whether the input is above the graph and the horizontal displacement $Q_x-C_x$. On the graph the four points coincide. The example takes $Q=(61/20,21/20)$ to $C=(41/20,11/10)$, a horizontal drop of one. The inverse query reconstructs the same square.

## Exact inversion and areas

Put $P=(x,f(x))$ and $D=(X,f(X))$. The two maps from $(x,X)$ are
$$
 Q=(x+f(X)-f(x), f(x)+x-X),\qquad C=(X+f(X)-f(x), f(X)+x-X).
$$
On each product of two graph pieces these are affine. Solve the two linear equations and retain solutions in their pieces. Duplicate solutions at breakpoints are merged. A solution must be unique. The calculation checks both Jacobians on every cell including the two constant extensions. With slopes $a,b$ at $x,X$ the common determinant is $-(1-a+b+ab)$.

The values `area_Q` and `area_C` integrate the absolute determinants over the finite parameter square from the first to the last input abscissa. Their common value equals the squared distance between the two end vertices of the graph. Indeed the integrals of $a$ and $b$ cancel and the integral of $ab$ is the squared height change. The sample gives $1601/64$ in both coordinates.

## Directional check

For $L$ the greatest absolute slope, require $J_0=1-2L-L^2>0$. This is equivalent to $L<\sqrt2-1$. On the inverse map take a change of $C$ equal to $(e,1)$ in units of its positive vertical change, with $|e|\le L$. The checker solves the second linear system and applies the first, testing all eight corners of the box $|a|,|b|,|e|\le L$. These two slopes represent divided differences even when an increment spans more than one segment.

After multiplying the two output coordinates by $1-a+b+ab$, each becomes affine in each variable separately. Positivity at the eight corners therefore implies positivity everywhere in the box. A proposed lower bound for the ratio is checked in the same way by subtracting that multiple of the first coordinate from the second. The exact minimum slope is $(1-L)/(1+L)$ and its margin over $L$ is $J_0/(1+L)$. The checker also reports the midpoint of this interval, suitable for the last comparison in A92.

For the sample, $L=1/20$, the absolute determinant bound is $359/400$ and the inverse slope is at least $19/21$. The output records one choice of the three slopes attaining the minimum on the full box. That choice need not occur on the particular graph.
