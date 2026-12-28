# L327 · Calm tails at a single exceptional point

Status: Proof draft

Depends on: L209, L212

## Statement

Let a Jordan curve be locally rectifiable off $p$. Cut its arms at points approaching $p$ and join the kept ends by simple finite-length tails in disks shrinking to $p$, keeping each replacement simple. Measure the real primitive of $(x\,dy-y\,dx)/2$ on a fixed local arc across the tail. A sequence is calm if the supremum of the absolute alternating primitive sum over new squares tends to zero, counting all geometric squares regardless of traversal order and taking an empty supremum as zero.

One calm sequence implies an inscribed square on the original loop. Under square exclusion the lower limit of those suprema is at least $16h$, with $h$ from L212.

## Argument

For each fixed replacement pass to simple polygons with uniform convergence of positions and primitives. A positive limiting square would already occur on the replacement. A collapsed one has sum zero. A fixed gap below $16h$ therefore survives on a diagonal sequence of polygons. Off the tip their shrinking primitive increments tend to zero, contradicting the zero error in L212.

## Scope

No uniform length bound is needed. A sequence with large sums gives no lower bound for other tails. The implication by itself supplies no calm sequence.

[Definition and proof, A298](../../experiments/square-peg/lab/notes/calmtails.md)

[L334](L334-turncalm.md) proves the implication with the supremum restricted to L247 candidates.
