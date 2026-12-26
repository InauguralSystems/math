# L193 · Two all-good square families on one power spiral

Status: Proof draft

Depends on: L1, L2

## Statement

Let $f(z)=(1-z)^{(4+17i)/100}$ on the principal branch, with $f(1)=0$. This map is injective on the closed disk. For every $0<d\le10^{-14}$ the level $f((1-d)\mathbb S^1)$ carries two distinct continuously varying positive cyclic squares. Both satisfy the four lifted-angle tests of [L175](../topology/L175-fourgood.md). Their side lengths obey
$$
 2.66 d^{1/25}<s_{\rm tip}<2.68 d^{1/25},\qquad
 0.48<s_{\rm far}<0.49.
$$
The first square converges to the tip. The second extends to a boundary square with side in $[0.48481355,0.48481356]$.

## Argument

Write each source point as $1-\lambda e^L$, with $\lambda=d$ at the tip and $\lambda=1$ away from it. Cancel the common image factor $\lambda^{(4+17i)/100}$ before testing the diagonals. Both resulting systems extend through $d=0$. Rational interval contractions on boxes for four complex logarithms certify one root in each box uniformly over the depth interval. Source order and lifted secant bounds are checked separately.

## Scope

An all-good square can shrink on a curve with another all-good square at a positive scale on every level of this interval. Neither family has been followed to the center or proved maximal. Section 4 also gives the moving-denominator failure on a round disk and the fixed-diameter compactness test used in [L194](L194-movingclock.md).

[Proof and angle tests](../../experiments/square-peg/conformal/power/powerclock.md) · [Reproduction](../../experiments/square-peg/conformal/power/README.md)
