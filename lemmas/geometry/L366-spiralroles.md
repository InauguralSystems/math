# L366 · Spiral slots cannot have partners in every role

Status: Proof draft

Depends on: L340, L345, L354, L360

## Statement

Use the opposite or single spiral asymptotics and a normalized
square with four distinct nonzero radii as in A337 §1. Keep the
slot hypotheses of A331. No infinite collection of slots toward
zero can supply matches within the collection in **all four**
roles for every sufficiently small member. A match here needs
only center errors little-oh of the smallest slot scale relative
to a square, with the prescribed limiting shape and arm labels.
The assertion is independent of the winding profiles.

## Argument

Fixing one corner makes the other three locally unique at slot
resolution. The infinitesimal spiral motion shows that changing
roles preserves the order on each arm. Applying the same role
change twice returns to the same arm and eventually shifts its
ordered list by a fixed integer. The shifts would make the
logarithms of all radius ratios commensurable. In that case the
vertices are signed powers of one algebraic unit. The opposite
sums of squared moduli applied to its conjugates contradict the
unit norm.

## Scope

Actual partner slots are required in every role. A limiting
family alone gives no such occupancy. Along a single chain
summable log errors would preserve a positive size-to-distance
ratio, whereas vanishing log errors can allow it to tend to zero.

[Proof and single-chain control, A337](../../experiments/square-peg/lab/notes/spiralroles.md)
