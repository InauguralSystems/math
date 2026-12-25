# L141 · The degree at every small side length

Status: Proof draft

Depends on: L13, L140

## Statement

For a Jordan curve without inscribed squares, fix any sufficiently small side length. Count squares $X,Y,H,R$ with $X,Y,H$ on the curve and $R$ strictly outside. Use signed degree in the two coordinates of $X$ and the direction of $XY$. Weight each contact by the winding about $Y$ of a short exterior path from $X$ to $R$ closed by the straight return.

The unweighted sum is zero. The weighted sum recovers the total integer of L140 and is odd. The individual angle counts are recovered separately by summing the fixed-length degrees above each winding threshold. The same readings must persist at every sufficiently small length.

## Argument

Fix a target in the open simplex of L140. Cut its inverse image by two consecutive half-integer levels of the lifted angle and by the prescribed size. The oriented boundary count gives a difference of neighboring degrees on the size face. Taking the first moment recovers the full integer. Across a band of lengths with squares, a separate identity computes the change from the indices of the labelled squares in the band.

## Scope

No marked point is needed in the small-length identity. With an optional interior point of depth $b$ a separate calibration gives an explicit test. If the radial weighted sum is even at a regular length $\ell<2b$, L13 gives a square of side at least $\min(\ell,\sqrt2 b)$ together with the large-square alternative. Proving the necessary evenness in general remains open.

[Full proof, A118](../../experiments/square-peg/lab/notes/smallturn.md) · [Fixed-length and band checks](../../experiments/square-peg/lab/SMALLTURN.md)
