# Signed area with repeated visits to centered circles

Status: Proof draft

## 1. A weaker return criterion

As in [L37](fibres.md), let $z$ be a Jordan arc starting at
zero, with squared radius $r=|z|^2$ normalized to have maximum
one and continuous angular lift $\phi$ in turns off the initial
point. Use first hits $T(v)$, first-hit angles $g(v)=\phi(T(v))$
and
$$
 B(u)=\sup\{|\phi(s)-\phi(t)|: r(s)=r(t)=v\ge u\}.
$$
Define $B_+(u)$ by the same supremum with both times at most
$T(4v)$, omitting the time restriction if $4v>1$. Count by
$Q(u)$ the maximum number of full passages in either direction
across $[0.65u,0.85u]$, with disjoint time interiors, **up to
$T(1.01u)$**. The restriction is on the end of each passage.

**Claim.** Suppose that $r$ has bounded variation and
$vB(v)\to0$ as $v\downarrow0$. A sufficient additional hypothesis
for a square-free arc to be Liouville regular is
$$
 B_+(u)=O(u^{-a}),\qquad Q(u)=O(u^{-b}),
 \qquad a,b\ge0,\quad a+b<1.                                     \tag{1}
$$
In particular, with $B$ in place of $B_+$ the endpoint
condition follows automatically from (1). There is no weight
on radial variation. The same finite concatenation conclusion
as in L33 follows. A Jordan curve assembled from finitely many
such arms and Liouville regular arcs contains a square.

More generally put $u_j=u_0(1.005)^{-j}$ with $0<u_0<1/8$,
$N_j=1+\log(1/u_j)$ and $B_j=B_+(u_j/2)$. In place of (1)
it suffices to have
$$
 \sum_{j\ge1} u_j(1+B_j)\big(N_j^{3/2}+Q(u_j)\big)<\infty .      \tag{2}
$$
The proof separates the cost of estimating first hits from
the cost of cancellations along the path. The passage term
in (2) still involves a product.

## 2. The signed integral

For this part assume only $r\in BV$ and $g\in L^1(0,1)$.
The improper integral exists and
$$
 \left|\int_0^t\phi\,dr-\int_0^{r(t)} g(v)\,dv\right|
                         \le \tfrac12\left(\operatorname{Var}_{[0,t]}r-r(t)\right).
                                                                    \tag{3}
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

Its level integral $P(t)$ therefore satisfies the bound (3)
in place of $\int_0^t\phi\,dr$, and $P(t)\to0$ by integrability
of $g$ and continuity of the variation function. Subtracting
prefixes gives $P(t)-P(s)=\int_s^t\phi\,dr$ for $0<s<t$ by the
compact formula. This proves (3) including the improper limit.

## 3. The angular error need only be paid at the starting intervals

Fix a small $u$ and rescale squared radii by $u$ as in L37.
In this section use $\Omega(I)=\operatorname{osc}_{v\in I}g(uv)$,
$R=1/u$, $N=1+\log R$ and $B_*=B_+(u/2)$ in original units.
A crossing of a band $I$ is a time interval on which the
rescaled squared radius stays in $I$ and runs from one end to
the other. On the crossing from the last $\min I$ before the
first $\max I$ to that first hit, let $A(I)$ be the angular
oscillation. For $I\subset[1,R]$ with $\max I\le4\min I$,
$$
                        |A(I)-\Omega(I)|\le2B_* .                \tag{4}
$$
Indeed every visit on that crossing occurs before the first
hit of four times its own level, or there is no such cutoff.
Each first-hit value can be compared to a crossing value at
the same level, and conversely.

Unlike $\Omega$, the function $A$ need not be subadditive.
But whenever $I<J$ and $T_*=2J-I$ satisfy the domain and width
conditions of [L230 §2](laggedradial.md), we have
$$
                 A(T_*)\ge\min(A(I),A(J))-4.                   \tag{5}
$$
This is precisely the argument on **actual crossings** of
[L34 §2](returns.md). Use the independent fourth time on the
output crossing and impose $x+y-a-b=0$ there. The three other
angular equations use times between extremizers on the two
input crossings. There is no need to compare to first hits
between steps.

Write
$$
 U=\Omega([1,1.005]),\qquad V=\Omega([1.01,3]).
$$
Cut the two bands as in L230 and select pieces maximizing
$\Omega$ separately. Each selected crossing has oscillation
at least the corresponding full $\Omega$ divided by
$4000\sqrt M$ minus $2B_*$, by (4), subadditivity of $\Omega$
and $M$ as in L230. Apply (5) to the selected pair and then
the earlier outputs in the delayed iteration. The final actual
crossing lies at or after $T(1/4)$ and before or at $T(1)$ in
original units, hence has bounded angular oscillation depending
only on the arc. With $O(N)$ steps and $M=O(N)$ we obtain
$$
              \min(U,V)\le C_z\sqrt N\,(B_*+N).                 \tag{6}
$$

## 4. A narrow interval and the passage count

We claim, at the scales of (2),
$$
 U\le C_z\left(N^{5/2}+(1+B_*)N^{3/2}+
                         (1+B_*)Q(u)\right).                    \tag{7}
$$
If (6) bounds $U$, this follows at once. Otherwise take
$V\le C_z\sqrt N\,(B_*+N)$. Put $W=V+B_*+10$ and
$m=40+3\lceil\log_2 W\rceil$.

Repeat the eight-way subdivision of
[L36 §2](summation.md) on $[1,1.01]$ down to length $2^{-m}$,
now calling a child high when its $\Omega$ exceeds
$$
              L_0=V+4B_*+4(m+4)+1 .
$$
Two nonadjacent high children would give two actual crossings
of angular oscillation exceeding $L_0-2B_*$. Holding the first
fixed, iterate (5) until the minimum of the output reaches
$1.01$. As in L36 this needs at most $m+4$ steps, all bands
staying inside $[1,1.07]$. The last actual crossing would have
oscillation greater than $V+2B_*$, impossible by (4). Therefore
at each cut retain just the one or two adjacent high children,
or one arbitrary child if none are high. Length decreases by
at least a factor of four at each cut.

The final interval $[p,p(1+d)]$ satisfies
$$
 \begin{aligned}
 U&\le\Omega([p,p(1+d)])+E,\\
 K'&=\Omega([p(1+d),2p(1+d)])\le V+E,\qquad
 E=8(m+4)L_0.
 \end{aligned}
$$
These follow by adding the discarded oscillations, using $V$
for the portion to the right of $1.01$. The threshold is no
larger than the L36 threshold with $B_*$ as return allowance,
so $E\le40(m+4)^2 W$. In particular
$$
 d(K'+6B_*+9)\le2^{-m}(V+E+6B_*+9)<1/1000
$$
by $m+4\le10W$ and $2^{-m}\le 2^{-40}W^{-3}$.

Apply [L37 §§2–4](fibres.md) at scale $pu$. To verify the
localizations, all comparisons to the first hit or between
visits at equal radii in the middle and outer crossings use
levels at least $pu$ and times at most $T(2p(1+d)u)$.
This includes the cluster values at the separating radius,
taking first-hit sequences inside the same bands. Thus $B_*$
suffices there. The inner matches identify **the same time**
and need no return allowance. The ordered inner times are
at most the first hit of the upper middle target, hence at
most $T(1.01u)$. Use the passage band
$[0.65/p,0.85/p]\subset(0.62,0.894)$ in the shifted units.
Every disjoint passage counted in the contradiction of L37
is therefore covered by our $Q(u)$. The test gives
$$
 \Omega([p,p(1+d)])=O\big(K'+(1+B_*)(1+Q(u))\big).
$$

Condition (2) gives $B_*=O(1/u)$ on our scales and hence
$m=O_z(N)$. Keeping the sharper $E=8(m+4)L_0$ yields
$E=O_z(N^{5/2}+B_*N^{3/2})$ by (6) in the present case.
This proves (7).

## 5. From the sum to a continuous primitive

Hypothesis (1) implies (2) by geometric summation. Under (2),
inequality (7) gives $\sum_j u_j U(u_j)<\infty$, since
$\sum_j u_j N_j^{5/2}<\infty$. For $u_j\le v\le u_{j-1}$,
$$
               |g(v)|\le |g(u_0)|+\sum_{i=1}^j U(u_i).
$$
The right sides are summable with weights $u_j$ by reversing
the sums and using $\sum_{j\ge i}u_j=O(u_i)$. Hence
$g\in L^1(0,1)$ and $vg(v)\to0$. The global hypothesis
$vB(v)\to0$ now gives $r(t)\phi(t)\to0$ even for visits
beyond the time cutoff in $B_+$.

By (3) the primitive
$$
      \frac{xy}{2}-\pi\left(r(t)\phi(t)-\int_0^t\phi\,dr\right),
                       \qquad z=x+iy,
$$
extends continuously by zero. The compact polar chart argument
and last-visit straight truncations in [L34 §4](returns.md)
apply verbatim, using bounded variation of $r$ on compact
intervals and the convergence just proved at the endpoint.
This gives Liouville regularity. The use of Asano–Ike for
concatenation and the closed-curve square conclusion is the
same as in [L33 §5](radial.md).

## 6. A strict difference in the hypotheses

The following arc satisfies (1) with $a=1/2$, $b=0$, while
both the power and variable weighted variation conditions
in [L37](fibres.md) fail. This compares hypotheses only.

For $j\ge1$ put $h=4^{-j}$ and $n=2^j$. Traverse a block
outward with angle $\theta$ modulo one turn, $0\le\theta\le n$,
and squared radius
$$
      r=h\left(1+\frac{\theta/n+\tau(\theta)}{100}\right),
      \qquad \tau(\theta)=2\operatorname{dist}(\theta,\mathbb Z).
$$
Join the end at $1.01h$ to the next larger block's beginning
along the positive real ray, continuing to squared radius one
after the largest block. Parameterize on successive intervals
accumulating only at the initial point zero. A continuous lift
on positive times uses integer offsets between blocks.

The blocks are disjoint in radius. Within a block two times
differing by a positive integer in $\theta$ have strictly
increasing radius. The ray meets that block only at integer
$\theta$, where the squared radii run from $h$ to $1.01h$.
Thus the connecting segments meet it only at the prescribed
ends and the construction is a Jordan arc. All points of a
block have $h\le r\le1.02h$. No later squared radius can be
less than an earlier one divided by $1.02$, so $Q(u)\le1$.

Each block costs exactly $2hn/100$ in radial variation by
summing the two linear pieces per turn. The sum is finite,
and so is the variation of the ray segments. At any common
level the lift spread is at most $n$ within the block and
its adjoining ray, whence $B(u)=O(u^{-1/2})$. The level
$1.01h$ is reached in the first turn and at the end, so
$B(1.01h)\ge n-1$. Any power upper bound on $B$ must therefore
use exponent at least $1/2$. Yet each block contributes at
least a fixed positive constant to the variation of $\sqrt r$,
by dividing its radial variation by $2\sqrt{1.02h}$. This
also excludes bounded variation of $r^{1-a}$ for $1/2\le a<1$.
Moreover $B(r/2)\ge n-1$ throughout that block, so the integral
of $B(r/2)$ against $|dr|$ diverges. The visit count at
$1.01h$ is at least $n$, which likewise rules out a decreasing
square-integrable visit majorant by integrating its square
over $[h/2,h]$ in each block.

[The finite signed coarea checker](../SIGNEDCOAREA.md)
computes the cancellation in (3) for piecewise affine data.
The proof leaves open how to handle unrestricted returns.
In particular, ordinary radial variation can be infinite,
and (2) does not follow from bounded variation alone.
