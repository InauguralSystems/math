# A76 · A quarter turn pairs the two leg counts

Status: Proof draft

Let $p$ be a positive Jordan traversal, with trace $\Gamma$ and bounded domain $\Omega$. Assume there is **no square in any order**. Suppose a circle map $f$ of nonzero degree and continuous $L,T$ on that circle satisfy
$$
 B=p(f(w)),\qquad L,T\in\Omega,\qquad T=B+i(L-B).                 \tag{1}
$$
The other sign amounts to swapping $L,T$. This is the interior alternative in [A71](balance.md). In particular (1) holds under our assumption if either list of side component degrees vanishes identically.

Use the positive geometric order $U,P,Q,R$ of [A72](prism.md). At the contacts $U,P,Q$ are on the boundary and $R$ is interior. Use the full [A74](bridge.md) label
$$
 F=(H,a,b,c,d,n,g)
$$
with $H$ the strict diagonal component on the inward push and $g=0,1$ for the two respective chronological orders $UPQ,UQP$. Use signed counts at the prescribed directed gaps $x=UP,z=PQ,y=UQ$.

**Pairing.** For every such label,
$$
                y_F=0,\qquad x_F=-z_F.                            \tag{2}
$$
If $x_F\ne0$, one connected family of actual contacts in the closure of $H$ spans **both** directed leg gaps. The count $x_0$ for the zero side defect tuple of A74 is odd. In particular a fixed strict side component of zero defects supports spanning families for every continuous prescription of the interior depth ratio.

## 1. Separating the diagonal end

Truncate the chronological gap simplex at successive gaps at most $1-\eta$, as in A72. Use the time of the right vertex $P$ as circle variable and replace it by $f(w)$. At a true contact $P=B$. Write the chronological order as $P,V,X$ and their lifted times as $s<v<t<s+1$. Match $Q$ with $L$ and $U$ with $T$, calling the matches $V',X'$ respectively. The identities $U-P=i(Q-P)$ and (1) show that
$$
     k=\frac{\Delta_{V'}(s,v)-\Delta_{X'}(s,t)}{2\pi}
$$
is a continuous integer on the pulled-back contact locus. Here $\Delta$ denotes the argument increment about the indicated observer. Indeed the ratios of final to initial vectors have the same phase. The two matches switch together under reversal of chronological order.

As $PV,VX,XP$ respectively tend to a full lap, the values are eventually
$$
                          0,\quad -1,\quad 0 .
$$
This is [A64](circuit.md) §1 with both indicators one. Compactness gives uniformity since both observers have positive clearance. The middle end tests $y$, in one order via its complement.

First take the inward collar equation of A72 without the extra integer. At each face the degree for $F$ on the pullback is the original degree times $\deg f$. In coordinates given by the time of $P$ and a split of the remaining gap this follows by homotoping $f$ to a covering, as in A64. The changes from A72's face coordinates have the same orientation signs on both domains, including on the face where $P$ is the missing point. The refinement by $H$ is isolated at any sufficiently small positive collar width. The other labels are isolated first on the compact zero-width locus as in A74 §3. The homotopy only pulls back these same isolated sets.

Now impose $k=-1$ at zero width. Its relatively clopen part is compact on the truncation. Separate it from the remaining contacts by open neighborhoods and use these neighborhoods for the small positive collar counts. This step requires no integer formula on a pushed triangle. All sufficiently small positive widths keep the entire diagonal face contribution and neither leg face contribution, by the end values and compactness. Boundary degree gives $(\deg f)y_F=0$. This proves (2) by A72. The same argument works for any additional locally constant contact labels isolated as in A74.

## 2. A single family

Choose $\eta_0$ small enough that $k=0$ excludes the closed cap at the diagonal end of width $\eta_0$. On each truncation with $0<\eta<\eta_0$ keep $k=0$ and the specified label at a sufficiently small positive collar width. The two leg faces carry opposite nonzero degrees. Some connected component of the compact retained solution set meets both. Otherwise the compact sets on the two faces are separated by a relatively clopen partition, by equality of components and quasi-components in a compact metric space. Boundary degree on the part meeting just the first face is impossible.

Take a Hausdorff limit as the width tends to zero. This gives a compact connected set joining the same faces at actual contacts with $(U,Q)\in\overline H$ and the specified remaining labels, still away from the diagonal cap. For a sequence of nested truncations exhausting the open simplex, take nested subcrossings on the smaller truncations. Concretely, on a larger crossing use the difference of the two successive leg gaps or, more directly, clip off the two disjoint open leg caps of the smaller truncation. A component of the remainder meets both cuts. Otherwise a clopen partition as above extends across the two removed caps by attaching each to its own side, disconnecting the original crossing. Diagonal Hausdorff extraction on each fixed truncation preserves nesting, both face incidences and connectedness. The union of the limits is connected. Each successive leg gap approaches both zero and one along it, hence so does its complement. Projection forgets $w$ and gives the claimed family.

## 3. Integer pairing away from the origin

Write $x[\lambda]$ and $z[\lambda]$ using their own side tuple readings in A74 (5). For $g\in\{0,1\}$ and $n\in\mathbb Z$ with $(g,n)\ne(0,0)$,
$$
              x[(0,0,g,n)]=x[(-g,n-g,0,0)].                      \tag{3}
$$
These are the only possible nonzero contributions off the origin.

Indeed on a contributing class $x_F=-z_F\ne0$. If $G$ of A74 fails, that is, $n=a=c+g$ fails, then $P$ cannot be supported. The support alternatives for the two legs require $a=b=c=d=0$. The two tuples in (3) are exactly its $x,z$ readings in order. If $G$ holds, the $x$ reading ends in two zeros and the $z$ reading starts with two zeros. Thus at the first tuple only failures of $G$ contribute to $x$, and at the second only failures of $G$ contribute to $z$. Their signed totals cancel by (2), since the displayed parameters are recovered uniquely from either tuple.

The scalar minimum argument of A74 gives $z[\lambda]=-x[\lambda]$ for every tuple. This proves (3) and also excludes all remaining off-origin tuples. Consequently
$$
          x_0=W-2\sum_{(g,n)\ne(0,0)}x[(0,0,g,n)]
$$
with $g=0,1$ and only finitely many nonzero summands. The oddness of $W$ and A74 §4 give the result.

The [exact test](../RIGHTLOOP.md) exhibits a pentagon where summing the two diagonal counts loses the obstruction from (2). The argument does not force (1) or exclude the remaining leg pairs.
