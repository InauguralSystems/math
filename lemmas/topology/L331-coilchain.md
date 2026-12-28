# L331 · Both branches of the fold block every shallow replacement

Status: Proof draft

Depends on: L217, L327, L330

## Statement

One can choose the square-free tip in L330 to meet the phase condition of L217 on **every** sufficiently small rectifiable crosscut joining opposite arms, on both sides and for every target residue, with error $O(r^2)$ for maximum radius $r$. No length bound on the crosscut is required.

Even a simple rectifiable replacement meeting discarded pieces must create squares with three retained points and arbitrarily large absolute alternating sums if its minimum radius is at least $r/5$ and $r$ tends to zero. These sums also approach every residue for each fixed period.

## Argument

The two solutions near the fold give opposite derivatives of the log radius and equal limiting derivatives of the phase. Their completed half-turns intersect in adjacent windows by Poincaré–Miranda. Select turns for the prescribed primitive residue before joining these intersections into chains reaching zero. At the first hit, return by the chain to an outer circle and use Jordan area to bound the primitive of the test prefix. The lower radius bound places all three old points beyond both cuts.

## Scope

Triples can change at a chain intersection. A deeper replacement can delete the partners. The very same patch admits square-free finite-length tails through zero. The example controls a local test and its closing curve contains a square.

[Proof, A302](../../experiments/square-peg/lab/notes/coilchain.md)

[L336](../analysis/L336-bridgeturns.md) distinguishes the first hits on general crosscuts from the all-squares conclusion on shortest bridges.
