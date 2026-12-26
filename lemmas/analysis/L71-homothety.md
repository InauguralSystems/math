# L71 · Winding near two homothetic convex levels

Status: Proof draft

Depends on: L57

## Statement

Let $g$ be the gauge of a planar convex body $K$ about an interior origin. Unless $K$ is a disk centered at that origin, there exist $c,d_0,s_0>0$ such that for every $0<d<d_0$ the following test forces a square of side at least $s_0$.

Take two continuous paths with gauges within $cd^2$ of $1$ and $1+d$ respectively. Each must have polar angle oscillation of at least two turns. The tolerance can be increased to $cd$ for polygons and bodies lacking quarter-turn symmetry about the origin.

## Argument

For a missing square direction use L57 on one path. Otherwise vary two adjacent corners on the inner level and compare the two completed gauges with the outer level. When the inscribed squares have moving or displaced centers, their four corners sweep area at unequal rates somewhere. This gives opposite signs for the difference of the completed gauges.

Under quarter symmetry, choose two supporting disks with opposite tangential displacements of their points of contact. Short parallel sections give a quadratic clearance estimate, improving to linear at polygonal corners. Degree and four independent angle matches transfer the result to the actual paths.

## Scope

Concentration of all turns at a single level remains possible. The square-level case also has explicit constants.

[Full argument, A48](../../experiments/square-peg/lab/notes/homothety.md) · [Exact tests on square levels](../../experiments/square-peg/lab/HOMOTHETY.md)
