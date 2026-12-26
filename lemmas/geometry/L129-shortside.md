# L129 · One radius at each tip

Status: Proof draft

Depends on: L125

## Statement

Two tips cut a positive Jordan traversal into two arms. At either tip $T$ suppose the entire curve lies in a sector of aperture $\alpha_T\le\pi/2$. Choose one radius $R_T$ strictly between zero and the tip distance. For a pair of points on opposite open arms whose larger distance from $T$ equals $R_T$ and smaller distance is at least $R_T/\sqrt5$, require the subtended angle to be at least
$$
                       \operatorname{arccot}(1+\cot\alpha_T).
$$
If this holds at both tips there is a positive cyclic square with two successive vertices on each closed arm and maximum distance from either tip at least its chosen radius. The vertices lie on the open arms if neither tip sees an equal-radius perpendicular pair.

## Argument

Use the sum of the time gaps across the tips as parameter. Positive rectangles with the two cross-arm sides shorter have odd degree near the separated tips, by secant reversal from L125. Absent the indicated square, they must reach one of the two radial cutoffs. A short side containing a farthest corner then violates the angle test. Approximation handles exact right sectors.

## Scope

The inner disks need no further control beyond the global support and simplicity hypotheses. The arms need not lie on opposite sides of the line between the tips. The sufficient test can fail even for polygons with squares.

[Full proof, A106](../../experiments/square-peg/lab/notes/shortside.md) · [Exact angular test and square search](../../experiments/square-peg/lab/SHORTSIDE.md)
