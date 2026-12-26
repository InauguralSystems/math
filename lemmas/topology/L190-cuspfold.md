# L190 · A one-sided slope test at a graph tip

Status: Proof draft

Depends on: L183, L184, L187, L188, L189

## Statement

Suppose an inward tip lies between two continuous graphs over the same positive ray. Let the lower one be 1-Lipschitz, with all slopes at least $-l$, and let the upper one have all slopes at most $1/l$, for some $0<l\le1$. Under exclusion of all-good squares, the value of every sufficiently short contact arc strictly containing the tip is zero. There is no bound on downward slopes of the upper graph. Reflecting and reversing gives the version with the upper graph 1-Lipschitz.

## Argument

Use the nonzero lower selection of L188 on compact bands, then approximate by contracted piecewise linear graphs. At coincident generated points, the strict lower Lipschitz bound forces a downward secant on the lower graph paired with an upward one on the upper graph. The two relevant slope bounds rule this out. The resulting simple path contradicts the signed area estimate at the stopping level of L189.

## Scope

This extends the local square criterion to a class where the upper graph need not be Lipschitz. It uses the signed lower selection. It does not claim the independent assertion of L189 with these weaker bounds.

[Proof and limit argument, A167](../../experiments/square-peg/lab/notes/cuspfold.md) · [Inverse set checker](../../experiments/square-peg/lab/CUSPFOLD.md)
