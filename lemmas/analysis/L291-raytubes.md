# L291 · A square of controlled size under rough changes to a polygon

Status: Proof draft

Depends on: L77, L159, L174, L175

## Statement

For every simple polygon with $n$ vertices there is a computable $r>0$ with the following property. Replace the vertices by cyclic marks at Euclidean distance at most $r$ and each edge by an arc in its closed $r$-neighborhood, forming a Jordan curve. The new curve has an all-good positive cyclic square of squared side at least $f^2/8$ for $n\ge4$ and $f^2/72$ for triangles, where $f$ is the least reference vertex distance to a nonincident edge.

## Argument

Localize L175's orbit count below the staircase of L159. Unless an all-good square extends beyond two successive pieces, one of the staircase pairs extends to an all-good rectangle with that pair as a short side. The four vertices would lie close to two rays sharing an origin. A lower bound on the required thickness excludes this by the choice of $r$. Separation of nonincident edges gives the size bound, with a separate inradius argument for triangles.

## Scope

An arc can backtrack freely inside its tube. The error allowed by this proof may decay faster than the error of a given sequence of polygonal approximations.

[Proof and calculator, A262](../../experiments/square-peg/lab/notes/raytubes.md)
