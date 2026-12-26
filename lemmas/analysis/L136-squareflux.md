# L136 · The same disk at four corners

Status: Proof draft

Depends on: none

## Statement

Fix a direction and a side length $r\ge0$. For a bounded measurable planar set $E$ let $A_4$ be the area of translations placing all four corners of the square in $E$. Let $A_3$ be the mean of the four analogous areas omitting one corner. The inside and complement fluxes defined in A113 §1 are respectively
$$
                      A_4,\qquad 2A_3-A_4.
$$
Their difference is half the area of translations with exactly three occupied corners. Both fluxes tend to $|E|$ as $r$ decreases to zero. For a closed Jordan disk the complement is the strict exterior.

## Argument

Differentiate the product of translated copies of one smooth function and integrate in side length. Translating all corners by the same velocity contributes zero. Averaging the three-corner motions over the omitted corner gives half the contraction of all four corners toward their center. The resulting overlap integrals pass to indicator functions by uniform bounds in terms of the $L^1$ error. Angular integration also gives an identity pairing the derivative of the indicator approximation with a field formed from the other three copies.

## Scope

This proof uses neither a square-peg theorem nor boundary regularity. The paired fluxes have well-defined limits. Individual derivative terms on rough boundaries need not converge. The identity has yet to distinguish the angular classes of L104.

[Full argument, A113](../../experiments/square-peg/lab/notes/squareflux.md) · [Independent edge and overlap calculations](../../experiments/square-peg/lab/SQUAREFLUX.md)
