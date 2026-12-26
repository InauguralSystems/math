# A14 · Comparing angles only at equal radii

Status: Proof draft

The radius can fall dramatically while the arc winds. We compare angles only on a common circle. This gives a sufficient condition in terms of the number of visits to circles, without any bound imposed on the angle itself.

## Statement

Let $z:[0,1]\to\mathbb C$ be a Jordan arc starting at zero, with $\max r=1$ for $r=|z|^2$. Use a continuous lift in turns $z=\sqrt r\,e^{2\pi i\phi}$ for positive times. Define
$$
 B(u)=\sup\{|\phi(s)-\phi(t)|:r(s)=r(t)\ge u\}.
$$
For each $u>0$ this is finite by compactness away from zero.

**Claim.** The conclusions of [A13](summation.md) hold with $B$ in place of $C$ throughout the hypotheses, including its variable bound in §5. In particular assume
$$
 B(u)=O(u^{-a}),\qquad r^{1-a}\text{ has bounded variation},\qquad 0\le a<1 .
$$
If there is no square, the arc is Liouville regular. The same implication holds if $\# r^{-1}(v)\le M(v)$ at each $0<v\le1$ for a nonincreasing $M\in L^2(0,1)$. Examples include a fixed finite visit bound and $M(v)=c\, v^{-a}$ for $0\le a<1/2$. Jordan curves assembled from finitely many such arcs and Liouville regular arcs therefore inscribe a square, with separate centers and either orientation allowed.

## 1. Oscillation measured by the first visit to each circle

Write $T(v)$ for the first hit of squared radius $v$, put $g(v)=\phi(T(v))$, and use $\Omega(I)=\sup_I g-\inf_I g$. This differs from the oscillation on a time window in [A11](returns.md). It is subadditive under consecutive closed partitions. The function $g$ need not be continuous, but is measurable and bounded on each compact positive band. Any limit of $g(v_n)$ for $v_n\to v>0$ is a value at a visit to $v$, by time compactness. This also holds for visits other than first visits.

Fix a scale $u<1/4$. Divide squared radii by $u$ and positions by $\sqrt u$, writing $r,T,g$ for the rescaled functions. Put $R=1/u$, $B=B_{\rm original}(u/2)$ and let $Q$ be the passage count of [A12](crossings.md) across any $[\alpha,\beta]$ with $0.62<\alpha<\beta<0.894$ in rescaled units. For every $I=[a,b]\subset[1,R]$, the actual time path from the last $a$ before $T(b)$ to $T(b)$ stays in $I$ and hits all of it. Therefore its angular oscillation is between $\Omega(I)-2B$ and $\Omega(I)+2B$.

In the notation of A11 §2, for separated $I<J$ with $J^*=J+J-I\subset[1,R]$ and $|J|^2<\min I\min J^*$, the four-variable Poincaré–Miranda test now gives
$$
 \Omega(J^*)\ge\min(\Omega(I),\Omega(J))-4B-4. \tag{1}
$$
Indeed if the inequality fails, on the actual crossings the angular range of each input exceeds that of the output by more than four turns. Use independent time variables on the crossings of $I,J,J,J^*$, restricting the first three to intervals between their angular extrema. Use the angular equations of [A10 §1](radial.md) with the fourth radius independent, and the fourth equation $x+y-a-b=0$ on the full output crossing as in A11. This proof only compares lifts at equal radii.

## 2. The isolated interval

For $0<d\le .01$ write
$$
 H=\Omega([1,1+d]),\qquad K=\Omega([1+d,2+2d]).
$$
Put $\lambda=2B+4$, $P=K+2\lambda+2B$, $L=\lceil B+2\rceil$ and $N=2Q+3$. Under $d(P+1)\le 1/1000$ we prove for a square-free arc
$$
 H\le 2P+2B+2NL+2. \tag{2}
$$
In particular $H=O(K+(1+B)(1+Q))$ with an absolute constant.

Suppose (2) fails. Write $m,M$ for the infimum and supremum of $g$ on $[1+d,2+2d]$. Let $y_0$ be the supremum of all $v\in[1,1+d]$ with $g(v)\notin(m-\lambda,M+\lambda)$. The set is nonempty by the large $H$. It cannot be confined to $v=1$ because every cluster value from the right differs from $g(1)$ by at most $B$, which would give $H\le P$. Likewise $y_0<1+d$ since at $1+d$ every cluster value lies in $[m-B,M+B]$. By taking a sequence in this set tending to $y_0$, then reflecting the plane if necessary and adjusting $m,M$, we may suppose there is a visit to $y_0$ with angle at least $M+\lambda$. Thus every visit there has angle at least $M+\lambda-B$.

At all radii in $[y_0,2+2d]$ every visit has angle in $[m-\lambda-B,M+\lambda+B]$. At $y_0$ itself use a cluster value from the right and compare at equal radius. Let $s_0$ be the last visit to $y_0$ before $T(2+2d)$ and set $Y=[s_0,T(2+2d)]$. Throughout $Y$ we have $r\ge y_0$ and $\operatorname{osc}_Y\phi\le P$. At every visit to $[1+d,2+2d]$ the angle is at most $M+B$, at least four turns below $\phi(s_0)$.

We need two radii $1\le A<C<y_0$ with
$$
 |g(C)-g(A)|>P+2B+2NL+2.
$$
Indeed $\Omega([1,1+d])\le\operatorname{osc}_{[1,y_0)}g+P$ because every cluster value from the left at $y_0$ lies in the same closed band of length $P$ containing all values for $[y_0,1+d]$. The failure of (2) gives the required strict inequality. Set $\sigma=\operatorname{sign}(g(C)-g(A))$, $l=\min(g(A),g(C))$, $h=\max(g(A),g(C))$. Choose $2N$ integers $n_j$ of step $\sigma L$ strictly inside
$$
 (l+B-\min_Y\phi+3/8,\ h-B-\max_Y\phi-3/8).
$$
Its length exceeds $2NL$. Let $[q_-,q_+]$ be the actual crossing of $[A,C]$ as in §1.

## 3. Ordered target radii and independent middle times

Use the compact convex product of three domains
$$
 A\le t_1\le\cdots\le t_{2N}\le C,\qquad
 q_-\le q_j\le q_+\quad(1\le j\le2N),\qquad
 0\le w_1\le\cdots\le w_N\le T(C).
$$
The $t_j$ are **target squared radii**. The $q_j$ are independent times. The $w_i$ are ordered times. Take a common parameter $s\in Y$. Set $y=r(s)$, $u_i=t_{2i-1}$, $v_i=t_{2i}$, $S_i=u_i+v_i-y$, $x_i=r(w_i)$. Give $(a_i,b_i)$ the values $(u_i,v_i)$ for odd $i$ and $(v_i,u_i)$ for even $i$.

Form $X_i=z(w_i)$, $Y_s=z(s)$ and the completions
$$
 Z_i,W_i=(X_i+Y_s\pm i(Y_s-X_i))/2.
$$
Since $x_i\le C<y_0\le y$, their respective phases relative to $Y_s$ have continuous choices in $(-3/8,3/8)$ by [A9 §2](recurrence.md). Assign the phase of $Z_i$ to the target labeled $a_i$ and that of $W_i$ to the one labeled $b_i$, denoting the resulting list by $p_j$. Put
$$
 G_j=\sigma(\phi(q_j)-\phi(s)-p_j-n_j).
$$
Use the following joint continuous self-map, with $\Pi$ denoting Euclidean nearest-point projection on the relevant simplex and brackets meaning clamping to the stated interval.
$$
 \begin{aligned}
 t&\longmapsto\Pi(t-G),\\
 q_j&\longmapsto [q_j+t_j-r(q_j)]_{[q_-,q_+]},\\
 w&\longmapsto\Pi\big(w+(S_i-r(w_i))_i\big).
 \end{aligned} \tag{3}
$$
At a joint fixed point $r(q_j)=t_j$ even at the ends since $r(q_-)=A$ and $r(q_+)=C$. **Only now** do we use the angular face inequalities. On $t_1=A$ we have $G_1<0$, on $t_{2N}=C$ we have $G_{2N}>0$, and whenever $t_j=t_{j+1}$,
$$
 G_{j+1}-G_j\le B+3/4-L<0 .
$$
These follow from equal-radius comparisons, regardless of the order of the $q_j$.

The projection inequality $\sum_jG_j(t'_j-t_j)\ge0$ holds for every admissible $t'$. In an interior block of equal coordinates the first can decrease and the last can increase, so the first $G$ is nonpositive and the last nonnegative. Strict decrease rules out a nonsingleton block. At $A$ one can increase the last coordinate of the block, contradicting $G_1<0$ and decrease within the block. At $C$ use the first coordinate analogously. Hence all targets are strictly ordered and $G=0$. In particular the $S_i$ are strictly increasing, with $S_N<C$.

The $w$ projection inequality now gives $x_i=\max(0,S_i)$ exactly as in A11 §3. In detail the first residual $S_i-r(w_i)$ in an interior equality block must be nonnegative and the last nonpositive, so the block is a singleton with zero residual. At the upper endpoint a nonnegative first residual is impossible. At zero the last residual is nonpositive, so all targets in that block are nonpositive.

The joint fixed set has a compact connected subset spanning $Y$ by the Brouwer continuation argument of A9 §2. If no component spanned, separate the compact fixed set into two clopen parts containing its respective end intersections. Append to (3) a small inward step in $s$ given by a continuous scalar of opposite strict signs on those parts and their corresponding entire end faces. Brouwer then gives a joint fixed point where that scalar vanishes, a contradiction.

On this continuum
$$
 \Delta_i=2\operatorname{Im}(\overline{Y_s}X_i)-a_i+b_i
$$
cannot vanish. At $x_i=0$ the strict order suffices. For $x_i>0$, vanishing and $x_i+y=a_i+b_i$ give the two correct squared radii for $Z_i,W_i$, and $G=0$ gives their angles. This would inscribe a nondegenerate square. At the far end $s=T(2+2d)$ all $x_i=0$, so $\Delta_i$ is positive for odd $i$ and negative for even $i$ throughout.

## 4. How many steps can be blocked by radial returns?

Use $s_*=\min\{s\in Y:r(s)=1.5\}$. Restrict the continuum to a compact connected subset $E$ spanning $[s_0,s_*]$ inside that slab, as in A9 §2. Choose states $p_0,p_*$ above $s_0,s_*$ respectively. On $E$ we have $1/2\le x_i<C$, with strict order of both $w_i$ and $x_i$. Also
$$
 x_i(p_0)\ge1-d,\qquad x_i(p_*)\le .5+2d.
$$
As in A9 §3, writing $e_i=v_i-u_i$, there are constants $m_i$ integral for odd $i$ and in $\mathbb Z+1/2$ for even $i$ such that
$$
 m_i-e_i\le F_i=\phi(w_i)-\phi(s)\le m_i+1/2+e_i. \tag{4}
$$
Indeed the sine inequalities from the signs of $\Delta_i$ allow an error $\arcsin(e_i/(2\sqrt{x_i y}))/(2\pi)<e_i$ at either edge of each allowed half-turn. The enlarged intervals with error $d$ are disjoint for each sign, so the index is constant on $E$. For $i<j$ we have at each state
$$
 x_j-x_i=e_i+2(u_j-v_i)+e_j>e_i+e_j. \tag{5}
$$

Write $w_i(E)=[\alpha_i,\gamma_i]$ by connectedness. Both endpoint lists are strictly increasing by compactness and strict pointwise order. Consider the pairwise disjoint time intervals
$$
 J_i=[\alpha_i,\alpha_{i+1}),\qquad 1\le i<N.
$$
**Every $J_i$ contains a time of squared radius at most $.5+2d$.** To see this start at $p_*$ and set $j=i+1$. While $w_i(p)\ge\alpha_j$, choose a new state $p'$ with $w_j(p')=w_i(p)$. This is possible since $w_i(p)<w_j(p)\le\gamma_j$. The quantity $x_j$ drops by $x_j(p)-x_i(p)$ at each step, bounded below by a positive constant on $E$ by (5). Thus the iteration ends with $w_i(p)\in J_i$. Its squared radius is below the starting $x_j(p_*)$.

Call $J_i$ bad if it contains a time of squared radius at least $.9$. Each bad interval contains both a low and a high time and thus a compact subinterval covering $[\alpha,\beta]$ in squared radius.

For each good $J_i$, set $j=i+1$ and suppose $m_i\ge m_j+1/2$. Start instead at $p_0$ and repeat the identical iteration, obtaining states $p_0,\ldots,p_f$ with $w_i(p_f)\in J_i$. At each step the loss in the common outer angle is at most $e_i(p)+e_j(p')$ by (4), since the inner times match. The total loss is bounded by
$$
 \sum_{a=0}^{f-1}(e_i(p_a)+e_j(p_{a+1}))
 \le x_j(p_0)-x_j(p_f)+d<1
$$
by (5) and telescoping the shifted $e_j$ terms. But $J_i$ is good, so $x_i(p_f)<.9$, forcing $y(p_f)>1.1>1+d$. Here the outer lift is at least four turns below $\phi(s_0)$ by §2. This contradiction and the alternating parity of the $m_i$ imply $m_{i+1}\ge m_i+1/2$ whenever $J_i$ is good.

Now group the intervals in pairs $J_i,J_{i+1}$ for odd $i\le N-2$. If one is bad, the union already contains a passage. If both are good, $m_{i+2}\ge m_i+1$. The two-start argument of A12 §3 applies directly to $w_i,w_{i+2}$ on $E$. Indeed $y$ reaches $1.10$ and $1.40$, $2\le x_i+y\le2+2d$, and (4) gives a drop of at least $0.48$ turn at each match. After at most $3P$ matches the squared radius has decreased by at most $6dP\le0.006$. The two terminal times in $[\alpha_i,\alpha_{i+2})$ have squared radii at least $0.894$ and at most $0.62$ respectively. Thus the union again contains a passage. There are $Q+1$ disjoint unions, which proves (2) by contradiction.

## 5. Summation

Use (1) in the subdivision and outward iterations in A13 §§2–3. Both use only subadditivity, transport, and a bound for oscillation on a fixed compact positive band. All three hold for the first-visit function $g$. In the notation of A13 use $B(u/2)$ in place of the local return allowance, and set $W=V+B(u/2)+10$. Take $m=40+3\lceil\log_2 W\rceil$. The discarded cost still satisfies $E\le40(m+4)^2 W$. At a shifted scale $pu$ use the original bound $B(u/2)$ and the band $[0.65/p,0.85/p]$. The new width condition is satisfied since
$$
 d(P+1)\le 2^{-m}(E+V+6B(u/2)+9)<1/1000
$$
by $m+4\le10W$ and $2^{-m}\le2^{-40}W^{-3}$. Inequality (2) therefore yields the same bound as A13 (2) with $W$ in place of its size parameter. In particular the coefficient of the passage count is $O(1+B(u/2))$.

Under the power or variable return and variation bounds
of A13 with $B$ in place of $C$, the passage summation in
A13 §§3 and 5 gives $\sum_j u_j U(u_j)<\infty$ with
$U(u)=\operatorname{osc}_{[u,1.005u]}g$ in original units.
Summing first-hit increments as in A13 §4 yields
$g\in L^1(0,1)$ and $vg(v)\to0$. Both hypotheses also give
$vB(v)\to0$. Thus $r(t)\phi(t)\to0$ by comparison at equal
radii. We still need to justify the integral at zero.

### Pairing the crossings

For this part assume only $r\in BV$ and $g\in L^1(0,1)$.
The improper integral exists and
$$
 \left|\int_0^t\phi\,dr-\int_0^{r(t)} g(v)\,dv\right|
                         \le \tfrac12\left(\operatorname{Var}_{[0,t]}r-r(t)\right).
                                                                    \tag{6}
$$
In particular the left integral tends to zero at the initial
point. Absolute convergence of the original Stieltjes integral
is unnecessary.

Here are details of the one-dimensional counting argument.
For any fixed time interval, almost every level has finitely
many visits, all strict crossings. Indeed omit endpoint levels,
values on a countable dense time mesh and local extremum
values. The last set is countable by taking maxima and minima
on intervals with rational endpoints. Counts of straddling
mesh edges on nested refining partitions tend increasingly
to the number of visits. Any finite set of distinct visits
can be put in disjoint neighborhoods, each containing mesh
values on both sides of the level. The counts integrate to
the partition variations, tending to total variation by
continuity. This proves both finiteness almost everywhere
and the integrated count formula. An isolated nonextremal
visit is a strict crossing.

On a compact interval of positive times, the integral of
$\phi\,dr$ equals the level integral of the sum of the visit
angles with signs $+1$ for upward and $-1$ for downward
crossings. Indeed use left-endpoint Stieltjes sums on the
same mesh. Their signed straddling sums converge almost
everywhere and are dominated by the visit count times the
supremum of $|\phi|$ on the compact interval.

Now take a prefix $[0,t]$ and form its signed level sum
directly. At almost every positive level $v$ the signs
alternate starting with $+1$ if there are visits. Leave the
first visit unpaired if the count is odd, precisely when
$v<r(t)$. Pair the rest consecutively. Each pair has absolute
angle difference **less than one turn**. In fact close the
intervening arc in both ways along the level circle. Both
closures are Jordan since the visits are consecutive. If
the signed difference in turns is $D$, the endpoints are
distinct, so $D$ is nonintegral. The two closing angles
lie in $(-1,0)$ and $(0,1)$, giving winding numbers
$\lfloor D\rfloor$ and $\lceil D\rceil$ about zero. Each
has magnitude at most one. Hence $-1<D<1$.

Thus the signed sum differs from $\mathbf1_{v<r(t)}g(v)$
by at most half the visit count less half $\mathbf1_{v<r(t)}$.
It is measurable, for instance by taking compact lower time
cutoffs decreasing to zero. For each fixed positive level
no sufficiently early visits occur.

Its level integral $P(t)$ therefore satisfies the bound (6)
in place of $\int_0^t\phi\,dr$, and $P(t)\to0$ by integrability
of $g$ and continuity of the variation function. Subtracting
prefixes gives $P(t)-P(s)=\int_s^t\phi\,dr$ for $0<s<t$ by the
compact formula. This proves (6) including the improper limit.

In the power case, $r$ has bounded variation because it is
a Lipschitz function of $r^{1-a}$ on $[0,1]$. In the variable
case this is assumed. Thus (6) applies and
$$
 \frac{xy}{2}-\pi\left(r\phi-\int_0^t\phi\,dr\right)
$$
extends continuously by zero. The compact polar charts and
last-hit straight truncations of [A11 §4](returns.md) give
Liouville regularity, and the same concatenation argument gives
the closed-curve conclusion. Only the passage summation above
uses the weight on variation. The pairing itself requires no
control on the number of full passages.

## 6. A condition on the number of visits

Suppose $\#r^{-1}(v)\le M(v)$ with $M$ nonincreasing and square
integrable. The consecutive-visit bound of §5 gives $B(u)\le M(u)$.
Counting straddling edges on any time partition and integrating
over levels gives $\operatorname{Var}r\le\int_0^1 M(v)\,dv<\infty$.
Monotonicity gives $vM(v)^2\le\int_0^v M(x)^2\,dx$, so
$B(v)=O(v^{-1/2})$ and $vB(v)\to0$.

For the first-hit sum, use the estimate from A13 §5 before
summing, with $B$ in place of $C$. Its geometric term
$u_j2^{20n_j}(1+B(u_j/2))$ is summable by the preceding power
bound. Each full passage across $[0.65u_j,0.85u_j]$ visits
$0.75u_j$ in its interior, so $Q(u_j)\le M(0.75u_j)$. The
remaining term is bounded by $u_j(1+M(u_j/2))^2$, summable by
integrating $(1+M)^2$ over the disjoint intervals
$[u_{j+1}/2,u_j/2]$. This gives the required first-hit sum
and completes the proof by §5.

## 7. An example with large inward winding

To illustrate the difference from A11, choose $u_1=1/4$, $v_n=\exp(-1/u_n)$ and $u_{n+1}=v_n/2$. On each disjoint time interval $[v_n,u_n]$ let $r(t)$ traverse $v_n,u_n,v_n,u_n$ linearly on equal thirds, and elsewhere put $r(t)=t$. Take $\phi(t)=1/r(t)+t/4$. This defines a Jordan arc since at equal radii distinct times have lift difference strictly between zero and one in absolute value. Each radius has at most three visits and the spread is at most $1/4$. Yet the inward excursion starting at $u_n$ costs at least $1/v_n-1/u_n-1/4$ turns, beyond every power of $1/u_n$. Thus no A11 bound on the earlier radius is available. Here $r\phi$ tends to one, so the endpoint conclusion forces squares on every initial tail of this example.

[The finite test](../RADIAL.md#equal-radii) checks (2) on an explicit profile. Sections 1–4 only use continuity and avoidance of the initial point after departure. The one-turn estimate in §5 uses injectivity. [Exact prefix checks](../SIGNEDCOAREA.md) illustrate the cancellation. An arbitrary Jordan arc may have large spread on one circle and no integrable majorant for its visit counts.
