# L233 · Signed area with repeated visits to centered circles

Status: Proof draft

Depends on: L33, L34, L36, L37, L230

## Statement

Consider the Jordan arm of L37 with squared radius $r$ of bounded variation. Suppose the angular spread at equal squared radii at or above $u$ is $O(u^{-a})$. Before first reaching $1.01u$, suppose there are $O(u^{-b})$ disjoint full passages across $[0.65u,0.85u]$. For $a,b\ge0$ and $a+b<1$, a square-free arm is Liouville regular. The finite concatenation conclusion of L33 follows.

## Argument

Pair consecutive visits to each circle in the signed level integral, keeping the first visit when the count is odd. Closing a pair by either complementary circular arc bounds its change by one turn. This removes the return weight from the variation cost. To estimate the first hit, use L230 on actual crossings between successive comparisons, then the subdivision of L36 and the passage estimate of L37.

## Scope

The full statement localizes the spread and gives a summability version. The example in §6 passes the new test and fails the earlier weighted bounds. Arbitrary Jordan arms need not have bounded radial variation.

[Proof and example, A204](../../experiments/square-peg/lab/notes/signedcoarea.md) · [Exact signed integral checker](../../experiments/square-peg/lab/SIGNEDCOAREA.md)
