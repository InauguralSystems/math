# L168 · Exact centering from separation across scales

Status: Proof draft

Depends on: L167

## Statement

Use the fixed corner and cyclic order of L167 under square exclusion and its projection hypothesis. Let $D(t)$ be the least distance between points on the two stopped arms with at least one radius at least $t$. If $\int_{0^+}D(t)\,dt/t^2$ diverges, there are arbitrarily small admissible inscribed nonsquare rectangles in this order whose two short sides have a common perpendicular bisector through the corner.

## Argument

If exact centering fails, one strict radius inequality has odd degree on every small path. Prescribe each point on the arm with the larger radius. Its translated partner increases the angle, after reflection if necessary. A crosscut returns that partner to the original arm at unchanged radius. Summing the required angular increases yields a finite integral even when the radii backtrack.

## Scope

The argument gives a stronger bound with separation restricted by the initial angle. It allows a shared tangent direction. Convergence can leave the strict case open, and the centered rectangles need not be squares.

[Proof, A145](../../experiments/square-peg/lab/notes/armgap.md) · [Separation integral checker](../../experiments/square-peg/lab/ARMGAP.md)
