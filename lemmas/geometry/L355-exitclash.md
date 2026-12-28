# L355 · A clash between a straight exit and a neighboring strand

Status: Proof draft

Depends on: L72, L340, L350, L353, L354

## Statement

Take four matched slots of A325 §1 with the shrinking roundings there. Normalize the limiting offset square $q_j=M+i^jv$ so each diagonal has sum of squared moduli one. Put $d=\big||M|^2-|v|^2\big|>0$.

* Two neighboring coils of opposite handedness force a square on the original slots.
* With common handedness, measure the offset directions in each module's own frame, from its positive exit. If two neighbors have circular gap greater than $2$ in either offset pattern and $d\ge10^{-110}$, the original slots contain a square. At $d\ge.1$ and gap at least $2.01$, one vertex can be taken on a negative straight exit and its neighbor on the first part of $V$ or its positive exit, including their rounded join.

The conclusions hold eventually along converging frames. The local claim with just $d>0$ for the second test fails. A326 §6 gives separate square-free slots with $d=10^{-2000}$ and a gap above $2.5$ even with the height bound of A325 (3).

## Argument

Increase the squared radii at the two sites by a common amount, leaving the two helpers on circles. The resulting square varies continuously. The helpers can be moved to deep old turns. The last point crosses the old strand because the clock on $V$ differs by two from its angular parameter. With opposite windings use two turns moving in opposite directions instead.

## Scope

The numerical threshold is sufficient. The counterexample is local, with a rank-three tangent test and a moving kernel. It supplies no connected tip. L356 treats the first opposite spirals well away from this singular regime.

[Proof, endpoint case and counterexample, A326](../../experiments/square-peg/lab/notes/exitclash.md)
