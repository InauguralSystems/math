# A138 · The sharp angle for the forward arc hull test

Status: Proof draft

For each gap off the boundary of the convex hull, project the gap onto its chord line. Call it a **slab gap** if that projection stays between the endpoints, as in [L160](slabglue.md). For every $\alpha>45^\circ$ there is a Jordan curve with all gaps slab gaps and all exterior angles of its convex hull strictly less than $\alpha$, **on which every nonzero winding loop fails the [L159 test](archull.md)**. Only two exterior angles exceed $45^\circ$. Both can be arbitrarily close to it.

The angle in L160 is therefore sharp for this test, even allowing any detour in the ordered-pair cylinder. The example has an explicit positive cyclic square. All its arcs are rectifiable. Section 6 makes the projections strict even inside the gaps. The [rational checker](../TURNBARRIER.md) gives bounds for the construction.

## 1. The certificate of failure

Use coordinates $x$ right, $y$ **down**, so multiplication by $i$ is $J(x,y)=(y,-x)$. Take arms $U,V$ from $q$ to $p$, traversing $U$ forward and $V$ backward for the positive orientation. For a pair $X\in U$, $Y\in V$ put
$$
              D=X+J(Y-X),\qquad C=Y+J(Y-X).
$$
The ordered pair in L159 is $a=Y,d=X$ and its targets are $b=C,c=D$. Its forward hull is the convex hull $H$ of the two current arm prefixes starting at $q$.

We build a continuous path of pairs from $(q,q)$ to $(p,p)$, both prefixes nondecreasing and at least one strictly increasing, with $D,C\in\operatorname{int}H$ except at the two limiting pairs. Indeed, parameterizing the two arms on half-laps, the forward gap increases strictly from zero to one. The first time therefore has a continuous real lift $\psi(h)$ as a function of gap. On any chord loop of nonzero winding the lifted first time minus $\psi$ of the current gap varies by a nonzero integer. At an integer value the two paths intersect.

## 2. A thin initial turn

Choose $0.99<k<1$ so close to 1 that $\arctan(1/k)<\alpha$. Fix
$$
        \rho=(1/k-1)/30,\quad m=1+10\rho,\quad m'=1+20\rho,
$$
$$
        a=1-.005(1-k),\qquad e=.04.
$$
Start at $q=(0,0)$. The first two prefixes will end at
$$
        X=(0,1-w),\qquad Y=(0,1+w)
$$
for a small $w>0$ specified below, satisfying $w<10^{-5}(1-k)$, with $l=1-w$. Their hull contains $K=(m,1)$. Both prefixes, apart from their ends and start, have $0<x<2$, $0<y<2$, and the first obeys
$$
                      0<-kx+ly<k^2+l^2.                      \tag{1}
$$
Both targets lie strictly inside the prefix hull throughout this first part after the start.

Here are details of the construction, adapting the staggered peaks of [L96](stagger.md). Take the centerline from $q$ to $(m',1)$ to $(0,1)$, rounding the corner by the shorter tangent circular arc of radius $\rho$. The distance cut from either segment is $\rho(\sqrt{1+(m')^2}+m')<3\rho$, so $K$ remains on the horizontal part. It is a simple unit-speed $C^{1,1}$ arc $P(r)$, $0\le r\le S$, with tangent $T$ and normal $N=JT$. Take $\delta=10^{-14}\rho$ and set
$$
 h(r)=\delta r^2,\qquad \theta'(r)=40/h(r),\qquad \theta(S)=1/2,\qquad
 g(r)=f(\theta(r)),\qquad \epsilon=10^{-3},
$$
where $f$ has period 2, equals $(-1)^j$ within $1/5$ of each integer $j$, and is linear in between. It is 4-Lipschitz. Use
$$
 U=P-u N,\quad V=P+v N,\quad
 u=\epsilon h(.55+.45g),\quad v=\epsilon h(.55-.45g).
$$
At zero set both heights to zero. At $S$ these give $w=.55\epsilon h(S)$ since $g(S)=0$. The centerline has $2<S<3$, so $w$ satisfies the promised bound. We use
$$
  \operatorname{Lip}(T)\le1/\rho,\qquad
  h/\rho<10^{-13},\qquad 0\le h'<10^{-13}.
$$
The arcs are Lipschitz even at zero, since $|u'|,|v'|\le .073$ on each smooth piece and the heights tend to zero. Their normal coordinates are injective. Indeed for a time separation $\Delta\le\rho/2$ project onto the initial tangent. The centerline advances at least $\Delta/2$, while the offsets change this projection by at most $\epsilon\max h\cdot\Delta/\rho$. For larger separations the centerline advances more than $\Delta/3$ along the bisector of its initial and final tangent directions (the total turn is below $140^\circ$). This exceeds the sum of the two offsets. At a common positive time the heights separate the arms.

The coordinate bounds and (1) follow on the initial line from $1-km'=(1-k)/3$, since the displacements are bounded by $\epsilon\delta r^2$ and $w<10^{-5}(1-k)$. On the bend the centerline lies in the triangle of the two tangency points and the old vertex, where $y-kx\ge (1-k)/4$. On the final horizontal line the offsets are vertical and $x\le m'$. Everywhere $y\le 1+\epsilon\max h$ gives the upper bound of (1). The two points over the same parameter at $K$ place $K$ in the final prefix hull.

Pair $X=U(r)$ with $Y=V(r+d)$, where $d=2.2\epsilon^2 h(r)g(r)$. Both clocks increase since $|d'|\le 2.2\epsilon^2(\|h'\|_\infty+160)<.001$ on the linear phase pieces. Also $d=0$ at both ends by continuity at zero and $g(S)=0$.

For a direct verification of strictness, use the local frame at $t=r$ or $t=r+d$, with tangent $T(t)$ and own-side normal $M=-N(t)$ for the first arm or $M=N(t)$ for the second. Write $G=g(t)$ on the first arm, $G=-g(t)$ on the second. Let $Z$ be that arm, with signed height $z=\epsilon h(t)(.55+.45G)$. In either frame the translation $J(Y-X)$ has tangent coordinate $-b$ and own-side coordinate $-\xi\epsilon b$, where
$$
                    0<b<.002h(t),\qquad |\xi-2G|<.1.             \tag{2}
$$
Indeed in the $T,N$ frame it equals $-(u(r)+v(r+d))T+d N$ up to an error of norm at most $\operatorname{Lip}(T)(d^2/2+\epsilon\max(h(r),h(r+d))|d|)$. This is below $10^{-10}\epsilon^2h(r)$ by the bounds above. Also $|h(r+d)/h(r)-1|<10^{-15}$, $|\theta(r+d)-\theta(r)|<.0001$ and $|v(r+d)-v(r)|\le .073|d|$, by the derivative estimates. Thus $b/(1.1\epsilon h(r))$ differs from one by less than .001. Consequently $|\xi-2g(r)|<.003$ on the first arm and $|\xi+2g(r)|<.003$ on the second. The change of $g$ is below $.0004$, proving (2).

To place the target strictly inside the individual prefix hull, compare chords to earlier points with backward phase difference in $[1/5,2]$. Their time lags $\Delta$ are between $.004h(t)$ and $.052h(t)$ by $|d\log h/d\theta|=h'/40<10^{-14}$. The projected tangent lags are between $.004h(t)$ and $.053h(t)$ since $\Delta/h(t)$ lies between $.0049$ and $.051$, with tangent projection error bounded by $(\Delta^2/2+\epsilon\max(h(t),h(t-\Delta))\Delta)/\rho$. Their own-side displacement divided by $\epsilon h(t)$ equals
$$
                    .45(G(t-\Delta)-G(t))+E,\qquad |E|<.001,
$$
uniformly, using $G$ as the signed function on the chosen arm. Indeed the centerline normal displacement is at most $\Delta^2/(2\rho)$, normal variation is at most $\Delta/\rho$ and $|h(t-\Delta)/h(t)-1|<10^{-12}$.

For a chord strictly above the target at lag $b$, if $G\ge .6$ take the previous same phase (difference 2). Its slope in own-side height per unit lag has magnitude below $.25\epsilon$, whereas $\xi>1$. Otherwise take the previous center with signed value $+1$. Its phase difference is in $[1/5,2]$ and its slope exceeds $.179\epsilon/.053>3\epsilon$. For a chord strictly below, use the same phase when $G\le-.6$ and otherwise the previous center of signed value $-1$. The target lies strictly between the chords and short of both earlier endpoints, hence inside their triangle. This proves the initial assertion, including at $S$.

## 3. Opening the arms

Next take, for $0\le u\le k$,
$$
 X=(-u,l),\qquad Y=(0,1+w+a u).
$$
Write $L=(-k,l)$ for the end of this part of $U$. The targets are
$$
 D=(2w-(1-a)u,l-u),\qquad C=(2w+a u,1+w-(1-a)u).
$$
For $0\le u\le w$ both are in the strict interior even of the initial hull. They are affine in $u$, and the assertion at zero was proved above. At $w$ both have $0<x<3w$, $x/m<y<1+w-3w^2/m$, inside the triangle $q,(0,1+w),K$.

For $w\le u\le k$ the point $C$ lies strictly between $qK$ and $YK$ at its abscissa. Indeed $y_C-x_C=l-u>0$, and the upper numerical bound follows from
$$
                  (w+a u)(2w+a u)<m u.
$$
At $u=w$ the product is below $6w^2<w$. At $u=k$ both factors are below $k$, since $2w<(1-a)k$. Convexity now suffices. At $D$ the ordinate is below $l$, and its abscissa lies strictly between those of $X$ and $K$. It is above $qK$ numerically if $x_D\ge0$, since $l-k>2w$. If $x_D<0$, it is above $qX$ numerically since $2w+a u>u^2/l$. The edge $XK$ has ordinate at least $l$. These comparisons put $D$ strictly in the hull as well.

On the left vertical piece $0\le s\le4-l$ put
$$
 d=\max(e,2w+a k-s),\qquad X=(-k,l+s),\qquad Y=(0,l+s+d).
$$
This initially pauses the second arm. Now $D=(-k+d,l+s-k)$ and $C=(d,l+s+d-k)$. For $D$ use $qL$ and $XY$, since $0<d<k$ (indeed $2w+a k<k$). The lower numerical comparison is $l d>k(k-s)$. Its smallest margin occurs at $s=2w+a k-e$, where it is $e(l-k)-k^2(1-a)+2kw>0$. For $C$ use $qK$ and $YK$, since $l+s>k$ and $d(l+s+d-1)<m k$. The last product is at most $(2w+a k)(w+a k)<k$ during the pause, and at most $e(3+e)$ afterwards.

## 4. The long bend

Put $R=40$, $O=(R-k,4)$, $W=2R-2k+.01$, $h_*=1-.01/k$. Move $X$ along the lower semicircle then up the right vertical to $L'=(2R-k,h_*)$. Along the semicircle use
$$
 T=(\sin t,\cos t),\qquad N=JT,\qquad X=O-RN,\qquad 0\le t\le\pi .
$$
On the right vertical take $T=(0,-1), N=(-1,0)$. Throughout these two parts use
$$
       Y=X+kN+eT,\qquad J(Y-X)=-kT+eN.
$$
The formulas match the preceding section. In the frame at $X$, measure lag in direction $-T$ and height in direction $N$. The target coordinates are $(k,e)$ and $(k-e,k+e)$.

A chord from $X$ to the point 1.5 units of arclength back on the outer arc (including the left vertical) is strictly below both targets at the indicated lags. The endpoint lag is at least $1.5\cos(1.5/R)>k$, and its height is at most $1.5^2/(2R)<e$ by the tangent angle estimate.

For a chord strictly above both, use $Y$ and an earlier point $Z$ with lag $r$ and height $n$ **relative to $Y$**, satisfying $r>k+e$ and $n>(e/k)r$. Indeed $Y$ has coordinates $(-e,k)$ relative to $X$. The following choices work, using $.198<\sin(.2)<.2$ and $.980<\cos(.2)<.981$ from the alternating series.

* For $0\le t\le .2$ take $Z=K$. Then $r=(R-k-m)\sin t+3\cos t+e$ is between 2 and 12 and $n=R-k-(R-k-m)\cos t+3\sin t\ge m>1$.
* For $.2\le t\le\pi$ take $Z=Y(t-.2)$. Then $r=(R-k)\sin(.2)+e(1-\cos(.2))$ is between 7 and 8 and $n=(R-k)(1-\cos(.2))-e\sin(.2)>.7$.
* On the right vertical use $Z=Y(\pi/2)$ on the semicircle. Here $38<r<44$ and $n=R-k-e>38$.

Strict comparisons between these two chords, at lags interior to both, prove the hull assertion.

## 5. Closing and checking the curve

End at $p=(W,0)$ using straight pieces, with $t$ decreasing from 1 to zero:
$$
 X=(W+(k-.01)t,h_*t),\qquad Y=(W-.01t,(h_*-e)t).
$$
The shift is $(-et,kt)$. For $t>0$ both targets have abscissa strictly between zero and $x_X$, ordinate strictly between $y_X$ and 4. They lie strictly inside the hull of $q,X,(2R-k,4),(-k,4)$.

For clarity the outer hull consists of the top $pq$, the chords $qL,L'p$, the two verticals and the lower semicircle. The initial turn is inside it by the bounds of §2. On the second arm $x\ge0$ makes the left sloping bound automatic. The horizontal piece to $L$ lies strictly inside until $L$ and satisfies the slab bound by $-kx+ly=ku+l^2$. The remaining outer arm follows the hull. The inner arm lies strictly inside except at its tips. On the bend its radius about $O$ is $\sqrt{(R-k)^2+e^2}<R$, and
$$
     0\le x_Y\le R-k+\sqrt{(R-k)^2+e^2}< W.
$$
On the preceding and following inner pieces $0\le x_Y\le W$, $0<y_Y\le4+e$ except at the tips. In the part with $4<y_Y\le4+e$ the left vertical has radius at most $\sqrt{(R-k)^2+e^2}<R$. Thus the entire gap from $p$ back to $q$ is a slab gap.

There are no extra intersections. The initial turn is in $0<x<2$, $0<y<2$ except its stated endpoints, and the newly added pieces adjoining it are in $x\le0$. The inner bend is a circular subarc with $x>0$ after its left end, $y>4-e$ before its right end, so misses the inner straight pieces except at their joins. The right vertical and terminal portions are remote from the initial turn. The inner pieces miss the outer hull, and miss the initial horizontal continuation to $L$. This verifies simplicity. The left vertical of the outer hull is traversed downward, so the orientation is positive.

The only open nonsupport arcs are the two already checked. The exterior turns at $q,p$ are $\arctan(l/k),\arctan(1/k)$ respectively. At $L,L'$ they are the complementary angles, and elsewhere zero. Thus the failure in §1 is attained as close above $45^\circ$ as desired.

For example the two left verticals themselves carry a cyclic square. Use $x=-k,0$ and $y=2,2+k$, with the outer vertical traversed downward and the inner upward.

For comparison with [Matschke, Theorem 1.3](https://arxiv.org/pdf/1001.0186#page=2), any annulus about an interior point containing this curve has outer radius at least $R$ by horizontal width, and inner radius at most 5. Indeed a center at $y\le 5$ has distance at most 5 to the exterior since the curve has $y\ge0$. The region $y>4+e$, $|Z-O|<R-k$ is disjoint from the curve and connected to the exterior through the vertical line at $x=R-k$ going upward. If the center has $y>5$, it therefore has radius at least $R-k$ from $O$. The outward radial ray reaches the outer semicircle within distance $k$. Thus the ratio is at least 8, beyond the annulus guarantee $1+\sqrt2$.

## 6. Strict slab gaps

One can also make both projection bounds strict at every interior time of each gap. Only the inner left vertical gives equality away from $q,p$. This compact segment is disjoint from the whole first arm and is contained in the open global hull, away from $x=W$. Apply a small ambient displacement $(x,y)\mapsto(x+\tau\chi(x,y),y)$ with a nonnegative smooth bump equal to 1 on the vertical and supported in such a neighborhood, $\tau>0$ small. The square on the two verticals can use $x=-k,\tau$ and $y=2,2+k+\tau$. The map is injective since $\tau\|\partial_x\chi\|_\infty<1$. The same hull, support times and angles remain, and both slab bounds are now strict.

Use the same pair clocks. The prefixes are unchanged near the starting pair. Near the final pair the moving endpoints are unchanged and the hull comparison of §5 uses only unaffected points. On the intervening compact parameter interval the original strictness has a uniform positive margin, since support functions of the prefix hulls vary continuously in the pair and direction. Moving the curve by at most $\tau$ changes all support values by at most $\tau$ and both targets by at most $3\tau$. Thus strictness persists, giving the same obstruction.
