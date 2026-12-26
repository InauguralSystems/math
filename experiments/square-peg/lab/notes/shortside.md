# A106 · One radius at each tip

Status: Proof draft

Take a positive Jordan traversal of period one with two distinct marks $P,Q$. Write $I$ for the open arm from $P$ to $Q$ and $J$ for the open arm from $Q$ to $P$. At each tip $T=P,Q$ assume the whole curve lies in a sector of aperture $0<\alpha_T\le\pi/2$ with vertex $T$, and no two rays from $T$ to other curve points are perpendicular. The latter is automatic if the aperture is strictly less than $\pi/2$. It concerns **all radii**. Section 5 treats the case of perpendicular rays separately.

**Claim.** At each tip $T$ choose **one** radius $0<R_T<|P-Q|$. Assume that for all $X\in I$, $Y\in J$,
$$
 \left.
 \begin{aligned}
   \max(|X-T|,|Y-T|)&=R_T\\
   \min(|X-T|,|Y-T|)&\ge R_T/\sqrt5
 \end{aligned}
 \right\}
 \quad\Longrightarrow\quad
 \angle XTY\ \ge\ \delta_T:=\operatorname{arccot}(1+\cot\alpha_T).
                                                                    \tag{1}
$$
Here the inverse cotangent has values in $(0,\pi/2)$ on positive arguments. Then there is a positive cyclic square with **two consecutive vertices on each open arm**, with at least one vertex at distance $\ge R_T$ from each tip $T$. The vertex may differ for the two tips.

One endpoint of the pair tested in (1) must be exactly on the chosen circle. There is no requirement at smaller scales inside the inner disk, apart from the global support assumptions. The arms need not lie on opposite sides of the line $PQ$. They may backtrack arbitrarily, even at the tips. The threshold is at most $45^\circ$ and at aperture $2\arctan(1/2)$ it is $\arctan(4/7)$.

The geometric estimate of §3 is sharp for an observer and a rectangle. No sharpness is claimed for the square theorem.

## 1. The forced rectangles

First suppose there is no square at all in the indicated two-arm order, regardless of the two radii. We will show that a connected family of positive nonsquare rectangles
$$
        A,B\in I,\qquad Y,Z\in J
$$
in that clock order, with $|AB|>|BY|$, spans the full range of the sum of the two gaps across the tips. In particular at one fixed tip there are arbitrarily small such rectangles. The proof uses neither a graph hypothesis nor an approximation of the traversal.

Normalize $P=p(0)=0$, $Q=p(\tau)=1$ by a direct similarity. Let
$$
 0<s_A<s_B<\tau<s_Y<s_Z<1,\quad
 b=s_Y-s_B,\quad d=1+s_A-s_Z,\quad v=b+d.
$$
Use the vectors $e=B-A$, $f=Y-B$, $g=Z-A$. At fixed $0<v<1$ use the three real equations
$$
       e\cdot f=0,\qquad e\cdot g=0,\qquad |f|-|g|=0               \tag{2}
$$
on the open set where
$$
       \det(e,f)>0,\qquad \det(e,g)>0,\qquad |f|<|e|.
$$
Thus $f=g$ and these are exactly the claimed rectangles. For the degree one may use three of the clocks, eliminating the fourth by the linear constraint on $v$. We work modulo two.

On every compact band in $0<v<1$ the chosen zero locus is compact inside this open domain. Indeed on limits $f=g$, and if either vector vanishes then $B=Y=Q$ and $A=Z=P$, giving $v=0$. If $e$ vanishes, so does $f$. Consequently the determinant signs stay strict. A rectangle with a corner at a tip is impossible by the assumption on perpendicular rays. No two consecutive clocks can coincide, and equality of the two side lengths would give a square of the stated type. This proves compactness. The degree of (2) is therefore constant as $v$ varies, by homotopy on isolating neighborhoods.

## 2. Degree near the two separated tips

If $v$ is small, $B,Y$ are uniformly close to $Q$ and $Z,A$ to $P$, so $e$ is uniformly close to $(1,0)$, and $|f|,|g|$ are small. Use $b\in(0,v)$ and two fractions $r,s\in(0,1)$ as coordinates,
$$
 \begin{aligned}
 s_B&=\tau-(1-r)b,&s_Y&=\tau+rb,\\
 s_Z&=1-(1-s)d,&s_A&=sd,\qquad d=v-b .
 \end{aligned}
$$
The substitution is a homeomorphism of the open boxes for $v<\min(\tau,1-\tau)$.

In the first two equations and the determinant selections move $e$ linearly to $(1,0)$. At a selected zero $f=g$ throughout this homotopy. No solution can escape at $b=0$ or $d=0$, since then both would have to be zero. To check the other faces, the dot product of any two nonzero vectors pointing from the same tip to the curve is strictly positive. At the four faces the two vectors $e$ and $(1,0)$ therefore have dot products with $f=g$ of the following same strict signs,
$$
\begin{array}{c|c|c}
 \text{corner at a tip}&\text{form of }e&\text{sign}\\ \hline
 B=Q & Q-A & -\\
 Y=Q & Q-Z & +\\
 A=P & B-P & +\\
 Z=P & Y-P & -
\end{array}
$$
Here $e=Y-Z$ follows from $f=g$. For example when $Y=Q$ the vectors are $Q-Z$, $Q-P$ and $f=Q-B$. All point toward $Q$. This argument also handles a nonuniformly strict aperture at a right sector.

We now have $f_x=g_x=0$, $f_y,g_y>0$. Deform $|f|-|g|$ linearly to $b-d$. The two functions have the same strict sign at either end of the $b$ interval. The four faces in the table remain excluded by the strict horizontal components, using the vector based at the affected tip. Thus the last equation now sets $b=d=v/2$, with unit degree.

Each remaining one-dimensional test has odd degree. For $f$ use the continuous real lift $\beta_{ST}$ of the forward secant direction, with second time less than one lap ahead, as in [A102 §1](halfturn.md). It satisfies $\beta_{TS^+}=\beta_{ST}+\pi$ for $S<T<S^+$. For all $T$ on the positive lap from $Q$ the angles $\beta_{QT}$ lie in one translate of $(\pi/2,3\pi/2)$, since every other point is strictly to the left of $Q$. As $r$ goes from zero to one the argument $\beta_{BY}$ starts at $\beta_{Q B^+}-\pi$ and ends at $\beta_{QY}$. Hence, up to a common whole turn, it starts in $(-\pi/2,\pi/2)$ and ends in $(\pi/2,3\pi/2)$. The count of vertical upward directions is odd. For arbitrary backtracking this follows by homotopy of the real angle path relative endpoints to the affine one, retaining nonzero length.

For $g$ use $\beta_{ZA^+}+\pi$ and the lap starting at $P^+$ of clock one. As $s$ goes from zero to one, the starting value is $\beta_{P^+ Z^+}$, and the ending value is $\beta_{P^+ A^+}+\pi$. All forward angles based at $P^+$ lie in one translate of $(-\pi/2,\pi/2)$. This gives the same odd count. The product degree of (2) is therefore one.

On every compact band the compact solution locus has a connected component meeting both end fibers. Otherwise a clopen partition separating them contradicts constancy of the restricted degree on the part meeting just one end. Take nested connected subcrossings and diagonal Hausdorff limits as in A102 §5. This gives a connected spanning family.

As $v\to1$ the two along-arm gaps shrink, hence $|e|\to0$, and $|f|<|e|$ forces all four points together. They must cluster at a common tip since the two closed arms intersect just at those two points. After taking a subsequence fix that tip $T$. The two short sides $AZ,BY$ each have one endpoint on each branch near $T$. In fact define $M_T=\max_{W\in\{A,B,Y,Z\}}|W-T|$. As $v\to0$ we have $M_T\to |P-Q|$ at both tips. At the tip of the collapsing subsequence $M_T\to0$ as $v\to1$ along it. Thus $M_T$ takes every intermediate value on the family at that tip.

## 3. The short-side estimate

Suppose a rectangle has long side one and short side $h\in(0,1]$. Let $T$ be an observer distinct from its corners, from which the four corners are seen in a sector of aperture $\alpha\le\pi/2$. At least one of its two sides of length $h$ subtends an angle $\delta$ satisfying
$$
                 \cot\delta\ge \cot\alpha+1/h,                     \tag{3}
$$
and the distances to the endpoints of that same side have ratio between $1/\sqrt5$ and $\sqrt5$. Zero subtended angles may be read with infinite cotangent.

Put the rectangle at $[0,1]\times[0,h]$. Use whichever vertical side is farther in horizontal projection. **This side contains a corner farthest from the observer among all four corners**, since at each of the two heights it contains a farthest corner at that height. Write $A,B,Y,Z$ for bottom left, bottom right, top right, top left. By reflection there are three cases.

* If $T=(-p,y)$ with $p\ge0$, $0\le y\le h$, necessarily $p>0$. Use $BY$. The difference between its cotangent and that for $AZ$ is
$$
 \frac{(p+1)^2-y(h-y)}{h(p+1)}
       -\frac{p^2-y(h-y)}{hp}
 =\frac1h+\frac{y(h-y)}{hp(p+1)} .
$$
The near angle is at most $\alpha$, proving (3).
* If $T=(-p,-q)$ with $p,q\ge0$, compare $BY$ to the angle $BTZ$. Subtracting its cotangent from that of $BY$ gives
$$
 \frac{(p+1)^2+q(q+h)}{h(p+1)}
 -\frac{p(p+1)+q(q+h)}{q+h(p+1)}
 =\frac{(q+h)((p+1)^2+q^2)}{h(p+1)(q+h(p+1))}
 \ \ge\ \frac1h .
$$
* Otherwise $T=(x,-q)$ with $0<x<1$, $q>0$. Indeed the observer cannot be inside the rectangle or in the interior of a side. Put $m=\max(x,1-x)$. The angle $ATB$ is at most $\pi/2$, so $q^2-m(1-m)\ge0$. On the farther vertical side,
$$
 \cot\delta-\frac1h
   =\frac{q^2-m(1-m)}{hm}+\frac qm
   \ \ge\ q\ \ge\ \cot\angle ATB .
$$

For the distance ratio, in the first case its square is at most two. In the two other cases let $m$ be the horizontal distance to the farther vertical side, so $m\ge1/2$ and $q^2+m^2\ge1/2$. The squared ratio of larger distance to smaller is at most
$$
            1+\frac{2q+1}{q^2+m^2}\le5 .
$$
For $q\le1/2$ use $q^2+m^2\ge1/2$, and for $q\ge1/2$ use $m^2\ge1/4$ and $4q^2\ge2q$. This completes the estimate. In (3) equality is attained for the farther side when $T=(-p,0)$ with $p>0$ and $\alpha=\arctan(h/p)$.

For the rectangles of §2, $h<1$ after normalization. Thus (3) forces $\delta<\delta_T$ on a short side with the indicated distance ratio and with the larger distance equal to $M_T$. Taking $M_T=R_T$ on the spanning family at the tip found in §2 contradicts (1). This proves existence of a square in the claimed order.

For the stronger localization, suppose there is no such square with $M_T\ge R_T$ at both tips. Repeat the degree calculation of §§1–2 on the part with $M_T>R_T$ at both tips. No selected rectangle can have equality at either cutoff by (1) and (3). By the supposition no square can be a limit on this closed part. Near $v=0$ the whole degree is retained since all four vertices approach the two separated tips. Thus the restricted degree is one throughout $(0,1)$. But as $v\to1$ any sequence of these rectangles would have a subsequence collapsing at one tip as above, impossible with its cutoff. This proves the localization, even when other squares occur elsewhere.

## 4. Smaller apertures, cusp estimates and separate arm hulls

One may use in (1) any aperture $\alpha$ containing the rays to the part **inside the closed tip disk** $\overline B(T,R_T)$. The original global support assumptions still apply in §§1–2. All four vertices of a rectangle tested at $M_T=R_T$ lie in the smaller sector, which is enough for §3.

Moreover at each pair of (1) one may replace its angular conclusion by **either** that conclusion or
$$
           \angle XTY+\arctan(1-\lambda)\ \ge\ \alpha,\qquad
            \lambda=\min(|X-T|,|Y-T|)/R_T .                       \tag{4}
$$
This second test allows the angles to narrow towards a cusp. To prove it, at the far short side divide by the outer radius and put the observer at the origin. After an isometry name the endpoints
$$
                   U=(1,0),\qquad W=\lambda(\cos\delta,\sin\delta)
$$
with $\delta=\angle XTY$ in $[0,\pi/2)$. The long side based at $U$ must have negative horizontal component because its other endpoint is in the closed unit disk. Hence $\delta>0$ and the other endpoint is
$$
 V=(1-s\lambda\sin\delta,-s(1-\lambda\cos\delta)),\qquad
 s=\text{long length}/\text{short length}>1 .
$$
The first coordinate of $V$ is positive by the tip assumption. The directions of $W,V$ are on opposite sides of that of $U$, so
$$
 \alpha\ge\delta+\arctan\frac{s(1-\lambda\cos\delta)}
                                  {1-s\lambda\sin\delta}
        >\delta+\arctan(1-\lambda).
$$
This excludes (4).

For example suppose near a tip the two branches at distance $r$ lie at polar angles $\pm r^k$ in a fixed frame, $k>0$. For small $R=R_T$ the local aperture is $2R^k$. The deficit between the aperture and the pair angle is $R^k(1-\lambda^k)$. On $1/\sqrt5\le\lambda\le1$ this is bounded by $C_k R^k(1-\lambda)$ by the mean value theorem. Since $\arctan t\ge t/2$ on $[0,1]$, (4) holds for sufficiently small $R$. Only the indicated annulus and the aperture of the inner disk enter this verification. The inner portions may fold arbitrarily within that aperture.

There is also a convex test which may be combined pair by pair with the preceding ones. At a pair $X\in I,Y\in J$ on the left side of (1), set $D=Y-X$. Require that for each of the two signs at least one inclusion fails in
$$
 X\pm iD\in\operatorname{conv}(\overline I\cap\overline B(T,R_T)),
 \qquad
 Y\pm iD\in\operatorname{conv}(\overline J\cap\overline B(T,R_T)).
$$
Indeed the actual rectangle would have other corners $X\pm isD$, $Y\pm isD$, with a common sign and $s>1$. Their corresponding unit translates lie on the segments joining the two corners of each arm. It suffices to exclude simultaneous extension of the two translates beyond scale one along the same rays. Again it suffices to exclude the pair by any one of the available tests.

## 5. Closed right sectors

There is a useful extension of the main claim with (1). At the two tips keep the closed sector bounds $\alpha_T\le\pi/2$ but **allow perpendicular rays**. Then the conclusion holds with $A,B$ on the closed first arm and $Y,Z$ on the closed second arm, still in strict cyclic order and with $M_T\ge R_T$ at both tips. If neither tip has two perpendicular rays to points of the same positive radius the result is on the open arms, since a square at that tip would give just such a pair.

Normalize to $P=0,Q=1$. Approximate the given traversal uniformly by embeddings fixing both tips and satisfying the strict dot product condition of §2. If every other point has $0<x<1$, replace $y$ by $(1-\epsilon)y$. Indeed the horizontal components of any two nonzero rays from a tip have positive product and any negative vertical contribution decreases in magnitude. Otherwise a point on one of the two vertical supports forces the entire traversal into a single half-plane bounded by $PQ$, by the right sector at that support point. Now replace $x$ by
$$
                         x+\epsilon |y|(1-2x).
$$
For $0<\epsilon\max|y|<1/2$ this is strictly increasing in $x$ on every occupied horizontal line. Every nontip point acquires strictly interior abscissa, and the vertical contributions to dot products are nonnegative. Both constructions preserve orientation by a deformation through embeddings.

Assume that no square as claimed exists on the limit curve. For every sufficiently close approximation the following two events are impossible, with the labels in their assigned closed arms.

* A square has $M_T\ge R_T$ at both tips.
* A positive rectangle with $0<|f|<|e|$ has $M_T\ge R_T$ at both tips with equality somewhere.

Indeed if either occurred along a subsequence, pass to a limit of the clocks. If $f=g$ tends to zero then each cross pair meets at a common tip. A collapse to one tip violates its cutoff. The only other possibility uses both tips, giving $M_P=M_Q=1$, which excludes equality at either cutoff. In the square case this last possibility is excluded by $|e|=|f|$. Thus the limit has four distinct vertices. The square case is ruled out by assumption, including a rectangle sequence tending to a square.

In the remaining case let $M_T=R_T$. The whole limiting rectangle lies in the closed tip disk and the opposite tip is absent. If $T$ is not a vertex, §3 gives a short side violating (1), with endpoints in the open arms. If $T$ is a vertex, the aperture is necessarily $\pi/2$. The opposite short side has one endpoint at distance $R_T$ and the other at least $R_T/\sqrt2$ away. It subtends $\arctan h<\pi/4$ and again violates (1).

Consequently on the approximations the restricted degree argument of §3 applies. It needs only the exclusion of these two events. There is no need to preserve a non-strict angle test under approximation. The same contradiction proves the extension.

We record also the version of §2 without any radius tests. If there is no square even on the assigned closed arms, then a connected family of rectangles with $0<|f|<|e|$ still spans all $0<v<1$ on the closed arms. Fix any compact band in this interval. Over it the approximations have no such ordered square for all sufficiently small $\epsilon$ by compactness. In fact a collapsed square would cluster at one tip and have limiting $v=1$. For the degree starting near zero we must exclude squares also down to $v=0$, which is automatic since $|e|\to1$ and $|f|\to0$ uniformly there. Take the connected crossings of that band from Sections 1 and 2 and pass to a Hausdorff limit. In the case $f\to0$ above, the two-tip limit would give $v=0$ and the single-tip limit $v=1$. Both are excluded, so the limiting crossing consists of genuine nonsquare rectangles. Nested subcrossings and limits give the spanning family as before.

## 6. Examples and a size bound

For instance, put $P=(0,0),Q=(1,0)$ and keep the whole curve in
$$
          0\le y\le \tfrac12\min(x,1-x).
$$
Take $R_T=1/10$ at either tip. Put $t=|x-x_T|$. In the closed annulus of (1) require one branch in $0\le y\le t/20$ and the other in $2t/5\le y\le t/2$. The difference of the two bounding angles has tangent $35/102>1/3$. This exceeds the threshold angle whose tangent is $1/3$ at aperture $\arctan(1/2)$. The two open arms may thus both lie strictly above $PQ$ and each can oscillate inside its tip sectors. Between the tip neighborhoods one only needs the global containing triangle and simplicity.

For a rational polygon in this triangle use
$$
 \begin{gathered}
 (0,0),\ (1/5,1/125),\ (3/20,1/250),\ (1/2,3/100),\ (4/5,1/125),\ (1,0),\\
 (4/5,9/100),\ (1/2,1/5),\ (1/5,9/100).
 \end{gathered}
$$
The lower-sector requirement holds throughout the two chosen annuli and the lower arm backtracks near the left. At these radii one need only inspect the two straight pieces touching each tip. In fact every other piece has horizontal distance at least $3/20$ from the respective tip unless it ends on one of these pieces, and the same lower bound holds at those ends. The [exact search](../SEARCH.md) finds three squares, of which just one has the required two-arm order. Its corners $A,B,Y,Z$ are on zero-based edges $2,3,6,7$, respectively, at fractions
$$
        (2962519,928710,2831364,930325)/3759139 .
$$
The squared side is $1242913134321/56524504085284$. The two other squares are near the backtracking portion. One may replace the two pieces within either open inner disk by arbitrary simple arcs remaining in the supporting triangle and preserving the marked tip, provided the result is still a Jordan curve. No test in (1) changes.

For a quantitative version on the open arms choose disjoint open tip disks of positive radii at most $R_P,R_Q$, for instance by also capping both at $|P-Q|/2$. Write $m$ for the minimum distance between the two closed arms over pairs not together in either of these open disks. This is positive by compactness since common points are exactly the tips. If every pair of one square vertex on each arm had distance $<m$, all four vertices would have to belong to a single tip disk, by disjointness. This is impossible for the localized square, so its side is at least $m/\sqrt2$.

[Angular and square checks](../SHORTSIDE.md)
