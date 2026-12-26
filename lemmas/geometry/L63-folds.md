# L63 · Three strip crossings and a sharp angle condition

Status: Proof draft

Depends on: none

## Statement

Suppose three continuous paths $P,M,Q$ cross $0\le x\le L$ from left to right. Their height ranges are ordered from bottom to top, allowing equality at the joins. Let $g>0$ be the minimum height gap between $P$ and $Q$, and $H\le L$ the maximum.

At the left measure downward departure of $P$ and upward departure of $M$ from the initial height of $M$. At the right measure upward departure of $Q$ and downward departure of $M$ from its final height. Bound these departures by nonnegative slopes times distance from the respective end, through distance $H$. For $M$ only distances at least $g$ matter.

If the two slope angles at each end sum to at most $45^\circ$, there is a square with one vertex on each outer path and two on $M$, of side at least $g/\sqrt2$. The angle threshold is sharp.

## Argument

Use Brouwer on two outer path times and two ordered middle times. Clipping the height differences gives feasible horizontal targets. The end inequalities force the vertical midpoint residual to vanish, and the separation hypotheses remove the clipping. The argument also allows local separation.

## Scope

Three polygonal passages can avoid all squares just above the threshold at one end. Crossing count and aspect ratio alone never suffice. A related infinite square-free graph has infinite $p$-variation for every finite $p\ge1$.

[Full argument, A40](../../experiments/square-peg/lab/notes/folds.md) · [Exact crossing tests](../../experiments/square-peg/lab/FOLDS.md)
