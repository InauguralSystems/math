# L54 · Forcing a square by finite chains on two paths

Status: Proof draft

Depends on: none

## Statement

Let $P,Q$ be continuous planar paths on compact intervals. Write $[L,R]$ for the horizontal range of $Q$, $e$ for the vertical oscillation of $P$, and $[g,G]$ for the range of vertical differences $Y(q)-Y(p)$ for $q\in Q,p\in P$. Assume $g>0$ and $P$ extends strictly beyond both ends of $[L-e,R+e]$.

Take $L<a<b<R$ with $b-a\ge G$. If the lowest height of $Q$ over $[a,b]$ exceeds its lowest heights at $L,R$ by more than $\lceil(a-L)/g\rceil e$ and $\lceil(R-b)/g\rceil e$ respectively, there is a square of side at least $g$ with two adjacent vertices on each path. The analogous low test uses maxima and reversed inequalities.

## Argument

Impose the three horizontal equations of a square. Each comparison between upper points advances by at least $g$ and at most $G$. If the fourth residual has the wrong sign, the signed height gain is at most $e$. Following such steps from each end must stop before entering the middle band. At the stopping points the residual has opposite strict signs for every compatible choice. Poincaré–Miranda on four parameters gives a square.

## Scope

The paths may double back or intersect themselves. Telescoping the lower height changes gives sharper gap tests. Clamping the horizontal equations permits local separation even with overlapping height ranges. The width and quantitative comparisons remain hypotheses.

[Full argument, A31](../../experiments/square-peg/lab/notes/chains.md) · [Global test](../../experiments/square-peg/lab/CHAINS.md) · [Local test](../../experiments/square-peg/lab/LOCALCHAINS.md)
