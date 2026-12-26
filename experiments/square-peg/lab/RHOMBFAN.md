# A157 · Comparing two rhombi and five right trapezoid tests

Status: Proof draft

Run `python3 rhombfan.py examples/rhombfan.json --details` and `python3 -m unittest test_rhombfan` in this directory. The checker uses the standard library. Supply a positive Jordan polygon and a nonempty array `gaps` in edge units, as integers or quoted rational numbers.

For each fixed gap compare the signed square prediction in [A152](FOURGOOD.md) with the seven paths in [A157 §5](notes/rhombfan.md). The two oriented rhombus paths use the complex multiplier
$$
                 \frac{\pm2t-i(1-t^2)}{1+t^2},\qquad 0<t<1 .
$$
The positive sign moves toward an acute angle at $V$. For a right trapezoid with increments in ratio $a:b$ use $1+at/(1-t)$ and $1+bt/(1-t)$ as the parallel length factors.

## Elimination and signs

Partition the base clock at vertices of either moving endpoint. On each piece use its increasing unit parameter $x$. In each possible cyclic four-edge cell, multiply the two inward line equations by the common positive denominator. They become
$$
                 A(t)x+B(t)=0,\qquad C(t)x+D(t)=0 .
$$
The determinant $H=AD-CB$ has degree at most four. Isolate its open-interval roots using [A153](OBSERVERBASE.md). Recover $x$ from either nonconstant equation and check all four clocks, their cyclic order and the good tests by exact signs at that root. The good tests check that each consecutive arc closed by its chord has zero winding at each remaining vertex.

At a zero, substituting $B=-Ax$ and $D=-Cx$ in $H'$ gives the Jacobian determinant in $(x,t)$. The sign recorded is $-\operatorname{sgn}(H')$. Details include polynomial coefficients in increasing order and a rational isolating interval or singleton. The rectangle column also has an independent regression check using the quadratic elimination of [A151](SIDEFAN.md).

The checker can reject dependent cells conservatively. It excludes selected squares at the cut, vertex hits and multiple selected roots. It checks signed counts on polygons and does not infer connectedness numerically.
