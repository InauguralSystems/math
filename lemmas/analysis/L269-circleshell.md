# L269 · Every sufficiently small nonzero error persists on a square-free spiral

Status: Proof draft

Depends on: L72, L211, L245

## Statement

For an absolute $c>0$, a sufficiently long forward spiral of the square-free L72 module at scale $\lambda$ realizes every pair of square errors of norm between $c\lambda$ and $2c\lambda$. At each error it approximates every real alternating primitive in $[-1/\lambda,1/\lambda]$ to within $O(\lambda^2)$. The assertion survives on every sufficiently close simple polygonal approximation of the spiral.

## Argument

On a circle, after eliminating the output tangent directions, normalize the angular equation by $|u-v|+\max(|u|,|v|)^2$. Every limiting polynomial has a simple sign change. On each of four deep turns one can therefore choose a vertex, and the turn indices prescribe the primitive up to the stated error. L245 transfers it to polygons.

## Scope

The approximation tolerance depends on the module. Zero error is excluded.

[Proof, A240](../../experiments/square-peg/lab/notes/circleshell.md)
