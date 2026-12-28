# L285 · When a prescribed side requires two rectangles

Status: Proof draft

Depends on: L282

## Statement

Fix a period-one parametrization. Orient the two prescribed edges of a rectangle in the same spatial direction. They have opposite signs if the parameter increment from start to end modulo one has a representative in $(0,1/2)$ for one edge and in $(-1/2,0)$ for the other.

Every regular $C^1$ Jordan curve admits two geometrically distinct rectangles satisfying this sign condition for each sufficiently small prescribed side. Their companion sides stay bounded away from zero. On an arbitrary Jordan curve, uniqueness of a rectangle with a marked pair of opposite-sign edges at a sufficiently small prescribed length requires an irregular vertex or a prescribed chord perpendicular to both endpoint tangents.

## Argument

Reversing the vectors and exchanging the chords preserves the local degree, while the total degree vanishes. Uniqueness would therefore give zero local degree. For two regular chord records this allows a local rigid motion separating them, contradicting the stable existence test in L282.

## Scope

At a square the two choices of marked parallel edges count separately if both have opposite clock signs. The unconditional test allows all selected rectangles to involve irregular vertices.

[Proof, A256](../../experiments/square-peg/lab/notes/chorddegree.md)
