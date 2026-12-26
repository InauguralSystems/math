# L100 · Packing opposing falls across an entire interval

Status: Proof draft

Depends on: L98

## Statement

Use the two pointed ends of L98 and assume there is no positive cyclic square. At one common tip, measure horizontal distances from the tip along the chord direction. Take any point on either open arm with distance $R$ and absolute height $h$. Let $H$ be the maximum absolute height on its prefix restricted to distances at most $R$.

For each $0<a<h$, there exist finitely many ordered secants on the opposite arm with pairwise disjoint horizontal intervals inside $(0,R+H)$, each of width greater than $a$, on which the sum of positive falls in absolute height is greater than $(h-a)/2$. A77 also gives integral bounds using all secants satisfying additional width and location tests.

## Argument

Iterate the equal-width comparison of L98. Retain the steps where the largest remaining height decreases from above $a$. On these steps the opposite arm falls by more than the decrease of this running maximum. Among any three retained steps, the first and third opposite intervals are disjoint. Taking every other step gives the stated bound. Enlarging each opposite interval to the left by its fall covers the original step, yielding a second integral estimate.

## Scope

The intervals are disjoint in the horizontal coordinate. A separate time order holds within each secant. One isolated fall sufficient for a match at the original probe may fail the total required by the iteration.

[Full argument, A77](../../experiments/square-peg/lab/notes/packing.md) · [Exact envelope integrals](../../experiments/square-peg/lab/PACKING.md)
