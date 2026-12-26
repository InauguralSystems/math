# A140 · Three returns to the same open gap

Status: Proof draft

Suppose a Jordan curve $\Gamma$ has no square and $D$ in [L104](route.md) is odd. Then one open arc $G$ off the convex hull boundary must admit **all three pairs of returns** below. For the last pair we may have to exchange the two adjacent choices of pivot. The last test puts a right triangle on the arc and an endpoint, with the fourth corner strictly in the pocket between that arc and its hull chord.

## 1. Statement and conventions

Write $K$ for the closed Jordan disk. Use [L157](pocket.md) and [L158](lid.md), reflecting if needed, and traverse positively. Let $G$ go from $A=(0,0)$ to $B=(L,0)$, with $L>0$ and $\Gamma$ in the upper half-plane. Call the open pocket $E$. Take a positive geometric square
$$
          V,\quad S=V-iw,\quad Q=V+(1-i)w,\quad R=V+w .
$$
The pivot $V$ is a chord endpoint. Use a fixed pair
$$
 b=(h,j)=(e_R(V,S),e_R(S,Q))\ne(0,0),\qquad m_S=h,\quad m_Q=h+j.
$$
At a pole $R$ exterior to $K$ or on its boundary, $e_R$ measures the turn through $K$ minus the principal turn, in whole revolutions. Avoid the pole. The two principal turns here are each $\pi/4$ in radians.

Call a target $T=S,Q$ required at $A$ if $m_T\ne-1$ and at $B$ if $m_T\ne0$. Each is required at least once. There are separate witnesses as follows.

* **RS.** At each endpoint requiring $S$, take $R,S\in G$ with $Q$ strictly inside $K$. This is an exact clockwise quarter turn at equal radii about the endpoint.
* **RQ.** At each endpoint requiring $Q$, take $R,Q\in G$ with $S$ strictly inside $K$. This is a clockwise eighth turn with radial factor $\sqrt2$.
* **SQ.** At some endpoint take $S,Q\in G$ **together**, with $R\in E$. Here we allow a further reflection and reversal of traversal, with pair $(j,h)$ in that event. If an endpoint requires both targets, this assertion holds there in the original orientation.

Thus the first two tests concern boundary poles, and the third concerns a strictly exterior pole. A different square can realize each test. The proof uses only the nonzero degree in the middle chamber of L158 for this nonzero pair and the exclusion of squares.

## 2. Fill the pocket to compare orders

Write $J$ for the positive complementary arc from $B$ to $A$, endpoints included. The disk
$$
                     K'=K\cup\overline E
$$
has positive boundary $J$ followed by the chord $AB$. Indeed the two closed disks are glued along $\overline G$ by the pocket description in L157. Both $G$ and $E$ are interior to $K'$.

Let $V$ run along $J$. With signed distance $\delta$ positive inside $\Gamma$, put $(s,q,r)=(\delta(S),\delta(Q),-\delta(R))$. Use the compact selection from L158 §4 with these three numbers nonnegative, pair $b$ fixed and pole in the middle chamber. The cuts exclude escape, the pair excludes the hull chord, and the chamber stays a positive distance from $J$. By L157 §2 the plane degrees on the three faces
$$
     (r,s)=0,\ q>0,\qquad (q,r)=0,\ s>0,\qquad (s,q)=0,\ r>0
$$
are the same nonzero integer. They count the three types of hits before imposing the extra conditions on membership in $G$.

On each face retain
$$
                 e_V^{K'}(S,Q)=e_V^{K'}(Q,R)=0 .                 \tag{1}
$$
All four points lie in $K'$. These labels are locally constant by paths in a closed disk chart, and automatic at a support point since $K'$ is still in the original hull. Thus by homotopy this restriction preserves the degree along $J$.

Suppose a boundary target $T$ lies on $J$. Use $<$ for its order from $B$ to $A$. Then
$$
 e_T^{K'}(V,R)=
 \begin{cases}
     m_T   &\text{if }V<T,\\
     1+m_T &\text{if }T<V .
 \end{cases}                                                       \tag{2}
$$
In fact the argument increment about $R$ from $V$ to $T$ within $J$, in either direction as appropriate, is $\alpha_T+2\pi m_T$ with $\alpha_S=\pi/4,\alpha_Q=\pi/2$. That arc lies in $K$ and avoids $R$. On the positive boundary of $K'$ the forward increment equals this value plus $2\pi$ if $T<V$, since $R$ is interior. By [L144 §1](graphends.md) the forward increment is $\pi$ plus the lifted turns at $V$ from $R$ to $T$ and at $T$ from $V$ to $R$. The two principal turns sum to $\alpha_T-\pi$. The first has zero defect by (1), proving (2).

For each target on the curve record a flag only if it lies on $J$ and the right side of (2) is nonzero. Record separately whether it comes before or after $V$. Such a hit cannot reach a supporting line, in particular neither endpoint of $J$. It cannot meet $V$ either. Thus each flag is locally constant on the compact selected hits, including its absence. Every class with a nonempty vector of flags has zero degree. A flag for an earlier hit is impossible at $V=B$, and one for a later hit is impossible at $V=A$. This also works after separating the cyclic orders of boundary contacts since the points stay distinct.

The class without flags therefore carries the entire degree. At $V=A$ every required boundary target in this class lies in $G$, and likewise at $V=B$. This proves RS and RQ and the assertion about a common required endpoint in SQ. In fact for each face one connected component without flags spans $J$. Otherwise compactness and equality of components and quasi-components give a clopen partition separating the parameter ends, contradicting homotopy invariance on the part containing the first end.

## 3. Exchanging adjacent pivots

For SQ assume there is no simultaneous return at either endpoint, in either orientation with the specified pairs. Only the two splits in the first column remain. Write $+$ for positive chronological order $V,S,Q$ on $\Gamma$ and $-$ for $V,Q,S$. Here are the two choices of a closed clock triangle in $J$.
$$
\begin{array}{c|c|c|c|c}
(m_S,m_Q)&\text{order}&\text{triangle}&\text{first edge}&\text{second edge}\\ \hline
(0,-1)&+& B\le Q\le V\le A& V=A&Q=B\\
(-1,0)&-& B\le V\le Q\le A& V=B&Q=A
\end{array}                                                        \tag{3}
$$
On the first edge the endpoint pivot requires $S$. Hence all unflagged hits there, even with $Q$ initially allowed anywhere on $\Gamma$, have $S\in G$ and $Q\in J$ by our assumption. This forces exactly the order shown. The degree for that order is nonzero, even with all flags allowed, by §2. Condition (1) is automatic at that endpoint. For the stated order, any $Q$ in $G$ would put $S$ there too, between the pivot and $Q$ in the first row or between $Q$ and the pivot in the second. Thus restricting to $Q\in J$ keeps the full degree for this order.

In physical $Q$ coordinates the plane degree of $(s,q)$ at fixed $V$ becomes the scalar degree of $s$ on the boundary clock of $Q$. Indeed $w\mapsto Q$ preserves orientation and the second coordinate $q$ is homotopic to the inward collar coordinate near zero. Eliminate it by the product rule as in L157. In the triangle use the same scalar $s$ with
$$
             S=V+(1-i)(Q-V)/2,\qquad R=V+(1+i)(Q-V)/2 .
$$
Keep the chamber, pair and indicated chronology only. The selected zeros are compact and relatively open among the zeros. The cuts, chord and collapse are still excluded, and $R$ cannot reach $G$ by square exclusion. The diagonal misses the selection by separation from the chamber. At the other corner $V=A,Q=B$ would put $S$ below the chord, and $V=B,Q=A$ would put $R$ below it.

The scalar degrees on the two edges therefore agree up to sign. For continuous data isolate the selected zeros and regularize the scalar near them, also on the edges. The resulting oriented zero arcs have total signed boundary zero. Passing back preserves both local degrees. This argument requires no extension of the order labels away from the selected zeros.

On the second edge, allowing $V$ anywhere on $\Gamma$ adds no hits in this order. If $V\in G$, then $S$ lies between $V$ and $B$ in the first row or between $A$ and $V$ in the second, giving a simultaneous return with pivot $Q$. Indeed reflect and reverse traversal, taking the images of $Q,S,V,R$ in this new geometric order. The two pole defects become $(j,h)$ by reversing both the rays and the plane orientation. In this description the second edge now gives a nonzero full degree in the specified order at a fixed supported pivot, by the same collar argument with variable $V$.

Reflect the original chamber too and transport this degree along the reflected $J$. The argument of §2 applies since the cuts exclude precisely the same configurations after reflection. The new pair of cumulative labels is
$$
                    (j,j+h)=(-1,-1)\quad\text{or}\quad(1,0)
$$
in the two rows respectively. The reflected final endpoint requires both targets in the first case, the reflected initial endpoint in the second. Either gives the excluded SQ return. This proves the last assertion.

## 4. Earlier returns and the radial exception

At either endpoint one can also take $R\in G$ with **both** $S,Q$ strictly inside $K$ and the same pair. Indeed on the first face of §2 a positive local value of $s$ exists arbitrarily close to the selected hits with $r=0$. Otherwise, after eliminating $r$ by the boundary collar, pushing $s$ down by a small constant removes all the zeros of a nonzero degree. The strict other sign and the pair persist.

Close the forward arc $V\to R$ and its complement by straight segments. At either strict target $T$ their windings are respectively
$$
                            1+m_T,\qquad -m_T .
$$
For the second use L144 §1 on $K$. The winding is $e_R(T,V)+e_V(R,T)$, with the last term zero by support. The two windings add to one. Thus for every required $T$ the arc of the gap from the endpoint up to $R$ (read backwards from $B$) has $T$ strictly inside its convex hull and meets the ray from $T$ directly away from $V$. The closing segment misses that ray. In particular the endpoint requiring $S$ sees an earlier gap direction strictly below $\arg(R-V)-\pi/2$ in upper half-plane angles, by testing which side of the line $VS$ the arc reaches.

For SQ, the ray beyond $R$ away from $V$ meets $G$ by L157 §5. The opposite ray meets $G$ **before** $V$ too, with one possible exception. Indeed if the open segment $RV$ misses the curve, the whole ray past $V$ leaves the hull. Use the slit argument $(\theta,\theta+2\pi)$, $\theta=\arg(V-R)$, on $K\setminus\{V\}$. On $J$ the net increment around $R$ is $2\pi-\angle ARB>\pi$ since closing by $AB$ encloses $R$ positively. Thus the value at $V$ is the upper limit for $A$ and the lower limit for $B$. The rays to $S,Q$ have values $\theta+\pi/4,\theta+\pi/2$. A miss requires $b=(-1,0)$ at $A$ or $b=(0,0)$ at $B$, the latter excluded. In all other cases the first hit before $V$ lies on $G$ and gives the equal extension of [L162 §3](raypair.md) with all three other boundary contacts in that gap.

## 5. An exact check

The [example](../GAPRETURN.md) has $A=(0,0)$ and $B=(4,0)$. At $A$ the three readings give the same pair $(-1,0)$. For SQ take $S=(2,1), Q=(1,3), R=(-1,2)$. The segment $RV$ really does miss the curve before $V$. Yet this pair requires both targets at $B$, where neither RS nor RQ occurs. In the reflected orientation the only pairs found are zero. The modified polygon at the end of L158 passes both orientations of its strict hull test and fails the present test in both.

Here the open gap has intermediate vertices $(-2,1),(-3,3),(-1,4),(1,3),(2,1)$. The complementary arc from $B$ goes through $(6,1),(5,6),(-5,6),(-5,1)$ back to $A$. With one unit of clock per edge from $A$ the displayed examples on the cover have
$$
\begin{array}{c|cc|cc}
     & w_x & w_y & \text{first clock} & \text{second clock}\\\hline
RS &-1/5&18/5&17/5&29/5\\
RQ &-16/7&11/7&9/7&22/7\\
SQ &-1&2&5&4
\end{array}
$$
The clocks follow the order of the two letters. To reproduce the test take the gap's preimages under the affine maps $w\mapsto R,S,Q$. Intersect the two named paths, omitting the endpoints. Split overlaps at every edge end and every encounter with the boundary for the third sign, including the chord in the SQ test. On each intervening interval the sign is constant and on a strict interval the labels are constant too. This gives a finite rational test with a sample at each breakpoint and one per interval.

For comparison with [Matschke, Theorem 1.3](https://arxiv.org/pdf/1001.0186#page=2), the first polygon has width 11 and height 6. A generating annulus has outer radius at least $11/2$ and inner radius at most 3. At ratio at most $1+\sqrt2$ its inner radius would exceed $2.2$, and its outer radius would be less than $7.5$. Hence the center would satisfy $-1.5<x<2.5$ and $2.2<y<3.8$. Up to $x=1$ the gap has a point of height between 3 and 4 at that abscissa. For $x>1$ use $(1,3)$. Both distances are less than $2.2$, impossible.

These are necessary conditions for odd $D$ under square exclusion. They do not determine $S_{104}$ or prove the open parity comparison.
