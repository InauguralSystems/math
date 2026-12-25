# Proof for the nine fixed-clock continuations

This is a computer-assisted argument with explicit rational inequalities. It uses Brouwer degree on a bounded four-dimensional box. It is specific to the nine recorded final polygons and to their permitted vertical midpoint refinements. It supplies a positive lower bound on a maximum by certifying existence in a region.

## 1. One point in four dimensions represents one candidate square

Use four traversal times u₀,…,u₃, in units of one edge on the 512-edge polygon. All future refinements keep this clock. Extend the functions periodically with period 512. Write A, B, C, D for the four points of the curve and J(x,y) = (−y,x). Define the four scalar components of F by the vector pair

    (A − B + C − D, B − D − J(A − C)).

F vanishes when the diagonals have the same midpoint and one is the quarter-turn of the other. A zero is a counterclockwise square or a complete coincidence of four corners. A repeated corner forces complete coincidence. Each candidate square yields four cyclically rotated labeled roots. All four are included when testing a box.

The records in data/bounds.json give one closed box B = I₀ × I₁ × I₂ × I₃ for each recorded polygon. The degree is computed on its interior. Negative coordinates denote wrapping past the start of the lap. Each interval is shorter than 512 units. Let δ be the greater of the two minimum circular distances between I₀ and I₂, and I₁ and I₃, divided by 512. replay.py computes these minima by comparing shifted intervals. All δ are positive. Thus any zero in the box is nondegenerate as a geometric square on an injective traversal, and its H is at least δ. The time intervals of neighboring corners may overlap.

## 2. Bound the entire infinite tail

Let A₀ and r be the amplitude and ratio specified in README.md. At level 6 there are 512 edges. The change on a parent interval with local coordinate s in [0,1] is its midpoint offset times the tent φ(s) = 2 min(s,1−s). The next change is bounded by the same amplitude times r φ(2s mod 1). The function φ(s)+r φ(2s mod 1) is linear on each quarter, with peak max(1,1/2+r). Pair the subsequent changes and sum the geometric series. The uniform vertical error of every allowed future stage, including the limit, is at most

    η = A₀ r⁶ max(1,1/2+r) / (1−r²).

A finite unpaired last change obeys the same upper bound by padding with zeros. At every original knot, the error is exactly zero. Horizontal error is always zero. The homotopy obtained by straight interpolation in the vertical coordinate obeys the same bounds throughout, and both graph branches remain separated. η in bounds.json is in integer grid units. The column eta_exact in replay.csv is in physical units.

## 3. Check the eight faces for every permitted future curve

Fix one coordinate of the box at either endpoint. This is an original polygon knot, so its error is zero. On a subbox of that face, select a linear combination q·F of the four scalar equations, expressible as a sum over the four points

    Σⱼ (aⱼ x(uⱼ) + bⱼ y(uⱼ)).

The unperturbed minimum and maximum are the sums of the separate one-coordinate extrema, which occur at subinterval endpoints or intervening polygon knots. The total change is at most η Σ |bⱼ| over the three free coordinates. If the entire expanded range excludes zero, the whole subbox has no zero of F along any allowed homotopy. Otherwise bisect the widest free interval and require both halves to pass. The reported proof requires complete coverage of all faces. Failure to exclude zero is inconclusive.

certify.py locates boxes using 1/8-edge subdivisions, integer extrema and floors of rational allowances. An integer margin greater than a floored allowance is strictly greater than the allowance. replay.py reconstructs the equations from the residual, uses a different set of q vectors and a 1/64-edge subdivision limit, and compares integers by cross multiplication. Both checks passed. The number of pieces depends on the subdivision and direction choices.

## 4. Compute and preserve the signed count

audit.py independently enumerates every square on every selected polygon using rational arithmetic. The input for each diagonal is an unordered pair of edges, including an edge paired with itself. The other two vertices are affine in the two edge parameters. The checker searches the closed intervals, handles singular systems by considering their feasible regions, and compares the resulting set to the recorded witnesses. It also checks that the polygon is simple and that each witness is a nondegenerate counterclockwise square. The 512-edge lists are the starting point for this certificate.

All zeros in each chosen box are inside edge pieces with nonsingular local 4 × 4 derivative. The local degree is the sign of the determinant because F is affine there. By additivity the degree on the box is the sum of the signs. This local calculation only needs smoothness near the listed roots. replay.py computes the determinant by a permutation expansion and finds degree −1 in all nine boxes. In particular, c3 has thirteen labeled roots in its box, with a signed sum of −1.

By homotopy invariance the degree stays −1 throughout each permitted interpolation, since the face test excludes every boundary zero. A nonzero degree gives a root inside. This reasoning includes a direct interpolation from the 512-edge polygon to the continuous limiting curve. Thus each of these continuations has Hmax ≥ δ. The smallest recorded δ is 79/512 at b3. The square giving this bound can change as the curve changes. No persistence of a particular labeled root is assumed.

A reference for the standard degree properties is Ankur A. Kulkarni and Uday V. Shanbhag, [New Insights on Generalized Nash Games with Shared Constraints](https://www.sc.iitb.ac.in/~ankur/docs/cdc_coupled.pdf#page=3), Brouwer degree preliminaries. All curve constructions and numerical checks here are part of this experiment.

## 5. Scope of the conclusion

The argument depends on a fixed parameterization, a vertical perturbation bound, frozen dyadic knots, a positive gap envelope, and one of the nine stored prefixes. The choice of a successful box is exploratory. Exact verification makes its lower bound applicable to the specified future changes. No claim about arbitrary Jordan curves, uniqueness, or a universal gap follows.
