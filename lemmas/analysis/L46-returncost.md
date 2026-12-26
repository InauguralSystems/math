# L46 · Replacing the end graph condition by areas of returns

Status: Proof draft

Depends on: L42

## Statement

In the two-passage setting of L42 retain the three separated slabs. Replace the unique vertical fibers at the two end tests by bounds on the area of subarcs returning to the same vertical line. For each of the two arcs $P$ and each possible corner interval $J$ at an end test, define
$$
 R_P(J)=\lim_{\delta\downarrow0}\sup_{s\in J,\,\mathcal I}
 \sum_{I\in\mathcal I}|\operatorname{conv}P(I)|.
$$
Here $|\cdot|$ denotes area. Use finite families of closed parameter intervals with disjoint interiors, each of whose two endpoint images lies within horizontal distance $\delta$ of the common line $x=s$. Write $E_i$ for the sum of the four bounds for test $i$. A square as in L42 exists if
$$
 d_0^2>\max_{i=-,+}(D_i^2+2E_i)
 \quad\text{or}\quad
 D_0^2<\min_{i=-,+}(d_i^2-(D_i-d_i)^2-2E_i).
$$

## Argument

On a polygon, split each end integral into a crossing between the two specified abscissas and a return at each side. Bound the crossing as in L42. Close excursions of each return individually by vertical chords. The corresponding convex hulls control the extra area. The polygonal result follows by taking smooth limits of the end estimates of L42.

For a simple inscribed interpolant, round each contact to a mesh vertex with probabilities given by its interpolation weights. A common random threshold per mesh edge preserves the order of the contact times. Convexity of hull area in each endpoint bounds the sum for the interpolant by its expected rounded sum. The use of a shrinking tolerance in the definition of $R_P$ makes this bound pass to the limit.

## Scope

This permits infinitely many visits to a possible corner line. The return costs may be infinite in general.

[Full argument, A23](../../experiments/square-peg/lab/notes/returncost.md) · [Polygon test](../../experiments/square-peg/lab/RETURNCOST.md)
