# L34 · Radial returns with controlled angular change

Status: Proof draft

Depends on: L32, L33

Repeated visits to the same radius are allowed if the angular change on inward returns grows slowly enough. A second hypothesis on radial variation controls the area integral.

## Statement

Let $z$ be a Jordan arc on $[0,1]$ starting at zero. Write $r(t)=|z(t)|^2$, normalize $\max r=1$ and let $\phi$ be a continuous lift of the angle in turns for $t>0$. For $u>0$ put
$$
 C(u)=\sup\{|\phi(s)-\phi(t)|:0<s\le t\le1,\ r(s)\ge u,\ r(t)\le r(s)\}.
$$
Suppose $C(u)=O(u^{-a})$ for some $0\le a<1/2$. If the arc contains no square, then $|\phi(t)|=O(r(t)^{-b})$ for every $b>2a$. If also $r^{1-a}$ has bounded variation, such a square-free arc is Liouville regular. This would give a square for any Jordan curve assembled from finitely many such arcs and Liouville regular arcs, allowing separate centers and either orientation.

## Argument

Measure oscillation from first hit to first hit. Passing to an actual crossing of a band starting at squared radius $u$ loses at most $4C(u)$ turns. The interval iteration in L33 thus applies with an additional loss at every step. For the isolated burst argument in L32, use two ordered lists of times. Angular offsets separated by more than the return allowance force strict ordering of the middle radii. Projection onto the second ordered simplex produces matching inner times. Comparing those times across states controls the cumulative phase error. The resulting estimate is quadratic in the return allowance when the outer oscillation has comparable size. This gives the exponent $2a$ with arbitrarily small positive loss.

For the primitive, separate the lift into the angle at the first hit of the running maximum and a remainder. The remainder is integrable against the variation of $r$ by the return assumption and the bounded variation of $r^{1-a}$. For the first part, complete excursions cancel in the signed integral. The endpoint error vanishes using $2a<b<1$. The full argument gives the approximation at zero and the precise uses of Asano–Ike.

## Limitation and control

Neither quantitative hypothesis has been derived for every Jordan curve. The [finite return test](../../experiments/square-peg/lab/RADIAL.md#allowing-the-radius-to-reverse) checks the local inequalities on one profile. Its example attains the maximum return angle between knots. A finite list of samples cannot verify the growth assumptions on an unspecified tail.

[Full argument and scope, A11](../../experiments/square-peg/lab/notes/returns.md) · [Lab guide and controls](../../experiments/square-peg/lab/README.md)
