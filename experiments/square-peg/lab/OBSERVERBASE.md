# A153 · Direct counts for an observer and an area

Status: Proof draft

Run `python3 observerbase.py examples/observerbase.json --details` in this directory. Use `python3 -m unittest test_observerbase` for the regression tests. Only the standard library is required.

Supply a positive simple polygon, an array `observers` of strictly interior points and an optional array `areas` as in [A152](FOURGOOD.md). Use integers or quoted rational numbers. The clock assigns one unit to each edge. The program compares two direct rectangle computations with separate predictions from the rational square enumeration in `fourgood.py`. See [A153](notes/observerbase.md) for the degree conventions.

## Four edges and one real root

Use the cyclic order $V,S,Q,R$. The base endpoints cannot occupy a common open edge at an observer hit. At an area hit the short clock span would then put all four points on that edge. No three corners are collinear. The code allows adjacent vertices to occupy one edge.

Let $b=1/(1+t)$ be the reciprocal aspect ratio in $(0,1)$. Multiply the two inward line equations for $S,Q$ by $b$. Their coefficients in the two local base clocks are affine in $b$. Write $D$ for the determinant and $v=DV,r=DR$ for the Cramer numerators. The remaining polynomial $H$ is one of
$$
 \det(v-DO,r-DO),\qquad |r-v|^2-bAD^2 .
$$
They have degree at most four and five respectively. For an observer the two vectors must have negative dot product. For an area the span must be below half a lap. Check the four edge intervals, cyclic order and eight windings of successive arcs closed by straight returns around the remaining corners. These windings vanish precisely for the four good tests in positive cyclic order, since the adjacent principal changes at each pole add within the rectangle angle.

For an observer the sign is $\operatorname{sgn}(DH')$. Eliminating the two base clocks leaves a determinant $-H'/D^2$ in $(b,u)$ for the planar output. Indeed its second column is $V-R$, and at a hit $R-O=-u(V-R)$, $V-O=(1-u)(V-R)$. Reversing $b$ to the increasing extension variable cancels the minus. For area use the three outputs ending in $|w|^2-bA$. Eliminating $b$ first gives derivative $-A$ at fixed clocks. Thus the area sign is $-\operatorname{sgn}(DH')$.

## Exactness and limits

`rootcuts.py` square-frees the polynomial, removes endpoint roots, isolates distinct open-interval roots by Sturm variation and tests auxiliary signs by rational interval bounds, gcd and refinement. Details give coefficients in increasing order and an isolating interval or an exact rational singleton. No rounding enters the decisions.

The program rejects irregular inputs, including possible consistent singular base systems, identically zero equations, selected multiple roots, vertex hits and observers on selected square edges. Some rejections are conservative and may involve irrelevant cells. A failed check does not decide existence. The finite tests exercise the formulas on polygons and do not prove degree invariance.
