# A322 · Turning three corners about the fourth

Status: Proof draft

## 1. Which three radii match?

Use three different [L72](interleaved.md) slots near the corners
$X_0,Y_0,Z_0$ of a square $X_0Y_0Z_0W_0$ in counterclockwise order.
The stationary corner is $W_0$, with $Y_0$ opposite it. Use a
length unit $\mu$ small compared with the side. Write
$$
 X=X_0+\mu x,\quad Y=Y_0+(1+i)\mu y,\quad
 Z=Z_0+i\mu z,\quad W=W_0+\mu w .
$$
The exact square equations are
$$
               x+z=2y,\qquad w=(x-z)/(1+i).                 \tag{1}
$$
Indeed given the vector $X-W$ the two other vertices are
$W+(1+i)(X-W)$ and $W+i(X-W)$.

Holding $W=W_0$ therefore requires $x=y=z$. The three circular
tracks centered on the reference corners have the common turning
family precisely at the radii $\mu,\sqrt2\mu,\mu$ in that order
(up to a common factor). A common arc with other centers would
also force the three normalized circles to coincide, since
distinct circles have at most two common points.

Here are two distinctions for the actual coils.

* If the fourth point belongs to the **bare** model and all
  three centers are the exact reference corners, that model
  already has the center square. This alone is not an exclusion
  for centers nearly matched, or a fourth point on an insertion.
* The radial caps are not on the limiting circles. In unit
  module coordinates put $f(t)=\exp(-100e^t)$. The two caps
  of [A319 §2](strandcaps.md) lie between the visits at clocks
  $(t,t+2)$ or $(t+2,t+2\pi)$. Either cap has normalized
  radius at least $1+f(t+2\pi)$. For bounded $t$ this is
  separated from one, however small the separation. If two other corners
  are deep on their coils, their normalized radii tend to one.
  Here deep points are at strand times tending to infinity or
  on the terminal join. For terminal roundings the same conclusion
  uses rounding diameter $o(1)$ in module coordinates, as can
  be arranged in [A301 §4](twincoils.md).
  Thus the fixed point $W_0$ cannot complete these to a square
  on the cap. This also excludes $w=o(1)$ under center errors
  $o(\mu)$ and relative radius errors $o(1)$, by (1). This
  argument uses bounded cap times, with no uniform lower bound
  on $f(t+2\pi)$ over unbounded times.

For moving $W$ one has the additional exact identity
$$
                     |w|^2=|x|^2+|z|^2-2|y|^2 .              \tag{2}
$$
Consequently a bounded-time cap at $Y$ with deep $X,Z$ is
impossible even allowing $W$ to move. A bounded-time cap at
$X$ with deep $Y,Z$ requires $|w|^2=|x|^2-1+o(1)$, and likewise
at $Z$. At the level of turns, two deep retained corners at $X,Z$
also have *equal* leading lap areas at exact matching. The
unequal pair of concern in [A310 §2](steercoils.md) includes
the larger coil $Y$. At **exact** matching, the ordering of
[A319 §3](strandcaps.md) shortens both equal-sized outside
coils together when both are deep enough to require shortening.
This alone prevents two remaining deep partners among the three
if any is shortened. Approximate matching does not give this
simultaneity.

## 2. Old completions already wind around the fixed point

The very small positive radial heights on the **old** spirals
produce a useful obstruction in the case left by (2). Consider
a sequence of reference squares and triples of slots with the
following properties.

* The side divided by $\mu$ tends to infinity. The three center
  errors divided by $\mu$ tend to zero, and the radii divided by
  $\mu$ tend to $1,\sqrt2,1$.
* All three lap counts tend to infinity. Use either handedness
  and any frame rotations. The preserved turns are as in
  [A301 §4](twincoils.md).

For any positive integer $M$ there exist fixed $0<a<b$, with
$b$ as small as desired, such that for all sufficiently late
triples the possible values of $w$ from three **old** corners
include a continuous polar graph over $a\le|w|\le b$. Its
lifted angle changes by more than $2\pi M$ from the outer to
the inner circle, in the winding sense of the $X$ module.
There is also such a graph in the sense of the $Z$ module on
the **same** annulus. This counts geometric completions, with
no turn test on them. Just one old square would contradict
square exclusion.

To prove it, use the intact increasing-angle parameter on
the $U$ strand at $X$, first with the exact center and size.
Allow reflection in the form
$$
 x=R e^{i\phi},\qquad R=1+f(t),\qquad \phi=\phi_0+\sigma t,
                \qquad \sigma=\pm1 .
$$
Fix a finite interval $[T,T+2\pi(M+4)]$ with $T>2\pi$.
For the moment take $y,z$ on the unit circle. Since $1<R<3$,
there are two transverse solutions of $2y-z=x$. Take
$$
       y=e^{i(\phi+\theta)},\qquad z=2y-x,\qquad
       \cos\theta=\frac{R^2+3}{4R},\qquad 0<\theta<\pi/2 .
$$
The derivatives in the two free angles are $2iy,-iz$,
independent because the triangle is noncollinear. Also
$$
 |w|=\sqrt{R^2-1},\qquad
 w=(1-i)e^{i\phi}(R-\cos\theta-i\sin\theta).
$$
Thus the radius has strictly negative derivative. The angle
minus $\phi$ has a continuous lift in $(-3\pi/4,-\pi/4)$.
The radius drops by many orders of magnitude, and the angle
keeps the signed winding of the $X$ strand.

Use the true $y,z$ on interior turns. Lift the two solution
angles in their respective frames, reversing parameter signs
for reflected frames. Add whole laps so these bounded ranges
of angles stay arbitrarily far in lap count from both ends.
In these variables the two curves converge in $C^1$ to the
unit-circle charts. The $X$ errors from its frame-adjusted
nominal curve also tend to zero in $C^1$. On the **fixed**
interval the two-angle Jacobian is bounded away from zero.
By the implicit function theorem the perturbed solution exists
throughout and converges in $C^1$ to the indicated branch.
One may cover the interval by finitely many smaller charts and
glue by local uniqueness. The estimates are uniform in the
rotations by rotating all coordinates by $-\phi_0$ first and
choosing initial angle lifts in bounded intervals. The two
handedness choices are finite.

The perturbed radius is still strictly decreasing since its
limiting derivative is bounded away from zero on this compact
interval. Take $b,a$ equal to the nominal radii at the two
times one turn in from the ends, respectively. The inverse
times at these radii converge to those times. Restricting the
graph gives the asserted winding. Interchange $x,z$ for the
second graph, negating $w$ in (1). This uses the same $a,b$.
No estimate uniform in the chosen number of turns is claimed.
The comparisons use limits at fixed $a,b$ before asking for
larger $M$.

## 3. What a fourth arc must do

Suppose an old arc reaches from $o(\mu)$ of $W_0$ to distance
at least $c\mu$ from it, for some $c>0$. Take $b<c$ and a
subarc crossing the annulus from $a$ to $b$ in normalized
coordinates without leaving it. If the original patch is
square-free, this subarc must miss both graphs. Its continuous
lifted angle, minus the lifted graph angle evaluated at the
current radius, then stays strictly between two successive
multiples of $2\pi$. Hence its net angle change differs from
the graph's by **less** than $2\pi$ in the outward direction.
In particular:

* Opposite handedness at $X,Z$ is impossible for such a
  square-free sequence. Take $M=3$ and use the two opposite
  signs.
* For either choice of handedness, a crossing with bounded
  angle oscillation is impossible once $M$ exceeds that bound
  in turns by more than one. The crossing need not be a graph
  itself, and neither a tangent at $W_0$ nor a bound on
  arclength is being used.

One may also use an arc of **new** points here if it has a
parametrized approximation by the old trace with normalized
uniform distance tending to zero and its angle is controlled.
To justify this, first restrict to a compact annulus
strictly inside $[a,b]$, keeping a spare turn at each end by
starting with larger $M$. An old *parametrized* subarc uniformly
close to the crossing, with its ends beyond the restricted
annulus, has the same angle control up to $o(1)$ since the
radii are bounded away from zero. Proximity of unparametrized
sets alone does not give this conclusion.

## 4. How much of this is automatic for L340?

Keep the [A311 §1](slidingcuts.md) assumptions on slots and simple
$C^1$ scaling limits off the tip, allowing limiting squares.
Use signed model arclength parameters through the insertions
in the chosen order. Suppose there is a fourth point on the
old patch at $o(\mu)$ from $W_0$ with outward parameter $s$
tending to zero. Then a necessary condition for square exclusion
in §2 is
$$
                              s=o(\mu).                        \tag{3}
$$
Thus the absence of a straight line at the fourth point does
not by itself allow a square-free match. This statement allows
arbitrarily dense intervening slots.

Suppose to the contrary $s\ge c_0\mu$ on a subsequence.
Rescale the model by $s$ and pass to a $C^1$ limit near parameter
one on that arm. There is a fixed small relative interval around
$s$ with model speed in some horizontal direction at least $.99$.
Call the scale of the slot containing the fourth point $m$,
zero if there is no such slot. Pass to a further subsequence.

**If $m=o(\mu)$**, go outward to the end of this slot if
necessary. The new starting point is on the model and still
at $o(\mu)$ from $W_0$. Continue outward a fixed sufficiently
small multiple of $s$ in model arclength, extending to a slot
end if needed. The extension is $o(s)$, so the whole interval
lies in the chosen chart. Every later active position of
scale $d$ on this subarc projects ahead of the new starting
point. Indeed its center projects at least $.99\cdot1.1d$
ahead, and it moves by at most $1.01d$. The straight parts
also project ahead. The endpoint reaches a fixed positive
multiple of $\mu$ from $W_0$. The annular crossing of §3
therefore lies in a half-plane through the starting point.
Changing the origin from that point to $W_0$ alters the
angle on the crossing by $o(1)$ since $a$ is fixed. This
contradicts §3.

**If $m\ge c_1\mu$**, use the slot itself. Its two endpoints
are separated by at least $2.2m$, so one endpoint is at
distance at least $1.1m$ from the fourth point. Choose $M=30$
and $b<c_1/100$. Follow the slot toward that endpoint until it
first reaches radius $b$ about $W_0$ in normalized coordinates.
On the part between the last hit of $a$ before this and that
first hit of $b$, the angle oscillation is bounded by $18\pi$.
Here are details for the graph roundings of A301 §4. A module
consists of two straight exits, two spiral pieces, one radial
join and at most four rounding graphs. The subarc meets each
in a connected interval in parameter order. Every nonspiral
piece is monotone in some projection. On either spiral all
points in that interval are within diameter $2b\mu<m/50$ of
one another and have distance at least $m$ to the center.
Their directions in the spiral frame are thus confined to a
short angular interval, of width below $.1$ radians by the
unit chord bound and continuity. The radial derivative in
module coordinates has magnitude below $.001$. So this piece
is monotone in a projection too. On each monotone piece the
coordinate relative to $W_0$ can cross zero at most once.
The angle lift has oscillation at most $2\pi$ by the two
half-planes. Summing over at most nine pieces gives the bound,
again impossible by §3. This proves (3).

## 5. A further restriction at the tip

Suppose now $s=o(\mu)$, hence $W_0$ is within $o(\mu)$ of
the tip. Use also square exclusion on the **uncoiled model**.
In the coordinates of (1), let $L_X,L_Y,L_Z$ be the directions
of the three straight model slots, treated as real lines through
zero. In particular the physical directions at $Y,Z$ are
divided by $1+i$ and $i$. Set
$$
 d_*=\max\{ |u-v|: u\in L_X,\ v\in L_Z,\
                 (u+v)/2\in L_Y,\quad |u|,|v|\le1\}.
$$
For this case to survive we need either a failure of the
following center accuracy condition or $d_*\to0$:

> In (1) the three straight slots pass through the exact
> reference centers, or their normalized affine lines admit
> a solution of $x+z=2y$ with $|x|+|y|+|z|=o(1)$.

Indeed, if $d_*$ stays bounded below on a subsequence, these
model slots themselves complete to a straight segment of possible
$w$ passing within $o(1)$ of zero and extending a fixed distance
in both directions. Add to the small solution the triple
$(u,(u+v)/2,v)$ times any real scalar between $-1/2$ and
$1/2$. All positions are within the straight slots by the
half-length bounds and the limiting ratios of scales. The
segment is forbidden to the uncoiled model near the tip.

Rescale at $\mu$ and take a fixed sufficiently short initial
part of one model arm inside less than half the radius reached
by the two ends of this segment, measured about $W_0$. This
is possible by unit speed and $s=o(\mu)$. Its outer endpoint
is bounded away from zero in these coordinates after taking a
simple scaling limit. The entire initial part misses the
supporting line by the forbidden segment, so lies on one
side. The corresponding coiled path is uniformly $o(1)$
away by [A312 §1](limitdegree.md). On the fixed annulus of
§3 inside this range its angles therefore lie in an interval
of width $\pi+o(1)$, contradicting the winding bound.

Two cautions about this comparison are important. For
asymptotically nonparallel triples of lines the center accuracy
condition follows from the $o(\mu)$ center errors by a bounded
right inverse. The maximum $d_*$ is then bounded below too.
Indeed the limiting equation has a one-dimensional kernel,
and a nonzero solution with $u=v$ would put all three lines
parallel. For **exactly parallel** lines $d_*=2$. But for
$L_X,L_Y,L_Z$ of directions $e^{i\alpha},1,e^{-i\alpha}$
with small $\alpha\ne0$ the midpoint constraint forces equal
coefficients on the outside lines. Thus $d_*=2|\sin\alpha|$
can shrink to zero. An argument using the straight segment
without a size bound fails in this limit.

The remaining through-tip case is genuine missing information
in this argument. Simple scaling limits off zero need not give
a bounded angle lift over arbitrarily many relative scales.
For example the radial graph with angle
$\log\log(1/r)$ for small $r$ has rescaled subsequences tending
to rays on compact positive bands, yet its angle is unbounded
toward zero. This example concerns only the angular inference.
It does not exhibit a square-free lock, or show that the
winding forced in §3 can occur simultaneously with the other
conditions here.
