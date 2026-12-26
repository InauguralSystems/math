# A124 · Three points at a prescribed scale

Status: Proof draft

Suppose a Jordan curve has no inscribed square in any order. Let $p$ be a positive period-one traversal. For three points $U,V,W$ in that order on a short interval write
$$
             b=|U-W|,\qquad M=\max(|U-V|,|V-W|).
$$
Thus $b$ is the base and $M$ the longer leg. Neither quantity uses the length or diameter of a subarc.

**Claim.** For every sufficiently small $s>0$ and **every** $\sqrt2<k\le3/2$, there is such a triple with
$$
 \sqrt2\,b<M\le k b,\qquad
 s\le M\le Ls,\qquad s\le k b\le Ls,\qquad
 L=k\sqrt{2(k^2-1)}.                                             \tag{1}
$$
The interval lengths in the clock tend uniformly to zero with $s$. Each triple has middle angle less than $45^\circ$. Indeed if the angle at $V$ were obtuse the base would be longest. Otherwise the sine rule gives $\sin\angle UVW\le b/M<1/\sqrt2$, with the collinear case immediate.

For any fixed $\lambda>2$, one can take the longer leg in **every sufficiently small band** $[s,\lambda s]$. The ratio $M/b$ can be chosen arbitrarily close to $\sqrt2$ from above in that band. These assertions follow by taking $k$ close enough to $\sqrt2$, independently for each $s$. One can instead prescribe a band for the base alone by replacing $s$ by $ks$ in (1).

## 1. Where the four points come from

Fix an interior point $o$ at distance $d$ from the curve. At side length $s<\sqrt2 d$ take the contacts of [L146](lengthbins.md) with $A,B,C$ on the curve, $D$ strictly exterior. Both exterior defects
$$
                  e_A^*(B,D),\qquad e_B^*(C,A)                     \tag{2}
$$
are odd on at least one contact. Indeed the $11$ entry is odd by L146 (3) if there is no square of side at least $s$.

Normalize by a positive rigid motion so that
$$
              A=(0,0),\quad B=(s,0),\quad C=(s,s),\quad D=(0,s).
$$
On $DC$ let $X$ be the first boundary point from $D$. Then $X=(u,s)$ with $0<u\le s$. This first point exists since $C$ is on the boundary. The open segment from $D$ to $X$ is exterior.

Take one interval of the traversal containing $A,B,C,X$, on which all directions from $o$, together with that of $D$, lie in an open semicircle. This is automatic at all sufficiently small scales. For a precise bound put
$$
 \omega=\sup_{|p(t)-p(t')|\le\sqrt2 s}\operatorname{dist}_{S^1}(t,t'),
 \qquad
 \Delta=\sup_{\operatorname{dist}_{S^1}(t,t')\le\omega}|p(t)-p(t')|.
$$
Circle distances are in laps. Both bounds tend to zero by uniform continuity of the traversal and its inverse. It suffices that $\omega<1/4$ and $\max(\Delta,s)<d$. Use the interval of radius $\omega$ about the time of $A$. It has width $2\omega$, and its image and $D$ lie in the open ball of radius $d$ about $A$. These choices work for every $k$ in (1).

## 2. A right trapezoid or a turn of at least three quarters

The following argument applies to **one contact** with odd defects (2) and the semicircle condition. It no longer requires any hypothesis about inscribed squares. In the chronological order of the chosen interval, at least one of these conclusions holds.

* **Trapezoid.** We have $X<A<B<C$ and $0<u<s$. The two parallel sides $XC,AB$ have lengths $s-u,s$ and the perpendicular side $BC$ has length $s$.
* **Turn.** In triangle $ABC$ or $ABX$, a chronological endpoint sees the arc joining the other two vertices make a net angular change of absolute value at least $3\pi/2$.

For boundary targets use the exterior defect of L145 §4 with the principal geometric angle subtracted, even when the targets are not square corners. The lifted change from $B$ to $X$ about $A$ can be extended along $XD$ in the closed exterior. The angles at $A$ from $B$ through $X$ to $D$ stay in one right angle. The corrections at $o$ add without a whole turn by the semicircle assumption. Consequently
$$
                       e_A^*(B,X)=e_A^*(B,D).                    \tag{3}
$$

For a chronological triangle $P<Q<R$ consider the exterior lifted changes about $P,Q,R$ from $Q$ to $R$, $R$ to $P$, $P$ to $Q$ respectively. Their sum is $-\pi$. Indeed using the forward secant lift $\beta$ from L146 §2, the interior changes are
$$
 \beta_{PR}-\beta_{PQ},\qquad \beta_{PQ}+\pi-\beta_{QR},
              \qquad \beta_{QR}-\beta_{PR}.
$$
For the two endpoints the boundary paths avoiding the pole use only the given interval, so the corrections about $o$ vanish. At the middle vertex the path from $R$ to $P$ avoiding $Q$ makes one extra positive lap about $o$, subtracting $2\pi$ from the interior change.

Both triangles in the turn test are nonobtuse. For $ABX$ use $0<u\le s$ and $(A-X)\cdot(B-X)=s^2-u(s-u)>0$. A nonprincipal increment at either chronological endpoint therefore has magnitude at least $3\pi/2$. If there is no such increment, all endpoint defects vanish. The three principal changes sum to $\pi$ for a positive chronological triangle and $-\pi$ for a negative one. Thus the middle defect in the indicated order is $-1$ in the positive case and zero otherwise.

Oddness at $B$ in $ABC$ now requires $B$ in the middle and positive orientation, hence $A<B<C$. By (3) oddness at $A$ in $ABX$ gives $X<A<B$. Reversing the target pair preserves parity. These orders exclude $X=C$, proving the alternative.

## 3. Choosing the leg and the base together

For fixed endpoints $U,W$, the maximum of the distances of a moving middle point to the endpoints is continuous. At either endpoint it equals the base $b$. We will use this observation on subintervals where one of the leg lengths reaches or exceeds the desired maximum. Since the target exceeds $b$, the resulting triple is strict.

**Trapezoid.** Start with $X,A,C$. The base is $s-u<s$ and the longer leg is $\sqrt2 s$. If necessary move $X$ along the arc toward $A$ to make the new base $b$ satisfy
$$
                       \sqrt2 s/k\le b<s .
$$
This is possible since the distance to $C$ reaches $\sqrt2s$ at $A$. Slide the middle point from the adjusted first endpoint toward $A$ to obtain $M=\sqrt2 s$. This proves (1) in this case.

**Turn.** Let $F$ be the pole and read away from it in the order $F,Y,Z$, reversing the traversal for this argument if needed. Put $a=|FY|$, $v=|FZ|$. Each of $a,v,|YZ|$ belongs to $[s,\sqrt2 s]$ by the coordinates of the two triangles. The arc from $Y$ to $Z$ meets the ray from $F$ opposite to $Y$ at some point $P$ since its angular change exceeds $\pi$ in magnitude. Write $r=|FP|>0$. Then
$$
                   |YP|=a+r,\qquad |PZ|^2\ge r^2+v^2             \tag{4}
$$
by the nonobtuse angle at $F$. In particular $F,Y,P$ are a collinear chronological triple whose middle point is beyond the segment joining the endpoints.

* If $r>\sqrt{k^2-1}\,v$, take endpoints $F,Z$. At $Y$ both legs are at most $\sqrt2s<kv$. At $P$ the second leg exceeds $kv$ by (4). Slide from $Y$ to $P$ to obtain $M=kv$ and $b=v$.
* If $s/k\le r\le\sqrt{k^2-1}\,v$, take endpoints $F,P$. We have $(k-1)r\le(k-1)\sqrt{2(k^2-1)}s<s$. Thus $a+r>kr$. Slide the middle point from $F$ to $Y$ to obtain $M=kr$ and $b=r$.
* If $r<s/k$, move $P$ back toward $Y$ until its distance to $F$ is $s/k$. Keeping this adjusted endpoint and $F$, slide the middle point from $F$ toward $Y$ to get $M=s$, since $a\ge s$. Here $b=s/k$.

These choices satisfy both bounds in (1). They also work after reversing the triple back into chronological order. This finishes the proof.

## 4. A sufficient condition with gaps between scales

Fix a clock window width $\tau>0$, $\lambda>2$ and $\eta>0$. If for a sequence $s_j\downarrow0$ there is **no** chronological triple in a window of width below $\tau$ with
$$
     s_j\le M\le\lambda s_j,\qquad \sqrt2<M/b<\sqrt2+\eta ,
$$
then the curve has an inscribed square. Indeed choose $k<\sqrt2+\eta$ with $L<\lambda$ and apply (1). The bands may be arbitrarily far apart. The same deduction works with $b$ as the scale using the rescaling after (1).

At a single scale with the two explicit bounds of §1, absence of the triples in (1) in windows of width at most $2\omega$ forces either a square of side exactly $s$ or a larger cyclic square. If there is no square at the cut, the absence excludes every contact with both defects odd. Hence $n_{11}=0$ and L146 (3) gives the larger cyclic square.

This test leaves the case of repeated violations on a general Jordan curve open. It does not give an independent proof of $S=D$. The [checker](../SHARPARC.md) takes one specified contact and constructs the three points in either geometric case.
