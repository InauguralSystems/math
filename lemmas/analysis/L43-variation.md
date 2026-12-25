# L43 · Signed area at complementary variation exponents

Status: Proof draft

Depends on: none

## Statement

Suppose a Jordan arc has coordinate functions of finite $p$- and $q$-variation, respectively, where $1<p,q<\infty$ and $1/p+1/q=1$. Then it is Liouville regular. In particular this applies to finite 2-variation, including every injective $1/2$-Hölder path. A Jordan curve made of finitely many such arcs and other Liouville regular pieces inscribes rectangles of every similarity class.

## Argument

Approximate by simple inscribed polygonal arcs. On a subinterval draw the full line through the two endpoints of the approximant. Close each excursion away from the line by its own chord. Each resulting polygon is simple, so the absolute area it encloses is at most the product of the two coordinate oscillations on that excursion. The line integrals along the replacement chords telescope. Discrete Hölder bounds the sum of the areas by the product of the two variation norms on the subinterval, even at equality of the reciprocal sum.

These local bounds tend uniformly to zero with the interval length and mesh. The normalized polygonal primitives have a uniformly convergent subsequence by Arzelà–Ascoli. Smooth approximation and the rectangle theorem of Asano and Ike give the conclusion.

## Scope

The argument gives existence of approximating primitives. It does not prove convergence of all Riemann sums. A related criterion uses the total area of convex hulls of disjoint parameter intervals whose images meet a common line. Neither condition has been established on all hypothetical square-free curves.

[Full argument, A20](../../experiments/square-peg/lab/notes/variation.md) · [Exact area and variation test](../../experiments/square-peg/lab/VARIATION.md)
