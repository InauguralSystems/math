# A323 · A mirror with small coils on both straight pieces

Status: Proof draft

## 1. Two tests at different scales

Use the connected locked arc of [L337](lockedpair.md). Call the
unshifted module $Y$, its reflected normal offset $W$ and the
two straight neighborhoods $X,Z$ as in that proof. We **cap
$Y$** so the cap uses the exact strands of an L72 module.
A cyclic relabeling by two places calls the capped corner $W$
if desired.

There are two results.

* For **any prescribed finite list** of cap angles in a small open
  interval, one can put much smaller coils on the two straight
  pieces so that the original arc stays square-free and **each**
  listed cap creates squares passing the strict joint test with
  unbounded sums along shrinking copies. The same configuration
  has a gap angle where every sum tends to zero. This includes
  lists growing to arbitrarily fine meshes.
* There is a local obstruction to growing the small coils. In a
  steep part of the mirror, if their sizes exceed a constant
  times the normal offset, the **old** arc already has a square.
  The bound allows disjoint slots touching end to end on both
  straight pieces.

The first test shortens the **large** coil while retaining the
tiny coils. Shortening by size as in [A319](strandcaps.md)
prevents this particular use of two deep corners. Also $W$ is
a parallel curve to a reflected coil. We do not identify it
with an exact L72 insertion at the large scale. These are local
tests, not an example defeating every cut in L340.

## 2. Coordinates and a cap with a moving partner

Use the unit square coordinates of A308 §2, centered at the
respective unit corners. Write the points in these four frames
as $(x,a),(y,b),(z,d),(w,e)$. Put
$$
      (p,q)=(y+b,y-b),\qquad (p',q')=(w-e,w+e).
$$
Thus the reflected point has identical coordinates. The square
equations become
$$
            (p,q)=(x+d,z-a),\qquad (p',q')=(x-d,z+a).          \tag{1}
$$
The two changes of frame are similarities of ratio $\sqrt2$,
one reversing orientation.

Fix $N\ge7$ in A308. On the large module use the open radial
cap from $U(t)$ to $V(t)$ in A319 §2, with $t=4\pi+\theta$.
On a short interval of angles near
$\pi/4+\arctan(1/8)$ both coordinates of the circle
$(p,q)=(\cos t+\sin t,\cos t-\sin t)$ have nonzero derivatives.
The same holds on the two spiral strands in module units,
since their radial errors and first derivatives there are
less than $10^{-10}$.

For a sufficiently small **positive** offset in A308, the
image of $W$ in the primed frame meets the open radial cap
in the unprimed frame in exactly two points. To see the sign,
reflect $W$ back into the physical $Y$ frame. It is the
normal offset of the line oriented from left to right, using
the normal which is upward on the exits. The increasing-angle
$U$ strand moves inward and the decreasing-angle $V$ strand
moves outward, each with strictly nonzero normal component in
that radial sense. At a fixed polar angle, the sign persists
on re-solving for the angle, since the unperturbed tangents
have nonzero angular speed. Both displaced points are inside
the gap for sufficiently small offset. There are no other
intersections. The closed radial segment on the unperturbed
line has just the two transverse endpoint contacts, since
the two visits are adjacent. Use compactness away from them
and the implicit function theorem at them. This works on a
closed subinterval of angles of positive length at fixed $N$.
The offset may be chosen much smaller than the minimum gap
on that interval.

Follow one of these two intersections, writing its coordinates
as $(x_0(\theta),z_0(\theta))=(p,q)=(p',q')$ in (1) with $a=d=0$.
The functions $x_0,z_0$ are strictly monotone on a sufficiently
short interval, by the derivative observation above and $C^1$
convergence as the offset tends to zero. The two coordinate
functions on the other branch are also strictly monotone.
Thus distinct prescribed angles give distinct first coordinates
and distinct second coordinates on the chosen branch. Fix an
additional angle such that **neither coordinate on either branch**
agrees with the corresponding chosen coordinate at any listed
angle. Only finitely many values must be excluded.

Choose the unit-piece scale $\mu=\delta^2$ sufficiently small
as in A308 so that all these $X,Z$ positions lie well inside
their straight neighborhoods. The quantities $x_0,z_0$ now
include this factor $\mu$. The original arc with the shifted
mirror is square-free by A308.

## 3. Planting two tiny coils per listed cap

For each angle on the list put a rounded L72 module on $X$
centered at $(x_0+\eta,0)$ with scale $\eta$, and one on $Z$
centered at $(z_0+2\eta,0)$ with scale $2\eta$. Use the
unreflected module on $X$ and the reflected one on $Z$.
Take slot half-lengths $1.5$ times the respective scales. At
fixed finite list and sufficiently small $\eta>0$ all slots
are disjoint on their respective lines. Choose any large
finite lap count $M$ for each.

**Old square exclusion is uniform in $M$.** If this failed
as $\eta\to0$, a square would use an inserted point and have
bounded size by the equal spans and the bounded horizontal
range of the locked arc. A positive limit is impossible by
original square exclusion. A collapse is at one of the finitely
many straight sites, where a single module with straight exits
excludes a square by A301 §4. The same separation gives
simplicity. Here one first fixes the list, the large module
and its offset. There is no claim of a uniform lower bound
on the allowed $\eta$ as any of these change.

Now test any one of the listed caps. At the ideal circular
limits of the two new modules the **leftmost points** are
exactly $(x_0,0)$ and $(z_0,0)$. Thus (1) gives a square.
In the two angular variations both input velocities are vertical,
so $(\dot p,\dot q)=(\dot d,-\dot a)$ ranges freely over the
plane and $(\dot p',\dot q')=-(\dot d,-\dot a)$. The tangent
to the cap and the tangent to the displaced spiral are
transverse at the intersection of §2. Consequently imposing
the two output normal equations gives a nonsingular derivative.
The full four-parameter square equations are transverse as
well. The cap point stays strictly interior, even though its
distance to an endpoint may be very small.

For fixed $\eta$, take actual times near $\pi+2\pi n_X$,
$\pi+2\pi n_Z$ on either leg of the tiny modules. As
$n_X,n_Z,M-n_X,M-n_Z\to\infty$ there is $C^1$ convergence
to the two circular arcs in these angular charts, with the
sign of rotation reversed at $Z$. Transversality preserves a
solution for every such pair of sufficiently deep laps with
sufficient laps to spare. It uses the two selected tiny coils,
the open cap and an old point of the displaced mirror.

## 4. The very same area and turn integer

Give the local test any fixed positive period $P$, and shrink
the entire arc by $\lambda\to0$. Use $B,T$ in the order
$W+Y-X-Z$ of [A305](turncalm.md). For a fixed list, fixed
$\eta$ and fixed large-module geometry the estimates are
$$
 \begin{aligned}
 B&=\pi(\lambda\eta)^2(4n_Z-n_X)+O(\lambda^2),\\
 T&=T_0+2\pi(n_Z-n_X)+o(1).
 \end{aligned}                                                \tag{2}
$$
Indeed at the named angular parameters the contributions to
the primitive in each module relative to its straight end
are its signed squared scale times half the angle, up to
bounded error. The lifted direction differs from the signed
angle by a quantity with a limit on each deep leg after
removing its constant real lift. Translation terms at the ends
are bounded. Complete coils have zero net turn between the
straight ends and integral of order their squared scale in
excess of the chord. The fixed large-module lengths and angle
ranges are bounded here. The two cap turns have magnitude
less than $\pi$. These are the estimates of
[A310 §2](steercoils.md) and [A309 §6](twopivots.md).
The constant $T_0$ uses the circular tangent directions on
the actual lifts, including the chosen legs. It is bounded
independently of the lap counts. In particular the integer
part of each leg lift is fixed by its orientation and the
short turns through the module, independently of $M$.
For example one can read the lift on $U$ from the left exit
and on $V$ from the right exit, using zero net turn.
Reversing travel on a module does not negate its depth.

Choose the two legs at the circular solution to give the
strict negative determinant sign of L247. This is possible
since transversality gives a nonzero determinant and switching
one leg reverses its column. As in A309 §7 this keeps
$T_0+\pi/2$ away from odd multiples of $\pi$.
For any target $q_*\in(0,1)$ choose
$$
 \begin{split}
 k&=\lfloor1/\lambda\rfloor,\qquad
 |T_0+\pi/2+2\pi\ell-2\pi k|<\pi,\quad \ell\in\mathbb Z,\\
 n_X&=\operatorname{round}
 \frac{P(k-q_*)}{3\pi(\lambda\eta)^2},
 \qquad n_Z=n_X+\ell .
 \end{split}
$$
Take $M$ large enough for all listed tests, for example
$M=\lceil\lambda^{-4}\rceil$ eventually at fixed $\eta$.
Then $\ell=k+O(1)$ and (2) gives
$B=P(k-q_*)+o(1)$. The actual squares pass both strict
inequalities and $k-B/P\to q_*$. Their sums diverge. No
arbitrary choice of turn integer after fitting the area is used.

## 5. A position opposite gaps

Use the additional angle chosen in §2. For sufficiently small
$\eta$ no square on this cap can involve any active point of
the tiny insertions, uniformly in $M$. Otherwise as $\eta\to0$
the positive limit has a cap point and a point at a planted
$X$ or $Z$ site. They are macroscopically separated in the
unit piece. Such a square must use the four designated
neighborhoods. Indeed by taking $\delta$ sufficiently small
this holds for all such squares by the positive unit-square
limit of A308 §5, since the cap is inside the same small disk
as the changed large module. The connector alternatives at
$X,Z$ are excluded there as well. In detail the cap gives
$|y|,|b|\le 2\mu$, while $a,d\ge0$ and $e\le2\mu$ give
$a+d\le4\mu$. Thus $x,z,w$ are $O(\mu)$ by (1), far from
the connectors at distance $\delta$. Hence in that limit
$a=d=0$ and the cap point must be one of the two intersections
of §2. Neither of its two input sites is a planted site,
a contradiction.

Without active tiny corners, every partial primitive needed
for a square costs $O(\lambda^2)$ at fixed geometry, since
the tiny modules occur only as whole excursions. In particular
the additional angle works even for the unfiltered test.
The constants in this and the preceding sections may depend
on the finite list. Given successively finer finite meshes,
first choose the sites and $\eta$ for each mesh, then take
$\lambda$ sufficiently small and $M$ sufficiently large
to get divergent lower bounds on every mesh hit and a vanishing
bound at the chosen gap angle. Thus even success on many
sampled angles cannot replace a proof for all caps.

**A quantitative gap test.** On a smaller closed angular
interval take the two primed graphs $q'=g(p')$ of the
displaced mirror to have slope at least 8 as in §6. The cap
line is $q=rp$ with $|r|<.13$. Keep this mirror fixed and
suppose the banks have arbitrary disjoint arrays of sufficiently
small scales. Consider squares on the cap involving both
active banks. They must use one of these two graph charts.
Indeed as the largest small scale tends to zero, any contrary
sequence limits to a straight-bank match as above, and
the two intersections are interior to the charts. Here the
bank arrays are confined to the two straight neighborhoods
of the unit corners.

Write $m$ for the larger of the two participating bank scales.
From (1) and $g(x_0)=r x_0$ on this branch we obtain
$$
        g(p')-rp'=2a+2rd,\qquad
        |p'-x_0|\le 2(1+.13)1.01m/8<.3m.
$$
Consequently $|x-x_0|<1.32m$ and
$|z-z_0|\le |r|(.3+2.02)m+1.01m<1.32m$.
The center of the larger active module is therefore within
$2.5m$ of its projected site. Thus one can exclude two-active
hits by choosing an angle, on **both** intersection branches,
avoiding the intervals of radius $2.5$ times the individual
scale about each center in its own coordinate. Each such
interval has an angular preimage of length at most five times
the scale divided by the minimum absolute coordinate speed
on that branch. Alternatively, if the maximum bank scale is
$\eta$, it suffices on each branch to have **one** coordinate
farther than $2.5\eta$ from all its bank centers. A gap just
at the unperturbed center with no margin does not give these
estimates. With one active bank corner left, the single-depth
bound of [A306 §3](returnturns.md) excludes a passing sum
bounded away from zero on shrinking copies with fixed large
geometry. Indeed all other angles and scaled primitive costs
are uniformly bounded, even for many tiny modules, by the
zero full turn and summable squared scales of complete slots.

## 6. Where a crowded attack would create an old square

The following quantitative obstruction does not rely on a
gap in the slots. Retain the coordinates of (1), allowing
a common change of scale in all four frames. Suppose the
two **old** large arcs contain graphs
$$
      q=f(p),\qquad q'=g(p'),\qquad
      8\le f',g'\le8.02,\quad |f-g|\le\epsilon
$$
on $J=[p_0-4h,p_0+4h]$, where $0<\epsilon<h/100$.
Write $F=(f+g)/2$ and $I_b=[p_0-bh,p_0+bh]$.
Take the straight banks over $J$ and $F(J)$, with arbitrary
disjoint horizontal slots of the A311 type on each. Assume
the portions over these base intervals are available in full,
all modules meeting them have scales at most $\eta<h/100$,
and every active part lies in radius $1.01$ times its scale
and contains the intact return turn from $2\pi$ to $4\pi$.
Either handedness works. The slots have half-lengths between
$1.1$ and $2$ times their scales. It suffices to consider
finite arrays in these windows, as for slots accumulating
only at a different point. Assume separated corner neighborhoods
as in A308, so the equations there give positive squares.

**Claim.** If the old patch is square-free then every $X$ slot
centered in $I_{1/2}$ and every $Z$ slot centered in
$F(I_{1/2})$ has scale less than $\epsilon$.

To apply the claim to the mirror, take a small angular
subinterval of §2. The slope of each circular profile there
is $-\cot(\pi/4-\theta)$ and is positive, since
$$
     \frac{dq}{dp}=-\frac{\cos\theta+\sin\theta}
                         {\cos\theta-\sin\theta}.
$$
Choose it around the point of slope $8.01$, keeping the
slopes strictly between 8 and 8.02. This applies to the old
spiral profiles too, by the small radial derivatives, and
to their normal offsets for sufficiently small offset.
In coordinates of the large module one may take $\epsilon$
to be, for example, 20 times the normal offset. Indeed (1)
scales distances by $\sqrt2$ on these two frames and the
graph slopes are bounded by $8.02$. The intervals can be
chosen with a fixed margin in the original charts.
If the slots on the banks are large compared to the offset,
making them very numerous does not help in this angular region.

### The image of the second bank

Each point $(z,d)$ of the $Z$ bank determines the position
$(x,a)$ required at the $X$ bank for an old square,
$$
 z=\frac{f(x+d)+g(x-d)}2,\qquad
 a=\frac{g(x-d)-f(x+d)}2.                                   \tag{3}
$$
The first right side is strictly increasing in $x$.
For the central windows it has a unique solution by the
endpoint margins. The resulting map is injective, since for
fixed $x$ the second right side is strictly decreasing in $d$
and the first then gives $z$. Its image is therefore a simple
arc, denoted by $D$. The bounds
$$
 |z-F(x)|\le .01|d|,\qquad
 |a-(g(x)-f(x))/2+8.01d|\le .01|d|                          \tag{4}
$$
follow by integration of the derivative estimates. In
particular a straight point has $|a|\le\epsilon/2$.
An active point of a $Z$ module of scale $v$ centered at
$z_*$ must have $|F(x)-z_*|<1.03v$.

Both the $X$ arc and $D$ have left-to-right crossings of
the rectangle $I_2\times[-h,h]$, entirely away from its
horizontal edges. To see this, take the first bank up to
ordinary straight points or slot endpoints near the ends of
$I_3$ and the second near the ends of $F(I_3)$, at distance
at most $4\eta$ from each specified end. Their intermediate
positions stay in the charts by the slot bounds. For $D$
use (4) and $F'\ge8$ to place its two ends, with
$|a|\le\epsilon/2+8.02\cdot1.01\eta<h$ throughout.
Clip each path from its last left hit before a first right
hit. If the two original arcs are disjoint in the rectangle,
a connected subarc of either one wholly inside the rectangle
cannot have two points at the same abscissa, one strictly
above and one strictly below **all** points of the other
at that abscissa. Otherwise vertical paths to the top and
bottom would violate separation by the other's crossing.

### The two growth inequalities

Suppose an $X$ slot with center $x_*$ in $I_1$ has scale
$u\ge\epsilon$. Throughout $|x-x_*|\le .4u$ its intact
turn supplies two points with heights above $.9u$ and
below $-.9u$. This follows by crossing each vertical line
on the two half turns, with radii at least $u$.
The turn stays in the rectangle. If there is no old square,
the separation observation forces a point of $D$ of absolute
height at least $.9u$ at each such $x$. By (4) each comes
from an active $Z$ slot. Their possible $F(x)$ intervals
$[z_*-1.03v,z_*+1.03v]$ are pairwise disjoint by the
$1.1$ margin. A **single** such interval must cover the
whole $F$ image of the abscissa interval. Thus
$$
                    2.06 v\ge8\cdot .8u,\qquad v>3u .       \tag{5}
$$
We may take $|F(x_*)-z_*|\le1.03v$.

Conversely take a $Z$ slot at $z_*\in F(I_1)$ with
$v\ge\epsilon$. On its intact turn, the two half turns
of the image each cross the abscissa $x=F^{-1}(z_*)$
since the turn's real-axis endpoints alternate sides and
have $d=0$. At these crossings $|z-z_*|\le.01\cdot1.01v$
by (4), so $|d|>.9v$ with both signs. The image heights
are above $6.6v$ and below $-6.6v$. By separation, at
this abscissa there must be a point of the $X$ bank at
absolute height at least $6.6v$. Thus it belongs to an
active slot with
$$
          u\ge 6.6v/1.01>6v,\qquad
                 |x_*-F^{-1}(z_*)|\le1.01u .                 \tag{6}
$$
All the indicated turn arcs stay strictly inside the rectangle
since the centers are central and $\eta<h/100$.

Start at any alleged slot of scale at least $\epsilon$ in the
half windows of the claim. Alternating (5) and (6) more than
triples the scale at each step. The centers, measured in
$x$ coordinates for both banks, move by at most twice the
new scale per step. Before reaching $\eta$ their total
displacement is at most $3\eta$, so the iteration cannot leave
$I_1$. The next scale would have to exceed the allowed maximum.
This proves the claim.

The bound depends on the offset. It leaves precisely the
possibility used in §§3–5 of planting much tinier coils
after the mirror has been fixed. It does not rule out every
continuous coverage mechanism or provide a tip defeating
size-ordered shortening.
