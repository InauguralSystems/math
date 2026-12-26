# L58 · A signed criterion on conformal radial tails

Status: Proof draft

Depends on: L53

## Statement

Let $F$ map the open disk conformally onto a bounded Jordan domain with boundary of area zero. The boundary is Liouville regular if and only if integrals of $y\,dx$ along images of radial segments $[s,t]e^{i\theta}$ tend uniformly to zero as $s\uparrow1$, over all $s<t<1$ and all angles.

Equivalently the integrals tend uniformly to zero on hyperbolic geodesic segments of shrinking Euclidean diameter. The normalized primitives on the image circles then converge uniformly on one period as the radii increase to one.

## Argument

Join the two ends of a short geodesic to nearest boundary points. Trim the geodesic at the last encounter with the first bridge and the first encounter with the second. The Gehring–Hayman inequality bounds the discarded lengths by a constant times the bridge lengths. If any middle segment remains, it gives an interior crosscut as in L53 or a simple closed loop together with the shortened bridges. In either case the signed integral tends to zero. This proves necessity.

Apply Green's theorem on a circular sector to relate changes of the primitives on its two radii to the sector area and the integral on its circular arc. This signed version of the Asano–Ike sector argument proves sufficiency.

## Scope

A square-free curve would force large integrals on radial segments of vanishing diameter, with a quantitative lower bound on the logarithmic parameter range. The direction may change from one segment to the next.

[L196](L196-quartermodulus.md) computes a nonzero integral on arbitrarily short terminal segments of a single radius at the L41 power endpoint.

[Full argument, A35](../../experiments/square-peg/lab/notes/geodesics.md) · [Sector calculations](../../experiments/square-peg/lab/GEODESICS.md)
