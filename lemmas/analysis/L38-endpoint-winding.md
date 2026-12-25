# L38 · Controlling area by winding at the ends of a chord

Status: Proof draft

Depends on: none

## Statement

Let $\Gamma$ be a Jordan curve of diameter $D$. For each $p\in\Gamma$ choose one continuous real angular lift $\theta_p(q)$ in turns of $q-p$ on the curve punctured at $p$. For ordinary radii $r_k=2^{-k}D$ put
$$
 B_k=\sup_{p\in\Gamma}\operatorname{osc}_{r_k\le |q-p|\le 2r_k}\theta_p(q).
$$
If $\sum_{k\ge1} r_k^2 B_k<\infty$, then $\Gamma$ is Liouville regular and inscribes rectangles of every prescribed similarity class, including a square. The same conclusion follows from the summability test on definite radial drops in §7 of the full argument.

## Argument

Close a simple subarc by its straight chord. For an observer off the trace and the chord line, cast a perpendicular ray away from the line. If the ray hits the arc, the first hit determines the winding number through two lifted chord angles, the argument change on the closing chord and a signed half-turn. Both physical chords from the hit to the endpoints are at least as long as the corresponding distances from the observer.

A logarithm of divided differences of a Riemann map controls the same angles on inner conformal circles. The open mapping theorem lets us compare a pair of interior points to boundary points at the same physical distance. Integrating the resulting winding bounds over dyadic shells gives equicontinuity of the area primitives of the smooth approximations. Compactness and [Asano–Ike, Theorem 1.1](https://arxiv.org/abs/2609.11598v3) finish the argument.

## Scope

All visits to the same annulus use the same lift, including visits separated by excursions outside it. A hypothetical square-free curve would have $r_k^2 B_k>1/k^2$ infinitely often. Excluding this behavior for square-free curves remains open here.

[Full argument, A15](../../experiments/square-peg/lab/notes/endpoint.md) · [Polygonal identity check](../../experiments/square-peg/lab/ENDPOINT.md)
