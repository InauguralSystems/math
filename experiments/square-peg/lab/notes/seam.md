# A97 · The order of collapse times

Status: Proof draft

## 1. The claim

Let $p$ be a Jordan traversal of period one, bounding the closed Jordan disk $K$ with interior $\Omega$. Suppose the trace $\Gamma$ has no inscribed square in any order. Consider geometric squares $U,P,Q,R$ in counterclockwise order with $U,P,Q\in\Gamma$ and $R\in\Omega$. Call a boundary corner $B$ **bad** if the directions from $B$ to the other three corners have real argument range greater than $\pi$ in the lift on $K\setminus\{B\}$. Such a lift exists because the punctured disk is contractible. Its additive constant has no effect on the test.

Let $\mathcal C$ be any connected family of these actual noncollapsed contacts, with a fixed choice of bad $B\in\{U,P,Q\}$ confined to a proper clock arc $I=(a,b)$ of length less than one. Lift the chronological times beginning at $B$ as
$$
 b_0=t\in I,\qquad b_0<b_1<b_2<b_3=t+1 .
$$
The assignment of the three geometric names to these clocks is fixed by connectedness. A type $i\in\{0,1,2\}$ limit is a sequence in $\mathcal C$ with $b_{i+1}-b_i\to1$ and $t\to t_i\in[a,b]$. All corners then collapse.

**Claim.** For every $i<j$ and every such pair of limits, $t_i\le t_j$. No path connectedness, accessibility of the limits, or nonzero degree is assumed.

In particular prescribe the forward gap $h$ from $B$ to either other boundary vertex $V$. Suppose $\mathcal C$ spans $0<h<1$, as obtained by degree continuation in [A95 §6](onegap.md) for $B=P$. Let $u$ be the least limiting $t$ as $h\to0$ and $l$ the greatest limiting $t$ as $h\to1$. Then
$$
                              l\le u .
$$
Indeed if $V$ has clock $b_k$, $h=b_k-b_0$. At either end injectivity and the geometry of a square imply simultaneous collapse, so on a subsequence exactly one chronological gap tends to one. At $h\to1$ its index is less than $k$, at $h\to0$ at least $k$.

## 2. Slit times

There is a dense set of times $c$ such that a contact with $B=p(c)$ bad cannot have arbitrarily small diameter. In any prescribed open arc choose a boundary point, take exterior points tending to it, and take a nearest point of $K$ to each exterior point. The nearest points belong to $\Gamma$ and converge to the chosen point, so eventually their times lie in the arc. At each nearest point there is a tangent exterior open ball. In a sufficiently small neighborhood an open cone with apex there and opening strictly greater than $\pi/4$ lies in the ball, with the apex omitted.

For a fixed such apex use a sufficiently small closed Jordan disk neighborhood in a disk chart of $K$. This means a closed subdisk containing a relative neighborhood of the apex in $K$ and contained in the neighborhood where the cone is empty. Removing the apex leaves the subdisk connected. Its direction lift is therefore confined to a real interval of length strictly less than $7\pi/4$. At any corner of a square the other three directions, up to rotation, are $0,\pi/4,\pi/2$. A real lift with range greater than $\pi$ has range at least $7\pi/4$ since the only gaps between consecutive directions on the circle are $\pi/4,\pi/4,3\pi/2$. This excludes badness for small enough contacts. Call these dense times and their integer translates **slit times**.

## 3. The disjoint readings

Work in the open ordered chord strip of pairs $(x,y)$ with $x<y<x+1$, drawn in coordinates
$$
                     (r,d)=(y,y-x)\in\mathbb R\times(0,1).
$$
Use the readings
$$
                 T_k=(b_k,b_{k+1}),\qquad
                 T_k^*=(b_{k+1},b_k+1).
$$
The second reverses the pair and takes the forward gap again. All images of $\mathcal C$ are connected. Their relative closures in the open strip still consist of noncollapsed contacts for the given reading. Indeed on a converging sequence the two given boundary points remain distinct. By compactness take a limit of the remaining corners. The fourth point cannot hit $\Gamma$ by square-freeness.

If $k$ is the diagonal pair $UQ$ in either order, $T_k$ and $T_k^*$ have disjoint relative closures. For the oriented diagonal $UQ$, the completions
$$
          U+\tfrac{1-i}{2}(Q-U),\qquad U+\tfrac{1+i}{2}(Q-U)
$$
are respectively on the boundary and in the interior. Reversal interchanges them. If $i,j$ are the two side pairs, $T_i$ and $T_j$ have disjoint relative closures. In fact the geometric directed sides $UP,PQ$ give opposite answers as to which of $A+i(B'-A)$ and $B'+i(B'-A)$ lies on the boundary, for a side $AB'$. The chronological order reads both geometric sides forwards or both backwards, which preserves disjointness.

## 4. Access to the two edges of the strip

For any one reading $F=(r,d)$ above suppose a sequence has $d\to0$, $r\to r_0$ and $t\to t_0$. Given any open bounded interval $J$ about $r_0$, there is a compact continuum in $J\times[0,\delta]$ from $d=0$ to $d=\delta$, for some $0<\delta<1/3$, whose points at positive height belong to the relative closure of $F(\mathcal C)$. The analogous assertion holds at $d\to1$ with $1-d$ in place of $d$.

Indeed as $d\to0$ all four corners collapse uniformly. This follows from uniform continuity of $p$ and the fixed length ratios of the square. Uniform continuity of the inverse circle clock gives $\operatorname{dist}(r-t,\mathbb Z)\to0$. Put $m=r_0-t_0\in\mathbb Z$. Choose slit times $c_-<t_0<c_+$ and $0<\eta<1/3$ so close and small that
$$
            [c_-+m-\eta,c_++m+\eta]\subset J .
$$
Take $\delta$ small enough that on $d<\delta$ the distance to the integers above is less than $\eta$ and $t$ cannot equal either slit time. Also require some member of $\mathcal C$ to have $d>\delta$. Thus the part $G$ given by
$$
              c_-<t<c_+,\qquad |r-t-m|<\eta
$$
inside $d<\delta$ is relatively clopen there. It contains the tail of the sequence.

The closure $M$ of $F(G)$ in the closed strip is compact in $J\times[0,\delta]$ and meets the lower edge. If no component met both edges of this band, compactness and equality of components and quasi-components would give a clopen part $M_0$ of $M$ containing every point at height zero and no point at height $\delta$. Its preimage in $G$ is nonempty by density. It is open in $\mathcal C$ since $G$ is open, and closed there since $G$ is relatively closed below $\delta$ and $M_0$ stays strictly below $\delta$. This contradicts connectedness. The crossing component supplies the required continuum. The same argument works at the upper edge.

Consequently two readings with disjoint relative closures cannot have their horizontal terminal order strictly reversed from bottom to top. Here is the detail allowing arbitrary accumulation elsewhere on the two edges. Choose small disjoint intervals around their two lower terminals and likewise around their two upper terminals, preserving the strict orders. Use the four continua just constructed. The two connected relative closures have disjoint open neighborhoods in the open strip, by normality. For each take the component containing that closure and join the inner endpoints of its two continua by a compact path therein. The resulting two compact connected sets are disjoint, including on the horizontal edges by the interval choices. In a large closed rectangle they join alternating boundary points, which is impossible. For instance thicken them slightly in the rectangle to disjoint connected relative open neighborhoods, draw arcs in those neighborhoods joining the specified boundary points with interiors in the open rectangle, and apply Jordan separation.

## 5. Applying the terminal order

Fix sequences of types $i<j$. At a type $k$ limit the clocks $b_0,\ldots,b_k$ tend to $t_k$ and the rest to $t_k+1$. Thus the horizontal coordinates in the two limits, sorted by edge, are
$$
\begin{array}{c|cc}
 & d\to0 & d\to1\\\hline
 T_i   & t_j & t_i+1\\
 T_j   & t_i+1 & t_j+1\\
 T_i^* & t_i+1 & t_j+1\\
 T_j^* & t_j+1 & t_i+2
\end{array}
$$
If $i$ is diagonal compare $T_i,T_i^*$. If $j$ is diagonal compare $T_j,T_j^*$. Otherwise compare $T_i,T_j$. Section 3 gives disjoint relative closures in every case. Since $|t_i-t_j|<1$, the strict inequality $t_i>t_j$ reverses the order in each comparison, contrary to §4. This proves the claim.

For a spanning family the order proved here leaves the possibility $l<u$. In that case every $t\in(l,u)$ is attained by the bad vertex by connectedness. The argument alone supplies no equality of the two limiting clocks.

## 6. Interlacing between distinct components

Use connected components of the **full** space of noncollapsed contacts $U,P,Q,R$ with the prescribed boundary and interior roles. From each of two distinct components take a bad vertex confined to an arc as in §1 and select limits of two distinct types. Suppose the two closed arcs are represented in a common clock interval of length less than one. Let $[a_1,b_1]$ and $[a_2,b_2]$ be the two intervals between the selected limits, in the order of §5. Then
$$
      a_1\le a_2\le b_1\le b_2
      \quad\text{or}\quad
      a_2\le a_1\le b_2\le b_1 .                                 \tag{2}
$$
In particular strict nesting and disjointness are both impossible.

For each component use the readings of the two selected types. Read sides only in the positive geometric directions $UP,PQ$, and a diagonal in both directions. Any side reading of one component has relative closure disjoint from all side readings of the other. For different roles this follows from §3. For identical roles the two given points determine the entire labelled contact, and components are relatively closed in the contact space. The same reasoning works for diagonals using the interchange in §3. All integer translates are allowed in these comparisons.

For limits $a\le b$ the two possible pairs of horizontal terminal coordinates, lower then upper, are
$$
                          (a,b),\qquad (b,a+1)                    \tag{3}
$$
up to simultaneous integer translation, by the table of §5. If both selected types are sides, the component supplies **both** pairs for sides, since the chronological direction agrees with both geometric directions or neither. Otherwise it supplies **both** pairs for diagonals and one for sides. Thus for a common kind of reading one component supplies both pairs and the other at least one. Use diagonals if both have them and sides otherwise.

Write $[a,b]$ for the interval supplying both and $[c,d]$ for the other. If the other reading gives $(c,d)$, comparison with $(a,b)$ excludes strict nesting. Comparison with $(b,a+1)$ and $(b-1,a)$ excludes $b<c$ and $d<a$, respectively. If it gives $(d,c+1)$, comparison with $(b,a+1)$ excludes strict nesting. Comparison with $(a+1,b+1)$ and $(a,b)$ excludes $b<c$ and $d<a$. Each exclusion is the strict reversal forbidden by §4. This proves (2).

## 7. A common time for all the projections

Take the marks of [A96](threeinside.md). Consider **every** contact component having a bad vertex and at least two distinct collapse types. This includes any connected family with a bad vertex spanning the full range of a directed gap, upon passing to its component. Indeed as the prescribed gap tends to zero or one, some chronological gap tends to one along a subsequence, and the two ends require different types. Badness, the gap of the bad vertex and chronology persist throughout the component.

All such bad vertices lie in one and the same gap of the marks. Otherwise choose two different gaps and lift their closures into a common interval of length less than one, possible since there are at least three supports. For distinct components (2) makes the two closed gaps meet. In the same component any collapse already gives a common time on the circle. Hence the gaps touch at a shared endpoint $s$, and each bad projection approaches it. By connectedness each covers a whole punctured prefix at $s$. Contacts there shrink uniformly as their bad vertex approaches the mark, since a noncollapsed limit would retain badness. This contradicts the two-arm cone argument of A96 §3.

In this single closed gap, choose one interval per component from any two distinct collapse types. Every pair of chosen intervals meets by (2), so even an infinite collection has a common time by compactness and the interval property. Each chosen interval lies in the closure of the bad projection by connectedness. In fact **every bad vertex of that component** has that interval in the closure of its projection, since all corners approach the same time at each collapse and all bad clocks are in the same gap. Thus the closures of all these bad projections have a common time. A common noncollapsed contact is not asserted.

This extends uniqueness to classes with only incident counts nonzero. For a nonzero degree take a connected family spanning the prescribed gap by the compact-slab continuation and nested limits of A95 §2, now varying that gap as in A95 §6.

## 8. All intervals for the right vertex

For bad $P$ alone we may also use the marks of A95 of width exactly $\pi/4$. Section 7 still works by the local cone test for $P$ in A95. Moreover **all** collapse intervals for bad $P$ intersect, even if we take several from one component.

To see this call the two pairs of (3) plus and minus, respectively. Let $x,z,y$ denote the geometric readings $UP,PQ,UQ$. Directly from §5 the possibilities are
$$
\begin{array}{c|cc}
\text{readings}&\text{first}&\text{second}\\\hline
 x,z &+&-\\
 x,y &+&+\\
 y,z &-&-
\end{array}
$$
Indeed in order $PQU$ the readings $z,y,x$ use $T_0,T_1^*,T_2$, and in order $PUQ$ the readings $x,y,z$ use $T_0^*,T_1,T_2^*$. Whenever one interval supplies $x$ and another $z$, compare those two. Otherwise both rows are $x,y$ or both are $y,z$, so compare $y$ to its transpose in the other row. In each case we compare opposite signs with disjoint relative closures even on a single component. The disjoint-interval comparisons of §6 now apply. Again compactness gives a common time. If one component has all three types, the intervals from types $0,1$ and $1,2$ must meet even for the least and greatest middle limits. Thus the middle limit is unique and is that common time.

In particular this works simultaneously for all the extremal $[l,u]$ of A95 §6, discarding its $u<l$ alternative. If there are any such intervals, every charged side component whose first projection is confined to this gap has projection closure meeting their common intersection. Indeed that closure is a closed interval there, meeting each $[l,u]$ by A95. Apply the interval property once more.

Even without confinement, if a bad-$P$ incident count is nonzero there are **two times meeting the closures of all charged side projections**. They are the $l,u$ of one particular spanning family and may coincide.

To see this prescribe the gap $h$ from $P$ to the other prescribed vertex $V$. On compact bands exhausting $0<h<1$, keep $P$ on the curve and push $V$ and the third boundary corner inside, as in A96 §1. In the residual use $p(t)$ and $p_\epsilon(t+h)$ for the prescribed pair. On each band choose a sufficiently small positive width to preserve the nonzero degree in $t$ and the third clock. Take the widths tending to zero, with isolating neighborhoods shrinking in distance to the selected contacts and keeping $t$ in the specified gap. The perturbed fourth corner stays inside.

Take connected compact crossings of the bands in these perturbed zeros. As in A95 §2 choose nested subcrossings on the smaller bands and take simultaneous Hausdorff limits there along a subsequence. On each fixed band the limits are actual selected contacts by isolation and the vanishing widths. Their nested union gives a family with one of the intervals $[l,u]$ above.

Every closed interval strictly inside $(l,u)$ admits a crossing with $P$ on the curve and all three other corners inside. Indeed on some fixed limiting band two $t$ values bracket the interval strictly. Their approximants lie on one connected perturbed crossing and still bracket it. Use the open set of permitted squares with real clock $t$ as in A96 §1, join by a path in its component and trim at the desired levels.

By A96 §2 no charged first projection for any of the six multipliers can have closure strictly inside $(l,u)$. For either side sign the complementary interval $(u,l+1)$ is already excluded by A95 §6 applied to this actual family. A connected closed projection missing both times would fit in one of these intervals. This proves the two-time assertion.


## 9. When two components must share an endpoint

There is a further restriction in §6. For a chosen pair of types call the two readings going between the strip edges **spans**, using the directions $x,z,y$ of §8. The remaining reading has both terminals on one edge. Call this an **arch**. The same separation argument in §4 applies to any four strictly alternating terminals on the boundary of a large rectangle, including terminals on the same edge. In particular an arch of one component cannot have a terminal of a span of the other strictly between its ends for readings of the same kind. This applies to every integer translate.

Suppose the two components have **no common endpoint**, hence strictly interlacing intervals $a<c<b<d$ by (2). Then they must have the **same** pair of spans, either $x,y$ or $y,z$, and opposite chronological orientations.

Indeed if one component supplies both side spans and the other a side arch, one terminal from those spans lies strictly inside the arch on its edge, allowing translations. Each edge has both endpoint times modulo one. If both supply two side spans, their diagonal arches can be put on the same edge by transposition. Their endpoints alternate for suitable translates, which is impossible. More explicitly, a chosen arch interval lifts one of the two arcs between its endpoint times. It contains one endpoint of the other pair strictly inside. Lift the second arch at that endpoint. Its other endpoint lies outside. This also excludes side arches on the same edge. So both have a side arch, on opposite edges. A side arch is on the lower edge for positive chronological order of the triangle and the upper for negative, by §3.

Here is the check that the pairs of spans must agree. Use bits with arithmetic modulo two. In each component write $s=0,1$ for the two possibilities in (3) for its side span. Write $h=0,1$ for the side arch interval being $[a,b]$ or $[b,a+1]$ up to translation, using $c,d$ in the second component. Write $e=0,1$ for the lower or upper edge of the arch. With subscripts in left-to-right order, avoidance of both arches requires
$$
             s_2=1+h_1+e_1,\qquad s_1=h_2+e_2.
$$
Indeed at edge $e_1$ the second span ends at $c$ if $s_2=e_1$ and $d$ otherwise, modulo one. Only $c$ lies in $(a,b)$. At edge $e_2$ the first span ends at $a$ if $s_1=e_2$ and $b$ otherwise, and only $b$ lies in $(c,d)$. Since $e_1+e_2=1$, we get $s_1+h_1=s_2+h_2$.

For spans $x,y$ this sum is zero. The second clock of the $z$ arch is the second clock of $x$ plus the forward gap of $z$, up to a fixed integer. This gap has the same limit at both ends. For spans $y,z$ the sum is one. The second clock of the $x$ arch is the second clock of $z$ minus the forward gap of $z$, again up to a fixed integer. This subtracts one at the upper terminal only, exchanging the two possible intervals. This proves the restriction.

The [order checker](../SEAM.md) constructs the readings and tests integer translates, returning an obstruction when these necessary tests fail. Neither the order nor a common limiting clock establishes the parity equality of [A81](route.md).
