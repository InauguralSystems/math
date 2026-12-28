# L356 · Exit angles at the first opposite-spiral rate

Status: Proof draft

Depends on: L345, L353, L354, L355

## Statement

Take a putative matched sequence from L354 at the first opposite-spiral rate of L345. Suppose the largest limiting ratio of slot radius to center distance within the group is at most $5/4$ times the smallest, after common rescaling.

For the offset square $q_j=M+i^jv$, the smaller of $|M|,|v|$ divided by the larger is below $.77$. The neighboring slots at $B,C$ of A316 with equal handedness have an angular gap above $2.21$ in at least one of the two offset patterns. This holds even if the slots can be turned end for end independently.

Thus L355 excludes these groups, also for opposite handedness by its separate test. Under the remaining assumptions of L354 this gives turn-calm tails if all potential matches satisfy the ratio bound, without restricting the density of slots on either arm.

## Argument

The possible squared radii lie in an eight-vertex polygon after normalizing both diagonal sums to one. Concavity bounds the amplitude difference and angular separation by checking the vertices. The spiral tangents determine the physical frame differences.

## Scope

For proportional radii, A327 locates a hit on the negative exit at $C$ at radial excess about $2.0\cdot10^{-374}$ in its own slot units. Other balanced profiles can avoid the angular test. The example there is a test of the angles alone.

[Proof and controls, A327](../../experiments/square-peg/lab/notes/spiralclocks.md) · [Exact interval checks](../../experiments/square-peg/lab/test_spiralclocks.py)
