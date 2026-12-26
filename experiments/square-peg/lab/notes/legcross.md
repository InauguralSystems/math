# A142 · Two lines through the missing corner

Status: Proof draft

A strictly exterior square completion at an endpoint of a hull chord has two possible sides along which to return to the boundary. In the exceptional case of [L163](gapreturn.md), the segment to the supported endpoint may stay entirely outside. We show that **the other side then supplies the needed return** for the order and labels selected below. A second point lies beyond the missing corner on that same line, on the same subarc of the gap.

## 1. Five points forced by odd D

Suppose $\Gamma$ has no inscribed square and $D$ in [L104](route.md) is odd. After a possible reflection take the positive traversal and one open gap $G$ off the hull boundary from $A$ to $B$. Write $K$ for the closed Jordan disk and $H$ for the closed pocket bounded by $\overline G$ and the hull chord $AB$. Use the coordinates of L163 with the hull above the chord, $A$ on the left.

There is a positive geometric square $V,S,Q,R$ such that
$$
         V\in\{A,B\},\qquad S,Q\in G,\qquad R\in\operatorname{int}H .
$$
For some $C\in\{V,Q\}$ one subarc of the gap has nonzero signed crossing counts on **both** parts of the directed line
$$
           C+t(R-C),\qquad 0<t<1,\qquad 1<t<\infty .
$$
In particular there are two distinct further points of $G$ on opposite sides of $R$ along the line, and the open segment $CR$ enters $\operatorname{int}K$. Of the five boundary points one is a support and four are in the same open gap. Replacing $R$ by a near hit gives an inscribed right trapezoid with parallel sides of lengths $t|R-C|$ and $|R-C|$.

For $C=V$ the subarc goes from one of $S,Q$ to the other hull endpoint. For $C=Q$ we can take $V=A$, in order $A,S,Q,B$ on the closed gap, and the subarc from $S$ back to $A$. In this case one can take both extra points strictly between $A$ and $S$ on the gap.

## 2. A signed calculation in the pocket

This part needs no square exclusion. Start with any square as above. At a boundary point $Z$ of a disk $F$, let $e_Z^F(X,Y)$ denote the lifted turn through $F$ minus the principal turn, in revolutions. Use the same convention with a strictly exterior pole. Put
$$
       h=e_R^K(V,S),\quad j=e_R^K(S,Q),\quad
       m_S=h,\quad m_Q=h+j,\quad e=e_S^K(V,Q).
$$
On a directed subarc count crossings of $CR$ by entries into the positive side, meaning the signed degree of $Z\mapsto\det(R-C,Z-C)$ at zero. Restrict to the indicated open segment or open ray. Write $n,f$ for the near and far degrees. For $T=S,Q$ we have the first two rows below. The third is for $V=A$ with $S$ preceding $Q$ on $G$.
$$
\begin{array}{c|c|c|cc}
 V&C&\text{arc within the closed gap}& n&f\\ \hline
 A&V&T\to B& 1+m_T&-1-m_T\\
 B&V&T\to A& m_T&1-m_T\\
 A&Q&S\to A& h-e&-h
\end{array}                                                        \tag{1}
$$
All the selected zeros are compact and relatively open in the full line zeros. The relevant arcs avoid $C,R$, and their ends are off the line. At an initial pivot $A$ in positive order with $e=0$, the near readings from $S$ on the two different arcs are **consecutive integers** $1+h,h$.

### Reading a crossing by winding

For the first two rows write $Z_0=T$ and for the last write $Z_0=S$. In each case
$$
                        n=e_{Z_0}^H(C,R).                         \tag{2}
$$
Join $C$ to $R$ by a path with open part in $\operatorname{int}H$ and close it by $RC$. Its winding at $Z_0$ is the right side of (2), since the straight return contributes the negative principal turn. At the final point of the indicated arc it is zero by support. The arc can meet the loop only on the open return segment. Crossing that segment from right to left relative to $C\to R$ decreases winding by one. Thus the initial winding minus the final one is $n$. For continuous data approximate the arc uniformly by a transverse polygonal path, keeping it disjoint from the first path and away from the segment endpoints. This preserves the degrees by isolation and the windings by compact separation.

If $n\ne0$, the segment $CR$ must enter the original open interior. Otherwise its open part would lie in $H$. Indeed it begins at $R$ in the pocket when read backwards, stays in the open convex hull, and the closed exterior there splits into relatively clopen pocket pieces by [L157 §1](pocket.md). The straight path $CR$ in $H$ misses $Z_0$ and has zero defect at it, contradicting (2).

### The two disks give different lifts

On the pocket boundary the positive direction along the gap is **backwards**. Measure angles at $R$ starting at zero towards $V$. Along the gap from $V$ to $T$ their lifted endpoint is
$$
         \alpha_T+2\pi m_T,\qquad \alpha_S=\pi/4,\quad\alpha_Q=\pi/2 .
$$
This arc is in $K$. To use the forward arc of the pocket instead, add a turn at $V=A$ and none at $V=B$. By [L144 §1](graphends.md) the forward increment about $R$ is $\pi$ plus the lifted turns at $V$ from $R$ to $T$ and at $T$ from $V$ to $R$ through $H$. With principal turns this sum is $\alpha_T$. The first defect vanishes by support. Hence (2) gives the first two near readings.

For the third row take the arc $Q\to V$ of $\Gamma$ avoiding $S$. Close it by a path from $V=A$ to $Q$ through $H$ avoiding $S$. The resulting loop winds once about $S$. Indeed the return may be deformed in the punctured disk to the chord $AB$ followed by the gap from $B$ to $Q$ backwards. Cancel the retraced arcs. The complementary arc from $B$ to $A$ followed by $AB$ encloses $S$ positively as in L163 §2. The lifted turn of the first arc is $\pi/2-2\pi e$. Thus
$$
   e_S^H(V,Q)=1+e,\qquad
   e_S^H(Q,R)=e_S^H(V,R)-e_S^H(V,Q)=h-e .
$$
Here the two principal turns from $V$ through $R$ to $Q$ at $S$ are both $-\pi/4$. This proves the last near reading.

### Counting beyond the missing corner

Put $\beta=\angle ARB\in(0,\pi)$. Starting toward $A$ at zero, the lift at $B$ along the gap is $\beta-2\pi$ since the gap closed by the chord winds negatively about $R$. Starting toward $B$ instead gives $2\pi-\beta$ at $A$. On the first two arcs of (1) count passages through $\pi$ modulo $2\pi$ from $\alpha_T+2\pi m_T$ to the respective endpoint value. The changes of the floor of $(\theta-\pi)/(2\pi)$ are $-1-m_T$ and $1-m_T$. These are the signed ray degrees since increasing argument crosses the directed ray positively. In the third row use the ray at $-\pi/2$ and the arc from $\pi/4+2\pi h$ to zero. The floor of $(\theta+\pi/2)/(2\pi)$ changes by $-h$. This proves (1).

## 3. Why one row gives both crossings

Use the nonzero exterior degree and pair of L163. At $A$ a target is required when $m_T\ne-1$, and at $B$ when $m_T\ne0$. If both targets are required at $A$, L163 gives a simultaneous return there, and the first row of (1) works. Otherwise one of the labels is $-1$. If both targets are required at $B$, take a simultaneous return there and use that label in the second row to obtain $(-1,2)$.

The remaining cumulative pairs $(m_S,m_Q)$ are $(0,-1)$ and $(-1,0)$. Any simultaneous return at the original endpoints suffices by the same two rows. Suppose there is none. We need an extra restriction in the transfer of L163 §3.

In the unflagged class of L163 §2, split the hits by cyclic order and the three triangle defects through $K$, one at each of $V,S,Q$ between the other two. These are locally constant on the compact hits. Each nonzero degree class contains a connected subset over the whole complementary arc of pivot positions by the clopen partition argument there. At either endpoint one target lies in $G$ and the other off $G$. The roles switch between endpoints. Hence each target reaches a support on that connected subset. All three triangle defects are therefore zero, including $e$.

This forces positive chronology $V,S,Q$. Indeed the forward argument increment about $S$ on $V\to Q$, read by inward limits, is $3\pi/2$ by L144 §1 since both acute principal turns contribute $\pi/4$ and their defects vanish. If that arc missed $S$ this would be the ordinary increment $-\pi/2$ by the zero defect at $S$. Thus the negative-order split $(-1,0)$ is impossible, since at $V=B$ it places $S$ in $G$ and $Q$ on the complementary arc.

For the remaining split retain positive chronology and the three zero defects throughout the clock triangle $B\le Q\le V\le A$ of L163 §3. Its first edge still has nonzero degree because the flagged classes vanish separately under these refinements. On the second edge, $Q=B$, any selected return with $V\in G$ has $S$ between $V$ and $B$. Reflect and reverse traversal as there, with new vertices the images of $Q,S,V,R$. Then $V'=A'$, the order is positive, $e'=0$, and $(h',j')=(-1,0)$. The third row of (1) gives $(-1,1)$, as desired.

If there is no such return on the second edge, it carries the entire nonzero degree for the reflected pivot in this refinement. Transport it as in L163 to the reflected final endpoint $B'$. Both cumulative labels are $-1$, so both targets are required. The second row gives $(-1,2)$. This proves §1.

## 4. The exceptional line in an example

In the [example](../LEGCROSS.md) take
$$
 V=A=(0,0),\quad S=(2,1),\quad Q=(1,3),\quad R=(-1,2).
$$
Here $h=-1,\ j=e=0$. The open segment $VR$ is disjoint from the curve. On the arc from $S$ back to $A$, the line $Q+t(R-Q)$ has two crossings, at $t=1/2$ and $8/5$. The first enters the negative side and the second the positive side. At $t=1/4$ the line is in the original interior.

For comparison with [Matschke, Theorem 1.3](https://arxiv.org/pdf/1001.0186#page=2), the polygon has width 11 and height 6. An enclosing annulus whose center is inside the curve and ratio at most $1+\sqrt2$ would have inner radius greater than $2.2$ and outer radius less than $7.5$. Its center would satisfy $-1.5<x<2.5$, $2.2<y<3.8$. For $x\le0$ use the point at that abscissa on the gap between $(-3,3)$ and $(0,3)$ through $(-1,4)$. Otherwise use $Q$. Both distances are less than $2.2$, impossible.

The example checks the local formula. It has squares. The two line readings still give no independent equality of the parities in L104.
