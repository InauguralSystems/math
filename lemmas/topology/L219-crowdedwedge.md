# L219 · Many visits can miss almost every test circle in an annulus

Status: Proof draft

Depends on: L72, L216, L217, L218

## Statement

A square-free open arc can have two continuous paths of missing corners and arbitrarily crowded circles at radii asymptotic to every small test radius, yet fail the local phase requirement of L217 on a fraction tending to one of the radii in every shrinking dyadic annulus.

## Argument

Insert small interleaved spirals along one ray of a wedge at distances $1/j$ with scales proportional to $1/j^3$. The other ray supplies two corners of moving triples. A triple using a module has missing radius within $O(j^{-3})$ of one of finitely many multiples of $1/j$. All other triples have small phase on the remaining radii.

## Scope

Only the local arc is square-free. The closing arc contains a unit square. The example separates two proposed tests and makes no claim of odd local count.

[Construction and bounds, A190](../../experiments/square-peg/lab/notes/crowdedwedge.md)
