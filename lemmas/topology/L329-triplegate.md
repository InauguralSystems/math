# L329 · Missing corners from one connected family of triples on each side

Status: Proof draft

Depends on: L77, L83, L131

## Statement

Suppose a Jordan curve has no inscribed square in any order. Complete a directed side $AB$ by $D=A+i(B-A)$ and $C=B+i(B-A)$. For one fixed traversal order of $A,B,D$ there is a connected family of such triples on the curve with $C$ strictly inside and another with $C$ strictly outside. Each spans all forward gaps from $A$ to $B$ and gives the barrier of [L213](../analysis/L213-completiongate.md) in arbitrarily thin collars.

If the curve is locally a regular $C^1$ arc except at one point, every sufficiently small Jordan crosscut joining its two arms near that point meets the missing corners of the family on its side. Two distinct triples give hits, with forward gaps tending respectively to zero and one as the cuts shrink.

## Argument

L83 gives odd interior degree for one order. The unrestricted degree on each order vanishes by normalizing the side to $0,1$. Thus the exterior degree is its negative as in L131. Compact continuation in triple space gives a single component spanning the gaps on each side. Each gap end contains a connected family accumulating on the curve. At a lone tip the two ends must accumulate there, since a narrow cone of secants excludes the perpendicular legs elsewhere. A small opposite-arm crosscut separates that tip from a fixed missing point on each end in a disk chart.

## Scope

The proof does not separate the two missing corners or locate the three old corners on the kept arc. This argument neither chooses triples continuously nor estimates their primitive sums. The smooth two-crossing test in L213 retains its hypotheses.

[Proof, A300](../../experiments/square-peg/lab/notes/triplegate.md)
