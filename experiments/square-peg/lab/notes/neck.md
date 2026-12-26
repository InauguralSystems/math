# A36 · Four paths through a neck

Status: Proof draft

A narrow passage can flare on both sides without either of its banks being a graph. Here is a local test on the four departing paths. It needs no control of length, turns, contacts with vertical lines or signed area. Pairs of piecewise linear graphs attain the optimal reach in the cone version.

## 1. Opposite cones

Choose orthonormal coordinates, a gap $h>0$, a reach $R>0$ and $0\le k<1$. Take four continuous paths as follows.

* $A,B$ start at $(0,-h/2)$ and remain in $-h/2-k|x|\le y\le-h/2$.
* $D,C$ start at $(0,h/2)$ and remain in $h/2\le y\le h/2+k|x|$.
* $A,D$ run in $-R\le x\le0$ to $x=-R$. The paths $B,C$ run in $0\le x\le R$ to $x=R$.

The paths may touch their starting line again. No simplicity hypothesis is imposed. Put
$$
 H(0)=\tfrac12,\qquad
 H(k)=\max\left\{1,\ \frac{2(1+k)}{3-k^2},\ \frac1{2(1-k)}\right\}\quad(0<k<1).
$$

**Theorem.** If $R\ge h H(k)$, the paths contain the respective vertices of a counterclockwise square $A,B,C,D$ of side at least $h$. The value $H(k)$ is the smallest universal reach factor, even if one only asks for a square anywhere in the union. For $k\ge1$ no finite reach suffices.

In particular, $R\ge h/(1-k)$ is a simple sufficient condition. For $0<k\le\sqrt{2}-1$ it suffices to reach $h$. For $1/\sqrt{3}\le k<1$ the exact reach is $h/[2(1-k)]$.

## 2. A comparison at the tips

We first prove a more flexible assertion. Keep the horizontal conditions, starting on $x=0$, and let the four initial ordinates be independent. Parametrize each path on $[0,1]$, writing $X_j=|x_j|$, $y_j$ for its coordinates with the horizontal sign removed. At four independent times put
$$
 a=(y_D-y_B)/2,\quad b=(y_C-y_A)/2,\quad u=a+b,\quad
 W=y_A+y_C-y_B-y_D.
$$
Assume $a,b>0$ and $u\ge g$ for all choices, with $0<g\le R$. On each path require the corresponding comparison whenever $g\le X_j\le R$:
$$
 y_C\ge y_D(0),\quad y_D\ge y_C(0),\quad
 y_A\le y_B(0),\quad y_B\le y_A(0). \tag{1}
$$

There exist simultaneous points with $W=0$ and a number $c$ with $|c|\le\min(a,b)$ such that
$$
 \begin{aligned}
 d_A&=a-c,&d_B&=b+c,&d_C&=a+c,&d_D&=b-c,\\
 m&=\max_j d_j=\max(a,b)+|c|,\quad&
 r&=\min(1,R/m),\quad& X_j&=r d_j\quad\text{for every }j .
 \end{aligned} \tag{2}
$$
When $r=1$, the points relative to the center $(c,(y_A+y_C)/2)$ are
$$
 (-a,-b),\quad(b,-a),\quad(a,b),\quad(-b,a).
$$
This is the desired square, of side $\sqrt{2(a^2+b^2)}\ge u\ge g$. Otherwise the points form a horizontal compression of the same square, with one point at distance $R$ from the starting line. In particular **if $u\le R$ for all choices**, then $m\le u\le R$ and a square follows already. This last test requires no cones. It allows the banks to move inward before the comparison band.

**Proof.** Use a parameter $z\in[-1,1]$ and put $c=z\min(a,b)$ in (2). For $\delta>0$ perform the simultaneous updates
$$
 t_j\longmapsto [t_j+r d_j-X_j(t_j)-\delta t_j]_{[0,1]},
 \qquad z\longmapsto [z-W]_{[-1,1]},
$$
where brackets clip to the indicated interval. These define a continuous map of the compact box to itself. At a Brouwer fixed point no $t_j=1$ is possible since $X_j(1)=R\ge r d_j$. At $t_j=0$ the update fixes that time only if $d_j=0$. Thus $X_j+\delta t_j=r d_j$ in every case. In particular if $d_j=0$ the point is the initial tip, even for paths revisiting the starting line.

Pass to a convergent subsequence of fixed points with $\delta\downarrow0$. The limit satisfies (2). If its $W$ is negative, all sufficiently late fixed points have $z=1$. If its $W$ is positive, they have $z=-1$. In either case pass to a subsequence with the same weak ordering of $a,b$. Write $U=y_C-y_D$ and $L=y_A-y_B$, so $W=U+L$ and $L-U=2(a-b)$. At the end faces the following table gives the inequalities at the limit.

| Face | Order | Initial tip | Opposite point | Consequence of (1) and the order |
| --- | --- | --- | --- | --- |
| $z=1$ | $a\ge b$ | $D$ | $C$ | $L\ge U\ge0$ |
| $z=1$ | $a\le b$ | $A$ | $B$ | $U\ge L\ge0$ |
| $z=-1$ | $a\le b$ | $C$ | $D$ | $L\le U\le0$ |
| $z=-1$ | $a\ge b$ | $B$ | $A$ | $U\le L\le0$ |

Indeed the indicated initial tip has $d_j=0$ along the subsequence, and the opposite point has $d_j=m=u$ and hence limiting $X_j=\min(R,u)\ge g$. The first two rows preclude $W<0$, the last two preclude $W>0$. This proves the assertion.

## 3. Bounding the reach in the cones

If $k=0$, crossing the two levels $x=\pm h/2$ on the horizontal banks suffices. Otherwise $R\ge h$ and §2 applies with $g=h$. At a solution of (2), define
$$
 w=|a-b|,\qquad s=u-m=\min(a,b)-|c|\ge0 .
$$
The outward vertical departures from the two starting heights are nonnegative and at most $k d_j$, since $r\le1$. By reflecting left to right and top to bottom as necessary and relabeling the paths, assume $c\ge0$ and $a\ge b$. Indeed each reflection swaps $a,b$ and only the first changes the sign of $c$. In this arrangement let $P,Q,S,T$ be the outward departures of $A,B,D,C$, respectively. Then
$$
 S-T=Q-P=w,\qquad
 u=h+S+P,\qquad d_D=s,\quad d_A=s+w,\quad d_B=m-w .
$$
Consequently
$$
 w\le ks,\qquad u\le h+k(2s+w),\qquad
 (1-k)u+(1+k)w\le h. \tag{3}
$$
For the last inequality use $u=h+S+Q-w$ and $d_D+d_B=u-w$. In particular $0\le s\le u/2\le h/[2(1-k)]$. The middle inequality in (3), using the first and then the last bound on $w$, gives respectively
$$
 \begin{aligned}
 m&\le h+(2k+k^2-1)s,\\
 (1+2k-k^2)m&\le (1+2k)h+(3k^2-1)s .
 \end{aligned} \tag{4}
$$
Use the first line for $0\le s\le h/(3-k^2)$ and the second for $h/(3-k^2)\le s\le h/[2(1-k)]$. At the common endpoint both right-hand bounds on $m$ equal $2(1+k)h/(3-k^2)$. At the two outer endpoints they are $h$ and $h/[2(1-k)]$. Affinity gives $m\le hH(k)\le R$. Thus $r=1$ as required.

## 4. Sharpness

All examples consist of two graphs restricted to $|x|\le R$, split at $x=0$. For $k<1$ each graph is $k$-Lipschitz, so three square vertices on a single graph are impossible. Among three vertices two perpendicular sides meet at one vertex, and both cannot have absolute slope less than one. With two vertices on each graph the two lower ones must be adjacent, since a diagonal on one side of $y=0$ and the other diagonal on the opposite side cannot have the same midpoint. Write the lower pair left to right as $A,B$ and the upper pair as $D,C$. Thus for $B-A=(u,v)$, $u>0$, the displacement $D-A=C-B$ is $(-v,u)$, the quarter-turn with positive vertical component.

1. The choice $y=\pm(h/2+k|x|)$ requires $R\ge h/[2(1-k)]$. Indeed any square has equal horizontal and vertical spans $l$. Its rightmost and leftmost points can be chosen opposite. If on different graphs, their vertical separation is at least $h+kl$. If both are on the upper graph the center height is at least $h/2+kl/2$. Reaching the lower graph requires $l\ge 2h+kl$. The lower case is symmetric. Hence $2R\ge l\ge h/(1-k)$. A centered axis-aligned square attains this bound. For $k\ge1$ the same span argument rules out **all** squares meeting both graphs, including a split of three and one. A single V cannot contain a square. Its two rays would have to hold two vertices each, since no three are collinear. The tip cannot be one of the vertices, since that would force three on one ray. The two pairs would then have to be parallel sides, impossible on intersecting lines, or diagonals meeting at their common midpoint, impossible on rays issuing from that intersection.
2. For $0<k<1$, take the lower graph horizontal and the upper graph $h/2+k\max(0,x)$. Then $v=0$. Two upper vertices at equal height must both have $x\le0$. Their separation is $h$, so $R\ge h$.
3. For $0<k<1$, take the lower graph $-h/2-k|x|$ and the upper graph $h/2+k\max(0,-x)$. Since the upper graph is nonincreasing, $v=-w\le0$. With $x=x_A$, the lower increment gives $w=k(|x+u|-|x|)$, so $x\ge-u/2$. Thus $x_C=x+u+w>0$, and the upper increment yields $w=k\max(0,-x-w)$. If $w=0$ the lower equality forces $x=-u/2$, contradicting the upper equality. Hence $s=-x-w>0$, $w=ks$, and $A,D$ are strictly left of zero, $B,C$ strictly right. The lower increment now gives $w=k(u-2s-2w)$, or $u=(3+2k)s$. The height difference from $A$ to $D$ is $u=h+k(2s+w)$. Thus $s=h/(3-k^2)$ and $x_C=u-s=2(1+k)h/(3-k^2)$. This forces the remaining term in $H(k)$.

Together the examples prove sharpness for the unlabelled question as well.

## 5. Passages near a limiting pair of tracks

Here is one way to use (1) when separate turns do not share tips. Work in a common frame after a similarity for each configuration. Let a compact limiting upper track and a compact limiting lower track each meet $x=0$ at a unique height, respectively $q,p$. Let their minimum vertical separation (minimum upper ordinate minus maximum lower ordinate) be $g_0>0$, and their maximum vertical separation be strictly less than $R$. Assume that at every track point with $|x|\ge g_0$, the upper height is strictly above $q$ and the lower height strictly below $p$.

Suppose each configuration has two upper and two lower continuous paths, starting on $x=0$ and crossing the respective half-strips to $x=\pm R$ as in §1. Assume the maximum distance of any path point to its corresponding track tends to zero. Then all sufficiently late configurations contain squares, with sides at least $g_0/2$ in this frame. Indeed $a,b>0$ eventually and the minimum $g$ of $u$ satisfies $\liminf g\ge g_0$, while $\max u<R$ eventually. All initial heights tend to the corresponding $q,p$. If any comparison (1) fails along a subsequence, compactness gives a limiting point at $|x|\ge g_0$ contradicting the strict track comparison. Apply §2.

**Winding corollary.** Let $K$ be compact, with its part in $|x|\le R$ exactly the union of two such tracks, one strictly above and one strictly below $y=0$. Then for some $\eta>0$, every continuous path on a compact interval within distance $\eta$ of $K$ whose lifted polar angle about the origin has oscillation at least $3\pi$ contains a square of side at least $g_0/2$.

Otherwise take counterexamples with distances tending to zero. Eventually the paths avoid $y=0$ within the slab, by compactness. Their angle ranges contain three consecutive integer multiples of $\pi$. Reversing the paths if needed, choose hits of these levels in order along a portion going from a minimum to a maximum angle. For each successive pair use the first hit of the second level after the starting hit, and the last hit of the first level before that. The intervening arc stays strictly in one open half-plane bounded by $y=0$. The two resulting arcs lie in opposite half-planes. Their endpoints on the horizontal axis are on opposite sides of the slab.

Trim each arc at its first arrival at the far edge and its last visit to the near edge before that arrival. Split off the portions up to the first hit of $x=0$ and after the last hit of $x=0$, reversing the first portion. This supplies the four paths. All points of the upper paths approach the upper track uniformly, since any subsequential limit lies in $K$ with $|x|\le R$ and $y\ge0$. The lower paths satisfy the analogous condition. The conclusion of this section contradicts the assumed counterexamples.

For example, take the nonconvex polygonal loop with banks $y=\pm(1+|x|/8)$ for $|x|\le4$, joining their right endpoints through $(5,0)$ and left endpoints through $(-5,0)$ by straight segments. Here $g_0=2$ and the maximum separation is $3<4$. The tracks in the corollary need not be graphs or simple. Only one-sided proximity of the winding path to $K$ is required. The nested excursions of [A28](depth.md) alone do not supply the track inequalities.

[Exact polygonal checks](../NECK.md)
