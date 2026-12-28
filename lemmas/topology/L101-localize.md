# L101 · The obstruction to crossing a boundary arc

Status: Proof draft

Depends on: L87, L90, L94, L97, L99

## Statement

Let $\Gamma$ have interior $\Omega$ and fix $\lambda\in\mathbb C\setminus\mathbb R$. For boundary points $B,T$ put $F(B,T)=B+\lambda(T-B)$. Call a connected component of $F^{-1}(\Omega)$ charged if the restriction of $F$ to it has nonzero degree over $\Omega$.

Fix a closed boundary arc. There is a continuous path along which $B$ crosses the arc from one end to the other, $L$ stays in $\Omega$ and the base point $T=B+(L-B)/\lambda$ stays off $\Gamma$ if and only if no charged component projects wholly into the open arc in its first coordinate. The point $T$ on the path may be interior or exterior.

On a square-free Jordan curve, a refined triangle class with a vertex confined to that arc and nonzero opposite and incident counts requires such a component. If every charged side component reaches some support in its first coordinate, the zero-defect side count is odd.

## Argument

In the real clock the complementary regions form a tree with an edge for each connected surface of hits. Each end slice meets a subtree. Disjoint subtrees force a separating surface entirely in the open slab and hence of degree one up to sign. Otherwise comparison along the crossing path isolates one of the two counts as in L99.

## Scope

The crossing may reverse in the boundary clock. The test allows charged components entirely above nonsupport arcs.

[Full argument, A78](../../experiments/square-peg/lab/notes/localize.md) · [Exact test](../../experiments/square-peg/lab/LOCALIZE.md)
