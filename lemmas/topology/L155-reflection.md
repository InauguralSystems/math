# L155 · Recovering both signed counts from outside

Status: Proof draft

Depends on: L104, L133, L151, L154

## Statement

Under square exclusion, prescribe a short forward diagonal gap and count entries of the third corner with the fourth strictly outside. Separate by the integer $m$ of L154 and the two defects $b$ at the exterior corner. Write the signed table as $Y_m(b)$.

Its row sums satisfy $Y_m=-Y_{1-m}$. The signed good side count is $Y_0(0)+\sum_{b\ne0}Y_1(b)$. The signed bad diagonal count is $\sum_m\sum_{b\ne0}Y_m(b)$. Adding the exterior reading at a forward gap near one recovers the full signed side table by both endpoint pairs.

One fixed pole pair and one half-integer level force an exterior contact with a prescribed interior point on the segment from the fourth corner to the first. The point may depend continuously on the prescribed diagonal if its range stays in a compact interior set.

## Argument

At a single cut with binary diagonal windings, triangle determinants cancel along active portions. The two roles of a side give reflections about different centers. Their common error is periodic with finite support and hence zero. Retaining both angle increments at the shared pole gives a difference equation. Transferring its signs to loops and using the supported endpoint recovers the good side directly.

## Scope

The signed formulas do not use the odd sum. They reduce the remaining question to a parity comparison on one exterior loop, still open.

[Proof and sign conventions, A132](../../experiments/square-peg/lab/notes/reflection.md) · [Reconstruction checker](../../experiments/square-peg/lab/REFLECTION.md)
