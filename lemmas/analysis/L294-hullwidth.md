# L294 · Measuring chords by squares that fit in the convex hull

Status: Proof draft

Depends on: L174, L175, L176, L287, L290

## Statement

Let $B_H$ consist of the side vectors of all squares contained in the convex hull $H$, together with zero. If the invariant chord length $w_H$ measured in the norm with unit ball $B_H$ is at least one, there is an all-good positive cyclic square. Every arc containing all four of its vertices has diameter at least $w_H$ in this norm.

## Argument

Use the invariant chord component as a separator. If all squares could be confined to arcs missing such a pair, the degree for short sides on that separator would be odd. Perturbing the two completed corners into the open domain forces a square of the same base vector strictly inside the hull after a small shift. This contradicts the defining norm, including equality.

## Scope

The test permits arbitrary Jordan curves but is inconclusive below one. The proof also gives tests with an interior observer and a lower size bound from a convex subset of the domain.

[Proof, A265](../../experiments/square-peg/lab/notes/hullwidth.md)
