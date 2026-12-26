# L44 · Squares on thin elliptical turns

Status: Proof draft

Depends on: none

## Statement

Fix $\lambda>1$. On a compact time interval consider a continuous path
$$
 (a(t)\cos\theta(t),b(t)\sin\theta(t))
$$
with continuous positive semiaxes and a continuous real phase in radians. Write $A=\min a$ and $B=\min b$. Suppose $A\ge\lambda B$ and $\operatorname{osc}\theta\ge4\pi$. For some $\epsilon_\lambda>0$ the image contains a square whenever
$$
 \operatorname{Var}a\le\epsilon_\lambda A,\qquad
 \operatorname{Var}b\le\epsilon_\lambda B.
$$
For $A/B\ge128$ one can take $\epsilon=10^{-4}$. The phase need not be monotone.

## Argument

For large aspect ratios take an upper and a lower crossing. On the right, divide a strip into many candidate windows and charge the changes in both semiaxes between the first visits to opposite edges of each window. Retain one cheap window. On the shortened paths do the same on the left with last visits. Thus every relevant visit to each end window has sufficiently small semiaxis error. At the two test positions the difference of the two rows' height increments has opposite signs whenever the four horizontal equations hold. A five-variable fixed point gives a square. For the remaining compact range of aspect ratios the four phase equations near a square of the reference ellipse have uniformly invertible derivative.

## Scope

This also gives a logarithmic phase bound and Liouville regularity on a square-free Jordan arm with nondecreasing semiaxes vanishing at the initial point and ratio at least $\lambda$. The proof uses the strict separation of the ratio from one. The crossing test in the proof also works on arbitrary continuous paths with the specified signs.

[Full argument, A21](../../experiments/square-peg/lab/notes/elliptic.md) · [Exact sign test](../../experiments/square-peg/lab/ELLIPTIC.md)
