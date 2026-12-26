# L96 · Staggered peaks and the need for an actual third contact

Status: Proof draft

Depends on: L89, L93

## Statement

Use the separated arms and pointed tips of L89. In the absence of a positive cyclic square, at one fixed tip the following holds at every normalized horizontal distance $0<R<1$ from that tip.

Take the first hits on the two arms at distance $R$, reading each arm away from the tip. Write $u,v$ for their absolute heights above and below the chord. If $v$ is at least every previous lower depth, the upper prefix must contain a point of height at least $u$ at distance in $[R-u-v,R-u)$. The same holds on exchanging the arms.

## Argument

Use the family of L93 with the third contact on the upper arm. Its exit from the product of the two prefixes cannot occur through the lower face, since that would force a point strictly inside the prefix hull at depth at least $v$. The upper exit determines the third contact's horizontal distance and height, giving the stated inequalities. The other family gives the reflected test.

## Scope

A73 gives continuous arms that pass all the individual numerical comparisons of A66 and all the simultaneous comparisons of A70 at both tips. The narrow slab excludes both tips. The example also admits disjoint increasing paths of pairs with the added points strictly inside the separate prefix hulls. This identifies a limitation of replacing the required arm contacts with convex constraints.

[Full argument, A73](../../experiments/square-peg/lab/notes/stagger.md) · [Exact interval checker](../../experiments/square-peg/lab/STAGGER.md)
