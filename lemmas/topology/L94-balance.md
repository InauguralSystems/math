# L94 · The quarter-turn surface and a balance law on strict diagonals

Status: Proof draft

Depends on: L79, L87, L90, L91

## Statement

For each sign $\sigma=\pm1$, take ordered boundary pairs $U,D$ with $P=U-\sigma i(D-U)$ strictly interior. Compute the degree over $P$ on each connected component. In the absence of a distinguished positive cyclic inscribed square, vanishing of every degree for one sign is equivalent to vanishing for the other.

If both lists vanish there is a winding-one loop of boundary points $U$ with both $P,D$ strictly inside and $D=U+i(P-U)$. The diagonal degrees of L90 then satisfy a signed integer balance law supported on pairs of components joined by a diagonal with both remaining corners interior. Otherwise each sign has two fixed components of opposite degree covering the entire interior.

## Argument

Apply the separating-surface argument of L90 to the condition that $D$ is on the boundary. When all degrees vanish the graph of complementary regions is a tree. The exterior regions cannot carry winding by L87. A winding-one interior loop follows, and interchanging $P,D$ reverses the sign. On this loop count signed crossings of the fourth corner $Q=P+i(P-U)$ in the two coordinate systems using $P$ and $D$. Interchanging the diagonal endpoints reverses the degree sign. The two readings give the row and column totals, with a further angular cancellation on exterior excursions.

## Scope

Only one interior observer is needed for the degrees. Matrix incompatibility forces a distinguished square when at least one side list vanishes. No exclusion of the case with both side lists charged is obtained.

[Full argument, A71](../../experiments/square-peg/lab/notes/balance.md) · [Polygon checker](../../experiments/square-peg/lab/BALANCE.md)
