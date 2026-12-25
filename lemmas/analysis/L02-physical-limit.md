# L2 · Physical limit

Status: Standard

Depends on: L1

One sequence of large squares suffices even if other squares disappear.

## Statement and proof

Let nonempty compact plane sets $\Gamma_n$ converge in Hausdorff distance to a compact $\Gamma$. If infinitely many contain the vertices of a square of side at least $s>0$, then so does $\Gamma$.

Label those squares counterclockwise. Their vertices lie in a common compact disk. Extract a single subsequence along which the four vertices converge together. Each limit point lies in $\Gamma$ since its approximants have distance at most $d_H(\Gamma_n,\Gamma)$ to that closed set. Continuity preserves both $\Phi=0$ and the side bound. [L1](../geometry/L01-square-completion.md) finishes the proof. No injectivity or parametrization is required.

## Control and source

Circles of radius $1/n$ converge to a point. Every approximant contains squares, all shrinking. The [marked examples](../../experiments/square-peg/history/fixed.md) also show how arbitrarily small squares can occur on a single simple curve. The [limit audit](../../experiments/square-peg/spiral/audit.md) separates this compactness argument from the missing lower bound.

[Square peg inventory and notation](../../conjectures/square-peg/Square_Peg_Lemmas.md)
