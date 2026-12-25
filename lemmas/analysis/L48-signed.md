# L48 · Signed returns on selected subarcs

Status: Proof draft

Depends on: L42, L46

## Statement

In L46 the four return bounds at each end may instead use differences of local Liouville primitives. On each passage $P$, select finitely many pairwise disjoint compact parameter intervals in its interior where it has a Liouville primitive. For each corner window $J$ of L42, all visits to $J$ on that passage must be interior to a single such interval. With $X$ the horizontal coordinate and $f$ the primitive there, put
$$
 S_P(J)=\max\{|f(v)-f(u)|: X(v)=X(u)\in J\}.
$$
At each end $i$ sum these four numbers over its two windows and two passages to obtain $E_i$. A square with adjacent vertices on each passage and center between the end tests exists if
$$
 d_0^2>\max_{i=-,+}(D_i^2+2E_i)
 \quad\text{or}\quad
 D_0^2<\min_{i=-,+}(d_i^2-(D_i-d_i)^2-2E_i).
$$

## Argument

Approximate the selected intervals with convergence of primitives. Approximate the other parts by simple polygons. Splice the pieces in shrinking disks away from all visits under consideration. For each end integral, the two returns in the L46 decomposition have endpoints tending to visits on a common vertical line in the relevant window. Primitive convergence controls their signed integrals even when sums of absolute areas are large. The rest of the end estimate and the degree argument are unchanged.

## Scope

The selected subarcs must admit compatible approximations on all visits in each window. No such condition is needed on the rest of the passages. Alternating nearly circular tracks give an example where the signed test applies and the L46 convex hull costs are infinite at every level of every window.

[Full argument and example, A25](../../experiments/square-peg/lab/notes/signed.md) · [Exact signed return test](../../experiments/square-peg/lab/SIGNED.md)
