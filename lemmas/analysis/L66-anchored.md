# L66 · Detours in disjoint annuli and two fixed starting points

Status: Proof draft

Depends on: L51, L53, L61

## Statement

If a Jordan curve is not Liouville regular, there are disjoint shrinking annuli about one boundary point and a constant $c>0$. In each annulus of outer radius $R_n$ there are two fixed boundary points from which reaching **any** boundary point outside it costs at least $c/R_n$ in length inside the annulus, through either domain. Length is measured in the limit as the path endpoints approach the specified boundary points. The costs of different annuli add.

For a null trace, follow the curve positively from either point to the first hit of a circle of radius $R_n\le R\le R_*$ about the common center. The two arcs closed by straight chords have absolutely integrable winding numbers. The difference of their signed areas has fixed sign and magnitude above $2c$.

## Argument

An additive crosscut integral on accessible endpoints takes many separated values arbitrarily close to the center. Restrict the signed transition sums of L61 to a punctured convex hull. They remain additive and vary little from the crosscut calculation. The inner and outer complementary arcs each exclude at most one of four candidate points. The two remaining points work simultaneously.

## Scope

The proof also permits many starting points, giving a single choice for most radii under any prescribed probability measure. A double spiral shows why one point need not suffice at every radius. The estimate has yet to force a square.

[Full argument, A43](../../experiments/square-peg/lab/notes/anchored.md) · [Restricted transitions](../../experiments/square-peg/lab/ANCHORED.md)
