# L157 · Counting squares from one exterior pocket

Status: Proof draft

Depends on: L104, L108

## Statement

Fix an open component $G$ of a Jordan curve off its convex hull boundary. At a boundary point $V$ outside $\overline G$, consider positive squares $V,S,Q,R$ with $S,Q$ on the curve and $R$ in the open pocket bounded by $G$ and its hull chord. Specify a nonzero pair of successive angle defects at $R$. The signed count in A134 changes along any closed arc of allowed $V$ by exactly the signed count of inscribed squares with the same pair and $R\in G$. This requires only the absence of selected inscribed squares at the two ends.

Under square exclusion, odd $D$ in L104 would force one pocket and one pair to have odd count at every such $V$, after a possible reflection. From the missing corner $R$ of each resulting contact, subarcs of $G$ span angles arbitrarily close to $315^\circ$. A whole quarter turn can be covered by a single subarc whose points admit no empty open $45^\circ$ cone.

## Argument

Normalize the signed distances at $S,Q,R$, with the last sign reversed, by their sum in the selected region. The degree can be computed at three different vertices of a triangle. The change is the degree before normalization with $V$ free to move. For the parity implication, a three-mark loop converts a side count of L104 into the first of the three degrees. A rectangle crossing in polar coordinates gives the subarcs.

## Scope

Odd $D$ also forces every positive ratio of these distances with $S,Q$ strictly inside and $R$ in the pocket. This gives tests on the bad diagonal contribution. Neither parity is decided in general.

[Proof and sign conventions, A134](../../experiments/square-peg/lab/notes/pocket.md) · [Fixed vertex checker](../../experiments/square-peg/lab/POCKET.md)
