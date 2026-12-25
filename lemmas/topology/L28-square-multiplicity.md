# L28 · Multiplicity on a separating square component

Status: Proof draft

Depends on: L1, L8

Low square multiplicity at a single point forces half-turn invariance of a separating component.

## Statement and argument

On a Jordan curve let $E$ be a compact connected component of nondegenerate squares labeled in geometric counterclockwise order. Suppose its directed sides separate the two ends of the directed-chord cylinder. Write $R$ for advancing all labels by one corner. If $R^2E\ne E$, every curve point is a vertex of at least four geometrically distinct squares, all of side at least a common $b>0$.

Indeed, L1 and the inverse traversal identify a directed side with its labeled solution. The four components $R^jE$ are pairwise disjoint, since a nonzero shift modulo four generates a subgroup containing the half turn. L8 gives coverage of the entire curve by each vertex projection. At a chosen point there is a square starting there in every translate. The first vertex fixes the counterclockwise labeling of a given geometric square. The four squares must therefore be different. Take $b$ to be the minimum side on $E$.

At an exposed point of the convex hull, at least three of these four squares have another vertex strictly inside the hull. The full argument compares the first-side directions in the open supporting half-plane. For any two different squares at that point one has a vertex strictly inside the other.

## Limitation

The separation hypothesis already assumes squares exist. The [component solver](../../experiments/square-peg/lab/COMPONENTS.md) tests this hypothesis for an individual simple polygon. It gives no separation statement for an arbitrary limit curve.

[Full argument and scope, A5](../../experiments/square-peg/lab/notes/multiplicity.md) · [Lab guide and controls](../../experiments/square-peg/lab/README.md)
