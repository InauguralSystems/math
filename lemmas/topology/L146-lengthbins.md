# L146 · Detecting large squares from one side length

Status: Proof draft

Depends on: L141, L142, L145

## Statement

Take an interior point at distance $b$ from a Jordan curve. Fix $0<\ell<\sqrt2 b$ without an inscribed square of that side length. Count the positive squares of side $\ell$ with the first three vertices on the curve and the last strictly exterior by the degree in A123 (1). Split the counts by the two exterior angle parities at the first two vertices.

An even $00$ entry forces a larger cyclic square. An odd first row sum forces a larger noncyclic square. Signed identities also recover weighted counts of larger squares. If no larger square exists, all four entries are odd.

## Argument

On a smooth approximation the length cut counts smaller squares with a minus sign. The correction turns about the interior point cancel in the two opposite sums of exterior defects. Relabeling the square identifies the two parities and the signed moments with weights depending only on the interior defects and cyclic order. Subtract from the full type counts of L142.

## Scope

The counters use only the original curve at the prescribed length. A hypothetical counterexample would have at least four distinct three-corner contacts at each such length. No contradiction on a general curve follows here.

[Formulas and proof, A123](../../experiments/square-peg/lab/notes/lengthbins.md) · [Exact checker](../../experiments/square-peg/lab/LENGTHBINS.md)
