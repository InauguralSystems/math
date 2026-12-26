# L83 · Interior contacts in a fixed traversal order

Status: Proof draft

Depends on: L12, L77, L81

## Statement

Let $A,B$ move on a positive Jordan traversal and complete the square by $D=A+i(B-A)$ and $C=B+i(B-A)$. Suppose the curve has no square in any order. Count contacts with $D$ on the curve and $C$ strictly inside, distinguishing whether $D$ lies on the forward arc from $A$ to $B$ or on its complement.

Exactly one of these two orders has odd contact degree, and the choice is the same at every forward gap and on every odd-winding loop of directed chords. A connected family in that order spans all gaps.

## Argument

The two signed degrees sum to the negative of the winding of the signed-distance pair for $D,C$. The proof also computes this integer from the six chronological orders of short squares on smooth approximations. The positive cyclic contribution is odd, the negative cyclic contribution is even, and the remaining correction is twice an integer. Each triangle order has three end degrees summing to zero.

## Scope

The fourth corner is in the actual open Jordan domain. A preferred lift of that interior as in L81 requires a separate test. On a polygon with squares, a comparison at one prescribed gap is still possible, and both orders can contribute odd degree there.

[Full argument, A60](../../experiments/square-peg/lab/notes/orders.md) · [Exact signed counts](../../experiments/square-peg/lab/ORDERS.md)
